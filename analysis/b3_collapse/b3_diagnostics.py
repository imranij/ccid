"""b3_diagnostics.py -- latent-collapse diagnostics for every model in b3_common.MODELS
plus the DGX-trained batch-floor checkpoint as a reference row.

Per model:
  * per-dimension KL of q(z|x) against N(0, I), averaged over the 20,118 training records
    (seed-42 split of T_full); total KL; active units at 0.01 nats and at lambda + 0.01 nats
    (lambda = per-dimension floor, 0 where no per-dimension floor is used); active units by
    the variance of the posterior mean (Burda et al. 2016, threshold 0.01);
  * total KL over all 25,148 records (the quantity reported in a8_sweep_all.csv), as a check;
  * test-split composition MSE from the run's test_metrics.json;
  * decoder sensitivity to z: s.d. of each decoded composition fraction across 2,000 draws
    z ~ N(0, I) at the fixed condition (0.9, 0.8), averaged over the 77 elements;
  * per-dimension decoder sensitivity: the same s.d. when only one latent coordinate varies
    (others at 0); reported as the number of coordinates whose s.d. exceeds 1e-4, about three
    times the median per-coordinate s.d. of the collapsed models (2e-5 to 5e-5);
  * decoder sensitivity to the condition: s.d. across 2,000 conditions drawn from U(0,1)^2
    at z = 0, averaged over elements (not defined for the unconditional control);
  * aggregate-posterior mismatch: one z per training record drawn from q(z|x); a diagonal
    Gaussian is fitted to these 20,118 draws and its KL to N(0, I) is summed over dimensions
    (a moment-matched value from the encoder means and variances is also given);
  * distinct valid formulas (distinct b0_common.formula_key among valid outputs of
    C.decode_batch) from 20,000 draws z ~ N(0, I) at the fixed condition (0.9, 0.8),
    torch seed 123, filter top_cations = 4 (primary) and 3 (sensitivity).
For the unconditional control the condition input is zero everywhere, as in training.

Per-model results are cached in analysis/b3_collapse/diag_cache/<tag>.json.
"""
from __future__ import annotations

import json
import sys

import b3_common as B

import numpy as np
import pandas as pd
import torch

import a8_common as A
import a2_common as C
from b0_common import formula_key
from composition_cvae_common import featurize, load_material_table, split_indices

torch.set_num_threads(1)
CACHE = B.B3_DIR / "diag_cache"
N_GEN = 20000
N_SENS = 2000
_DATA = {}


def data(vocab):
    if "x" not in _DATA:
        table = load_material_table(B.ROOT, include_double=True)
        feats, conds = featurize(table, list(vocab))
        sp = split_indices(len(table), seed=42)
        _DATA.update(x=torch.tensor(feats), c=torch.tensor(conds), train=sp["train"], vocab=list(vocab))
    assert _DATA["vocab"] == list(vocab)
    return _DATA


def kl_gauss(m, v):
    return 0.5 * (v + m ** 2 - 1.0 - np.log(v))


