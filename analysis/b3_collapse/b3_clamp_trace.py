"""b3_clamp_trace.py -- does the 16-nat batch-total KL floor ever engage?

The loss in composition_cvae_common.cvae_loss is
    beta * clamp(sum_{batch, dims} KL, min = 16)
so the floor applies to the KL summed over a batch. The training history stores the epoch
mean of KL per sample, so the KL of a full batch of 128 is about 128 times that value.

Outputs
  results/b3_clamp_trace.csv     one row per (model, epoch)
  results/b3_clamp_summary.json  minima, final values, last-batch size, and a per-batch
                                 distribution computed from the final checkpoints
"""
from __future__ import annotations

import json

import b3_common as B

import numpy as np
import pandas as pd
import torch

import a8_common as A
from composition_cvae_common import featurize, load_material_table, split_indices

torch.set_num_threads(1)
N_TRAIN = 20118                     # 80 % of 25,148 records, seed-42 split
LAST = N_TRAIN % B.BATCH_SIZE       # size of the last, partial batch (single process)
N_FULL = N_TRAIN // B.BATCH_SIZE

RUNS = [
    ("batch_floor_b0.1_dgx", B.DEPOSITED_HIST, B.DEPOSITED_CKPT, 0.1),
    ("batch_floor_b0.1_cpu", B.A8_CKPT / "buggy_b0.1_history.csv", B.A8_CKPT / "buggy_b0.1_checkpoint.pt", 0.1),
    ("batch_floor_b0.01_cpu", B.B3_CKPT / "b3_buggy_b0.01_s42_history.csv",
     B.B3_CKPT / "b3_buggy_b0.01_s42_checkpoint.pt", 0.01),
]


def beta_at(epoch: int, beta_max: float, epochs: int = 150) -> float:
    anneal = max(1, min(50, epochs // 2))
    return min(beta_max, beta_max * epoch / anneal)


def per_batch_distribution(ckpt, n_batches: int = 20000, seed: int = 0) -> dict:
    """Per-sample KL of the final model on the training split, then the KL sum of random
    batches of 128 (and of LAST) drawn without replacement, as the DataLoader does."""
    model, meta, _ = A.load_ckpt(ckpt)
    table = load_material_table(B.ROOT, include_double=True)
    feats, conds = featurize(table, list(meta["element_vocab"]))
    tr = split_indices(len(table), seed=42)["train"]
    x = torch.tensor(feats[tr]); c = torch.tensor(conds[tr])
    with torch.no_grad():
        mu, logvar = model.encode(x, c)
    kl_s = (-0.5 * (1 + logvar - mu.pow(2) - logvar.exp())).sum(1).numpy().astype(np.float64)
    rng = np.random.default_rng(seed)
    full, last = [], []
    for _ in range(n_batches // N_FULL + 1):
        perm = rng.permutation(len(kl_s))
        s = kl_s[perm]
        full.extend(s[: N_FULL * B.BATCH_SIZE].reshape(N_FULL, B.BATCH_SIZE).sum(1).tolist())
        last.append(float(s[N_FULL * B.BATCH_SIZE:].sum()))
    full = np.array(full); last = np.array(last)
    return {
        "per_sample_kl_mean": float(kl_s.mean()),
        "per_sample_kl_median": float(np.median(kl_s)),
        "per_sample_kl_q05": float(np.quantile(kl_s, 0.05)),
        "per_sample_kl_q95": float(np.quantile(kl_s, 0.95)),
        "n_full_batches_simulated": int(full.size),
        "full_batch_kl_mean": float(full.mean()),
        "full_batch_kl_min": float(full.min()),
        "full_batch_kl_q001": float(np.quantile(full, 0.001)),
        "full_batch_share_below_floor": float((full < B.FREE_BITS_TOTAL).mean()),
        "n_last_batches_simulated": int(last.size),
        "last_batch_kl_mean": float(last.mean()),
        "last_batch_kl_max": float(last.max()),
        "last_batch_share_below_floor": float((last < B.FREE_BITS_TOTAL).mean()),
    }


def main() -> None:
    rows, summary = [], {"floor_nats_per_batch": B.FREE_BITS_TOTAL, "batch_size": B.BATCH_SIZE,
                         "n_train": N_TRAIN, "n_full_batches_per_epoch": N_FULL,
                         "last_batch_size": LAST,
                         "per_sample_kl_at_which_last_batch_hits_floor": B.FREE_BITS_TOTAL / LAST,
                         "per_sample_kl_at_which_full_batch_hits_floor": B.FREE_BITS_TOTAL / B.BATCH_SIZE,
                         "runs": {}}
    for name, hist, ckpt, beta_max in RUNS:
        if not hist.exists():
            print("missing", hist); continue
        h = pd.read_csv(hist)
        d = pd.DataFrame({
            "model": name, "epoch": h["epoch"], "beta": [beta_at(e, beta_max) for e in h["epoch"]],
            "train_kl_per_sample": h["train_kl"],
            "train_kl_per_full_batch": h["train_kl"] * B.BATCH_SIZE,
            "train_kl_per_last_batch_est": h["train_kl"] * LAST,
            "val_kl_per_sample": h["val_kl"],
            "floor_nats": B.FREE_BITS_TOTAL, "last_batch_size": LAST,
        })
        d["full_batch_mean_below_floor"] = d["train_kl_per_full_batch"] < B.FREE_BITS_TOTAL
        d["last_batch_est_below_floor"] = d["train_kl_per_last_batch_est"] < B.FREE_BITS_TOTAL
        rows.append(d)
        imin = int(d["train_kl_per_full_batch"].idxmin())
        s = {
            "history_file": str(hist.relative_to(B.ROOT)),
            "epochs": int(len(d)),
            "min_train_kl_per_full_batch": float(d["train_kl_per_full_batch"].min()),
            "epoch_of_min": int(d.loc[imin, "epoch"]),
            "final_train_kl_per_sample": float(d["train_kl_per_sample"].iloc[-1]),
            "final_train_kl_per_full_batch": float(d["train_kl_per_full_batch"].iloc[-1]),
            "epochs_full_batch_mean_below_floor": int(d["full_batch_mean_below_floor"].sum()),
            "epochs_last_batch_est_below_floor": int(d["last_batch_est_below_floor"].sum()),
            "first_epoch_last_batch_est_below_floor": (int(d.loc[d["last_batch_est_below_floor"], "epoch"].min())
                                                       if d["last_batch_est_below_floor"].any() else None),
        }
        if ckpt.exists():
            s["final_checkpoint_per_batch"] = per_batch_distribution(ckpt)
        summary["runs"][name] = s
        print(name, json.dumps(s, indent=1))
    pd.concat(rows, ignore_index=True).to_csv(B.RESULTS / "b3_clamp_trace.csv", index=False)
    (B.RESULTS / "b3_clamp_summary.json").write_text(json.dumps(summary, indent=2))
    print("wrote results/b3_clamp_trace.csv and results/b3_clamp_summary.json")


if __name__ == "__main__":
    main()
