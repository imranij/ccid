"""b3_train.py -- a8 training loop with a separate initialisation seed and condition controls.

Reuses a8_train.loss_fn and a8_train.evaluate by import. The loop below follows
a8_train.main line for line, with three differences:
  * the row split is always drawn with --split-seed (default 42), while --init-seed sets the
    torch and numpy seeds for weight initialisation, batch order and noise. In a8_train.py one
    --seed sets both, so a8 runs correspond to split seed 42 and init seed 42;
  * --cond-mode zero  feeds a zero condition vector to encoder and decoder (training and
    evaluation), and the property head is dropped from the loss (property_weight = 0), so the
    model is an unconditional VAE on the 77 composition fractions;
  * --cond-mode noisy adds Gaussian noise (s.d. --cond-noise) to the condition inputs of
    encoder and decoder during training only, clipped to [0, 1]. The property-head target
    stays the clean condition. Validation and test use clean conditions.
With --cond-mode normal and --init-seed equal to --split-seed the run is identical to
a8_train.py (checked with b3_check_equivalence.py).
Reads the source datasets through composition_cvae_common.load_material_table. Writes
<out-dir>/<tag>_checkpoint.pt, <tag>_history.csv and <tag>_test_metrics.json (default out-dir
analysis/b3_collapse/checkpoints). --loss buggy selects the batch-total KL floor, under the name
used by a8_train.py.
"""
from __future__ import annotations

import argparse
import json
import time

import b3_common as B  # noqa: F401  (sets sys.path)

import numpy as np
import pandas as pd
import torch
from torch import nn
from torch.utils.data import DataLoader

import a8_common as A
from a8_train import loss_fn, evaluate
from composition_cvae_common import (
    ArrayDataset,
    CompositionCVAE,
    build_element_vocab,
    featurize,
    load_material_table,
    split_indices,
)


class CondControl(nn.Module):
    """Wraps a CompositionCVAE and alters the condition input seen by encoder and decoder."""

    def __init__(self, core: CompositionCVAE, mode: str, noise_sd: float = 0.3):
        super().__init__()
        self.core = core
        self.mode = mode
        self.noise_sd = noise_sd

    def transform(self, c: torch.Tensor) -> torch.Tensor:
        if self.mode == "zero":
            return torch.zeros_like(c)
        if self.mode == "noisy" and self.training:
            return torch.clamp(c + self.noise_sd * torch.randn_like(c), 0.0, 1.0)
        return c

    def forward(self, x, c):
        return self.core(x, self.transform(c))


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser()
    p.add_argument("--tag", type=str, required=True)
    p.add_argument("--loss", choices=["fixed", "buggy"], default="fixed")
    p.add_argument("--free-bits-per-dim", type=float, default=0.0)
    p.add_argument("--beta-max", type=float, default=0.1)
    p.add_argument("--epochs", type=int, default=150)
    p.add_argument("--batch-size", type=int, default=128)
    p.add_argument("--lr", type=float, default=1e-3)
    p.add_argument("--latent-dim", type=int, default=32)
    p.add_argument("--hidden-dim", type=int, default=256)
    p.add_argument("--min-element-count", type=int, default=5)
    p.add_argument("--property-weight", type=float, default=2.0)
    p.add_argument("--split-seed", type=int, default=42)
    p.add_argument("--init-seed", type=int, default=42)
    p.add_argument("--cond-mode", choices=["normal", "zero", "noisy"], default="normal")
    p.add_argument("--cond-noise", type=float, default=0.3)
    p.add_argument("--out-dir", type=str, default=str(B.B3_CKPT))
    return p.parse_args()