def diagnose(m: dict) -> dict:
    path = B.ckpt_path(m) if m["tag"] != "deposited" else B.DEPOSITED_CKPT
    model, meta, _ = A.load_ckpt(path)
    cond_mode = meta.get("b3_cond_mode", "normal")
    vocab = list(meta["element_vocab"]); cdim = int(meta["composition_dim"]); L = int(meta["latent_dim"])
    D = data(vocab)
    cmap = (lambda c: torch.zeros_like(c)) if cond_mode == "zero" else (lambda c: c)

    with torch.no_grad():
        mu_all, lv_all = model.encode(D["x"], cmap(D["c"]))
    kl_all = (-0.5 * (1 + lv_all - mu_all.pow(2) - lv_all.exp())).mean(0).numpy()
    tr = torch.as_tensor(D["train"])
    mu, lv = mu_all[tr].numpy().astype(np.float64), lv_all[tr].numpy().astype(np.float64)
    var = np.exp(lv)
    kl_dim = kl_gauss(mu, var).mean(0)
    lam = 0.0 if not (m["floor"] == "per_dim") else float(m["lam"])
    # aggregate posterior, sampled
    rng = np.random.default_rng(0)
    z = mu + np.sqrt(var) * rng.standard_normal(mu.shape)
    agg_sampled = kl_gauss(z.mean(0), z.var(0))
    agg_moment = kl_gauss(mu.mean(0), mu.var(0) + var.mean(0))

    # decoder sensitivity to z at the fixed condition
    g = torch.Generator().manual_seed(7)
    zs = torch.randn(N_SENS, L, generator=g)
    cfix = cmap(torch.tensor([B.FIXED_COND], dtype=torch.float32).repeat(N_SENS, 1))
    with torch.no_grad():
        dz = model.decode(zs, cfix).numpy()[:, :cdim]
        if cond_mode != "zero":
            cs = torch.rand(N_SENS, 2, generator=g)
            dc = model.decode(torch.zeros(N_SENS, L), cs).numpy()[:, :cdim]
            cond_sens = float(dc.std(0).mean())
        else:
            cond_sens = float("nan")
    z_sens = float(dz.std(0).mean())
    # per-dimension decoder sensitivity: vary one latent coordinate (N(0,1), 2,000 draws)
    # with the others at 0, at the fixed condition; s.d. averaged over elements
    per_dim = np.zeros(L)
    with torch.no_grad():
        for j in range(L):
            zj = torch.zeros(N_SENS, L); zj[:, j] = zs[:, j]
            per_dim[j] = float(model.decode(zj, cfix).numpy()[:, :cdim].std(0).mean())

    # distinct valid formulas at the fixed condition, 20,000 draws (same draw as a8_eval)
    torch.manual_seed(123)
    zg = torch.randn(N_GEN, L)
    cg = cmap(torch.tensor(np.tile(B.FIXED_COND, (N_GEN, 1)).astype(np.float32)))
    with torch.no_grad():
        dec = model.decode(zg, cg).numpy()[:, :cdim]
    gen = {}
    for k in (4, 3):
        cand = C.decode_batch(dec, vocab, top_cations=k)
        v = cand[cand["valid"]]
        keys = {formula_key(f) for f in v["formula"].astype(str) if f}
        gen[f"validity_top{k}"] = float(cand["valid"].mean())
        gen[f"distinct_valid_top{k}"] = int(len(keys))
        gen[f"distinct_decoded_top{k}"] = int(cand["canonical_formula"].astype(str).nunique())

    tm_path = B.test_metrics_path(m) if m["tag"] != "deposited" else B.ROOT / "dgx/outputs_dgx/composition_cvae_test_metrics.json"
    tm = json.loads(tm_path.read_text())
    order = np.argsort(kl_dim)[::-1]
    return {
        "tag": m["tag"], "floor": m["floor"], "lambda": m["lam"], "beta_max": m["beta"],
        "init_seed": m["seed"], "cond_mode": cond_mode, "source": m["src"],
        "test_composition_mse": float(tm["composition_mse"]),
        "kl_total_train": float(kl_dim.sum()),
        "kl_total_fulltable": float(kl_all.sum()),
        "au_kl_0.01": int((kl_dim > 0.01).sum()),
        "au_kl_lambda+0.01": int((kl_dim > lam + 0.01).sum()),
        "au_threshold_above_floor": lam + 0.01,
        "au_kl_0.1": int((kl_dim > 0.1).sum()),
        "au_var_mu_0.01": int((mu.var(0) > 0.01).sum()),
        "kl_top_dim": float(kl_dim[order[0]]),
        "kl_second_dim": float(kl_dim[order[1]]),
        "decoder_sd_over_z": z_sens,
        "decoder_sd_over_cond": cond_sens,
        "decoder_sd_per_dim_max": float(per_dim.max()),
        "decoder_sd_per_dim_median": float(np.median(per_dim)),
        "decoder_dims_sd_gt_1e-4": int((per_dim > 1e-4).sum()),
        "decoder_sd_per_dim_sorted": json.dumps([float(f"{v:.3g}") for v in np.sort(per_dim)[::-1]]),
        "agg_post_kl_sampled": float(agg_sampled.sum()),
        "agg_post_kl_moment": float(agg_moment.sum()),
        **gen,
        "kl_per_dim_sorted": json.dumps([round(float(v), 5) for v in kl_dim[order]]),
    }


def main() -> None:
    CACHE.mkdir(exist_ok=True)
    models = [dict(tag="deposited", floor="batch_total", lam=float("nan"), beta=0.1, seed=42,
                   cond="normal", src="dgx")] + B.MODELS
    only = set(sys.argv[1:])
    rows = []
    for m in models:
        cp = CACHE / f"{m['tag']}.json"
        path = B.ckpt_path(m) if m["tag"] != "deposited" else B.DEPOSITED_CKPT
        if not path.exists():
            print("missing checkpoint", m["tag"]); continue
        if cp.exists() and (not only or m["tag"] not in only):
            r = json.loads(cp.read_text())
        else:
            r = diagnose(m)
            cp.write_text(json.dumps(r, indent=1))
        rows.append(r)
        print(f"{r['tag']:28s} KL={r['kl_total_train']:8.3f} AU01={r['au_kl_0.01']:2d} "
              f"AUfl={r['au_kl_lambda+0.01']:2d} sdz={r['decoder_sd_over_z']:.2e} "
              f"agg={r['agg_post_kl_sampled']:.3f} dv4={r['distinct_valid_top4']} "
              f"dv3={r['distinct_valid_top3']} mse={r['test_composition_mse']:.4f}", flush=True)
    pd.DataFrame(rows).to_csv(B.RESULTS / "b3_collapse_table.csv", index=False)
    print("wrote results/b3_collapse_table.csv")


if __name__ == "__main__":
    main()
