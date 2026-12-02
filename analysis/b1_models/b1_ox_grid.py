"""b1_ox_grid.py -- CVAE-ox (arm D) hyperparameter selection on a grid fixed in advance.

Grid: free-bits lambda in {0.1, 0.25, 0.5, 1.0} x beta_max in {0.01, 0.1}, training seed 100.
Training uses split == 'train'; checkpoint selection uses split == 'val'; the test split is
not read. Selection metric: mean over generation seeds 100, 101, 102 of the number of distinct,
novel, chem-pass formulas per 20,000 proposals with top_cations=4, generation u_g ~ N(0.8, 0.30)
clipped to [0, 1], z ~ N(0, I).
The training schedule is a parameter (b1_common.SCHEDULES): 'long' (1,130 epochs, primary arm D;
checkpoints oxL_*, outputs results/b1_selection_grid.csv, b1_selection_grid_runs.csv,
checkpoints/selected_oxL.json) or 'short' (150 epochs; checkpoints ox_*, outputs
results/b1_short_selection_grid.csv, b1_short_selection_grid_runs.csv, checkpoints/selected.json).
Usage: python b1_ox_grid.py --schedule {long,short} [--quick [--epochs N]]
"""
from __future__ import annotations
import argparse
import numpy as np
import pandas as pd
import b1_common as M

LAMS = [0.1, 0.25, 0.5, 1.0]
BETAS = [0.01, 0.1]
TRAIN_SEED = 100
GEN_SEEDS = [100, 101, 102]


def ox_data(split_col="split"):
    t = M.B.load_T_ox()
    tr = t[t[split_col] == "train"].reset_index(drop=True)
    vocab = M.ox_vocab(tr)
    feats, conds = M.ox_featurize(t, vocab)
    idx = {s: np.where(t[split_col].to_numpy() == s)[0] for s in ("train", "val", "test")}
    return t, vocab, feats, conds, idx


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schedule", choices=sorted(M.SCHEDULES), default="long")
    ap.add_argument("--epochs", type=int, default=None, help="only with --quick")
    ap.add_argument("--quick", action="store_true", help="one config, few epochs, no output files")
    a = ap.parse_args()
    S = M.schedule(a.schedule)
    if a.epochs is None or not a.quick:
        a.epochs = S["epochs"]
    t, vocab, feats, conds, idx = ox_data()
    V = len(vocab)
    print("vocab", V, vocab, flush=True)
    grid = [(0.5, 0.01)] if a.quick else [(l, b) for l in LAMS for b in BETAS]
    rows, runs = [], []
    for lam, beta in grid:
        tag = f"{S['ckpt']}_fb{lam}_b{beta}_s{TRAIN_SEED}" + ("_quick" if a.quick else "")
        model, info, hist = M.train(feats, conds, idx["train"], idx["val"], V, lam, beta,
                                    TRAIN_SEED, select="val", epochs=a.epochs, tag=tag)
        M.save_model(model, info, hist, vocab, tag, ["u_g"])
        f = M._loss(lam, beta)
        va = M.evaluate(model, feats, conds, idx["val"], V, f, a.epochs, a.epochs, seed=12345)
        kl = M.latent_kl(model, feats, conds, idx["val"])
        per = []
        for g in GEN_SEEDS:
            dec, _ = M.decode(model, M.N_PROP, g, [0.8], vocab_len=V)
            s = M.run_stats(M.filt(dec, vocab, 4))
            s.update(lam=lam, beta_max=beta, gen_seed=g)
            per.append(s); runs.append(s)
        p = pd.DataFrame(per)
        row = dict(lam=lam, beta_max=beta, train_seed=TRAIN_SEED,
                   validity=p["validity"].mean(), distinct_valid=p["distinct_valid"].mean(),
                   novel_chem_pass=p["novel_chem_pass"].mean(),
                   novel_chem_pass_sd=p["novel_chem_pass"].std(ddof=1),
                   selectivity=p["selectivity"].mean(),
                   total_kl_nats_val=kl["total_kl_nats"], active_units_0p01_val=kl["active_units_0.01"],
                   val_composition_mse=va["composition_mse"], val_property_mse=va["property_mse"],
                   selected_epoch=info["selected_epoch"],
                   best_val_loss_at_beta_max=info["best_val_loss_at_beta_max"],
                   wall_clock_seconds=info["wall_clock_seconds"])
        rows.append(row)
        print(row, flush=True)
        if a.quick:
            d = M.filt(dec, vocab, 4)
            print(d.head(), d.dtypes, d["status"].value_counts(), sep="\n")
    g = pd.DataFrame(rows)
    if not a.quick:
        best = g.sort_values("novel_chem_pass", ascending=False).iloc[0]
        g["selected"] = (g["lam"] == best["lam"]) & (g["beta_max"] == best["beta_max"])
        g.insert(0, "schedule", S["name"]); g.insert(1, "epochs", S["epochs"])
        g.to_csv(M.RESULTS / f"{S['res']}selection_grid.csv", index=False)
        pd.DataFrame(runs).to_csv(M.RESULTS / f"{S['res']}selection_grid_runs.csv", index=False)
        M.write_json(M.CKPT / S["selected"], {"lam": float(best["lam"]), "beta_max": float(best["beta_max"])})
        print("selected", best["lam"], best["beta_max"])
    print(g.to_string())


if __name__ == "__main__":
    main()