def main() -> None:
    args = parse_args()
    torch.set_num_threads(1)
    if args.cond_mode == "zero":
        args.property_weight = 0.0
    torch.manual_seed(args.init_seed)
    np.random.seed(args.init_seed)
    out_dir = B.ROOT / args.out_dir if not str(args.out_dir).startswith("/") else __import__("pathlib").Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    workspace_root = A.PROJECT_ROOT.parent
    table = load_material_table(workspace_root, include_double=True)
    vocab = build_element_vocab(table, min_count=args.min_element_count)
    features, conditions = featurize(table, vocab)
    splits = split_indices(len(table), seed=args.split_seed)

    train_ds = ArrayDataset(features, conditions, splits["train"])
    val_ds = ArrayDataset(features, conditions, splits["val"])
    test_ds = ArrayDataset(features, conditions, splits["test"])
    train_loader = DataLoader(train_ds, batch_size=args.batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=args.batch_size, shuffle=False)
    test_loader = DataLoader(test_ds, batch_size=args.batch_size, shuffle=False)

    input_dim = features.shape[1]
    cdim = len(vocab)
    core = CompositionCVAE(input_dim=input_dim, cond_dim=2,
                           latent_dim=args.latent_dim, hidden_dim=args.hidden_dim)
    model = CondControl(core, args.cond_mode, args.cond_noise)
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=max(1, args.epochs))
    f = loss_fn(args)

    metadata = {
        "model": args.tag,
        "feature_type": "element_fraction_plus_condition",
        "input_dim": int(input_dim), "composition_dim": int(cdim),
        "condition_dim": 2, "latent_dim": args.latent_dim, "hidden_dim": args.hidden_dim,
        "element_vocab": vocab, "n_records": int(len(table)),
        "splits": {k: int(len(v)) for k, v in splits.items()},
        "include_double_perovskites": True, "seed": args.split_seed,
        "b3_init_seed": args.init_seed, "b3_split_seed": args.split_seed,
        "b3_cond_mode": args.cond_mode, "b3_cond_noise": args.cond_noise,
        "a8_loss": args.loss, "a8_free_bits_per_dim": args.free_bits_per_dim,
        "a8_beta_max": args.beta_max, "a8_epochs": args.epochs,
        "a8_property_weight": args.property_weight,
    }

    hist = []
    best_val = float("inf")
    t0 = time.time()
    for epoch in range(1, args.epochs + 1):
        model.train()
        started = time.time()
        t = {"loss": 0.0, "comp": 0.0, "prop": 0.0, "kl": 0.0, "n": 0.0}
        for x, c in train_loader:
            opt.zero_grad(set_to_none=True)
            recon, mu, logvar = model(x, c)
            loss, comp, prop, kl = f(recon, x, mu, logvar, cdim, epoch, args.epochs)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            t["loss"] += float(loss); t["comp"] += float(comp)
            t["prop"] += float(prop); t["kl"] += float(kl); t["n"] += x.shape[0]
        sched.step()
        d = max(1.0, t["n"])
        tr = {"loss": t["loss"]/d, "composition_mse": t["comp"]/d,
              "property_mse": t["prop"]/d, "kl": t["kl"]/d}
        va = evaluate(model, val_loader, cdim, epoch, args.epochs, f)
        best_val = min(best_val, va["loss"])
        hist.append({"epoch": epoch, "seconds": round(time.time()-started, 2),
                     "train_loss": tr["loss"], "train_composition_mse": tr["composition_mse"],
                     "train_property_mse": tr["property_mse"], "train_kl": tr["kl"],
                     "val_loss": va["loss"], "val_composition_mse": va["composition_mse"],
                     "val_property_mse": va["property_mse"], "val_kl": va["kl"],
                     "best_val_loss": best_val})
        if epoch % 10 == 0 or epoch == 1:
            print(f"[{args.tag}] epoch={epoch} train={tr['loss']:.5f} val={va['loss']:.5f} "
                  f"val_kl={va['kl']:.4f} val_comp_mse={va['composition_mse']:.5f} "
                  f"({hist[-1]['seconds']}s)", flush=True)

    wall = time.time() - t0
    test = evaluate(model, test_loader, cdim, args.epochs, args.epochs, f)
    test["best_val_loss"] = best_val
    test["wall_clock_seconds"] = wall

    ckpt_path = out_dir / f"{args.tag}_checkpoint.pt"
    torch.save({"epoch": args.epochs, "model": core.state_dict(),
                "optimizer": opt.state_dict(), "scheduler": sched.state_dict(),
                "best_val_loss": best_val, "metadata": metadata}, ckpt_path)
    pd.DataFrame(hist).to_csv(out_dir / f"{args.tag}_history.csv", index=False)
    (out_dir / f"{args.tag}_test_metrics.json").write_text(json.dumps(test, indent=2))
    print(f"[{args.tag}] done in {wall:.1f}s  best_val={best_val:.6f}  "
          f"test_comp_mse={test['composition_mse']:.6f} test_kl={test['kl']:.4f}", flush=True)


if __name__ == "__main__":
    main()
