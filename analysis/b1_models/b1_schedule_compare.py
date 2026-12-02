"""b1_schedule_compare.py -- CVAE-ox: the 1,130-epoch schedule (arm D, primary) against the
150-epoch schedule (arm Dshort, sensitivity), on identical metrics, mean and s.d. over the
five training seeds (runs).

Inputs: results/b1_ox_models.csv, results/b1_short_ox_models.csv, results/b1_draws_run_stats.csv,
checkpoint histories in analysis/b1_models/checkpoints/.
Outputs:
  results/b1_schedule_comparison.csv  (one row per metric and arm pair; columns short_mean,
      short_sd, long_mean, long_sd, long_minus_short, n_runs)
  results/b1_heldout_check.json        (split sizes and key overlaps of T_ox; the test split is
      read only for reported test errors)
"""
from __future__ import annotations
import numpy as np
import pandas as pd
import b1_common as M

FIT = ["selected_epoch", "train_composition_mse", "val_composition_mse", "test_composition_mse",
       "test_property_mse", "total_kl_nats_test", "active_units_0p01_test", "wall_clock_seconds",
       "test_mse_over_mean_predictor"]
GEN = ["validity", "distinct_valid", "distinct_dev", "distinct_train", "distinct_test",
       "distinct_known", "distinct_novel", "distinct_chem_pass", "selectivity", "novel_chem_pass",
       "share_valid_in_train", "share_valid_in_dev", "share_distinct_in_train"]
PAIRS = [("Dshort", "D"), ("Dshortmasked", "Dmasked"), ("Dshortseed0", "Dseed0")]


def ms(x):
    x = pd.Series(x, dtype=float)
    return x.mean(), x.std(ddof=1), len(x)


def main():
    rows = []
    fl = pd.read_csv(M.RESULTS / "b1_ox_models.csv")
    fs = pd.read_csv(M.RESULTS / "b1_short_ox_models.csv")
    mp = float(fl["mean_predictor_test_mse"].iloc[0])
    if "train_composition_mse" not in fs:   # not stored for the 150-epoch models: recompute
        from b1_ox_grid import ox_data
        t, vocab, feats, conds, idx = ox_data()
        V = len(vocab)
        vals = []
        for _, r in fs.iterrows():
            model, ck = M.load_model(f"ox_fb{r['lam']}_b{r['beta_max']}_s{int(r['train_seed'])}")
            f = M._loss(r["lam"], r["beta_max"])
            E = int(ck["info"]["epochs"])
            vals.append(M.evaluate(model, feats, conds, idx["train"], V, f, E, E,
                                   seed=12345)["composition_mse"])
        fs["train_composition_mse"] = vals
    for f in (fl, fs):
        f["test_mse_over_mean_predictor"] = f["test_composition_mse"] / mp
    for m in FIT:
        a, b = ms(fs[m]), ms(fl[m])
        rows.append(dict(block="fit", short_arm="Dshort", long_arm="D", top_cations="", metric=m,
                         short_mean=a[0], short_sd=a[1], long_mean=b[0], long_sd=b[1],
                         long_minus_short=b[0] - a[0], n_runs=b[2]))
    rows.append(dict(block="fit", short_arm="", long_arm="", top_cations="",
                     metric="mean_predictor_test_mse", short_mean=mp, short_sd=np.nan,
                     long_mean=mp, long_sd=np.nan, long_minus_short=0.0, n_runs=1))
    rs = pd.read_csv(M.RESULTS / "b1_draws_run_stats.csv", keep_default_na=False)
    for sa, la in PAIRS:
        for top in (4, 3):
            S = rs[(rs["arm"] == sa) & (rs["top_cations"] == top)]
            L = rs[(rs["arm"] == la) & (rs["top_cations"] == top)]
            if S.empty or L.empty:
                continue
            for m in GEN:
                a, b = ms(S[m]), ms(L[m])
                rows.append(dict(block="generation", short_arm=sa, long_arm=la, top_cations=top,
                                 metric=m, short_mean=a[0], short_sd=a[1], long_mean=b[0],
                                 long_sd=b[1], long_minus_short=b[0] - a[0], n_runs=b[2]))
    out = pd.DataFrame(rows)
    out.to_csv(M.RESULTS / "b1_schedule_comparison.csv", index=False)
    pd.set_option("display.width", 250)
    print(out.to_string())

    # learning-curve position of the selected epoch (long schedule)
    for _, r in fl.iterrows():
        h = pd.read_csv(M.CKPT / f"oxL_fb{r['lam']}_b{r['beta_max']}_s{int(r['train_seed'])}_history.csv")
        i = h["val_loss_at_beta_max"].idxmin()
        print(f"seed {int(r['train_seed'])}: selected {int(h.loc[i, 'epoch'])}, "
              f"val_comp at sel {h.loc[i, 'val_composition_mse']:.5f}, min val_comp "
              f"{h['val_composition_mse'].min():.5f} at ep {int(h.loc[h['val_composition_mse'].idxmin(), 'epoch'])}, "
              f"final val_comp {h['val_composition_mse'].iloc[-1]:.5f}, final train_comp "
              f"{h['train_composition_mse'].iloc[-1]:.5f}")

    t = M.B.load_T_ox()
    k = {s: set(t.loc[t["split"] == s, "key"]) for s in ("train", "val", "test")}
    chk = {"n_rows": {s: int((t["split"] == s).sum()) for s in ("train", "val", "test")},
           "n_distinct_keys": {s: len(v) for s, v in k.items()},
           "test_keys_in_train": len(k["test"] & k["train"]),
           "test_keys_in_val": len(k["test"] & k["val"]),
           "val_keys_in_train": len(k["val"] & k["train"]),
           "use_of_test_split": "idx['test'] is passed only to evaluate() and latent_kl() after "
                                "training in b1_ox_final.py, b1_family_split.py and b1_summary.py; "
                                "train() receives idx['train'] (gradient steps) and idx['val'] "
                                "(checkpoint selection); b1_ox_grid.py reads only train and val; "
                                "the vocabulary is built from the train rows only."}
    M.write_json(M.RESULTS / "b1_heldout_check.json", chk)
    print(chk)


if __name__ == "__main__":
    main()
