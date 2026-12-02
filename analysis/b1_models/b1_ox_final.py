"""b1_ox_final.py -- CVAE-ox (arm D): train the selected configuration with training seeds 0-4,
then write the arm-D proposals, the within-model sampling-variance draws and the
conditioning sweep.

The training schedule is a parameter (b1_common.SCHEDULES). With ARM = 'D' and PRE = 'b1_' for
--schedule long (primary, 1,130 epochs, checkpoints oxL_*) and ARM = 'Dshort', PRE = 'b1_short_'
for --schedule short (150 epochs, checkpoints ox_*):

Outputs (results/):
  b1_draws_<ARM>_top4.csv, b1_draws_<ARM>_top3.csv, b1_draws_<ARM>masked_top4.csv, ..._top3.csv
  b1_decoded_<ARM>_run<k>.npy, b1_vocab_<ARM>.json (also b1_vocab_<ARM>masked.json, same vocabulary)
  b1_draws_<ARM>seed0_top4.csv
  b1_condsweep_<ARM>_top4.csv, b1_condsweep_<ARM>_elementmeans.csv
  <PRE>ox_models.csv (per-seed validation and test metrics, constant-predictor reference)
Usage: python b1_ox_final.py --schedule {long,short} [--skip-train]
"""
from __future__ import annotations
import argparse
import json
import numpy as np
import pandas as pd
import b1_common as M
from b1_ox_grid import ox_data

SEEDS = [0, 1, 2, 3, 4]
REQ = [round(0.1 * i, 1) for i in range(11)]
N_SWEEP = 4000


def tag_of(lam, beta, s, prefix="ox"):
    return f"{prefix}_fb{lam}_b{beta}_s{s}"


def mean_pred_mse(feats, V, tr, te):
    """Constant predictor: the mean train composition, per-sample SSE averaged over rows."""
    mu = feats[tr, :V].mean(0)
    return float(((feats[te, :V] - mu) ** 2).sum(1).mean())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schedule", choices=sorted(M.SCHEDULES), default="long")
    ap.add_argument("--skip-train", action="store_true")
    a = ap.parse_args()
    S = M.schedule(a.schedule)
    E, ARM, PRE = S["epochs"], S["arm"], S["res"]
    sel = json.loads((M.CKPT / S["selected"]).read_text())
    lam, beta = sel["lam"], sel["beta_max"]
    t, vocab, feats, conds, idx = ox_data()
    V = len(vocab)
    M.write_json(M.RESULTS / f"b1_vocab_{ARM}.json", vocab)
    M.write_json(M.RESULTS / f"b1_vocab_{ARM}masked.json", vocab)
    f = M._loss(lam, beta)
    mp_te = mean_pred_mse(feats, V, idx["train"], idx["test"])
    mp_va = mean_pred_mse(feats, V, idx["train"], idx["val"])

    models, mrows = {}, []
    for s in SEEDS:
        tag = tag_of(lam, beta, s, S["ckpt"])
        if a.skip_train and (M.CKPT / f"{tag}.pt").exists():
            model, ck = M.load_model(tag); info = ck["info"]
        else:
            model, info, hist = M.train(feats, conds, idx["train"], idx["val"], V, lam, beta, s,
                                        select="val", epochs=E, tag=tag)
            M.save_model(model, info, hist, vocab, tag, ["u_g"])
        models[s] = model
        te = M.evaluate(model, feats, conds, idx["test"], V, f, E, E, seed=12345)
        va = M.evaluate(model, feats, conds, idx["val"], V, f, E, E, seed=12345)
        trm = M.evaluate(model, feats, conds, idx["train"], V, f, E, E, seed=12345)
        kl = M.latent_kl(model, feats, conds, idx["test"])
        kltr = M.latent_kl(model, feats, conds, idx["train"])
        mrows.append(dict(variant="CVAE-ox", arm=ARM, schedule=S["name"], lam=lam, beta_max=beta,
                          train_seed=s, vocab_size=V,
                          epochs=info["epochs"], selected_epoch=info["selected_epoch"],
                          best_val_loss=info["best_val_loss_at_beta_max"],
                          train_composition_mse=trm["composition_mse"],
                          val_composition_mse=va["composition_mse"],
                          test_composition_mse=te["composition_mse"],
                          test_property_mse=te["property_mse"],
                          total_kl_nats_test=kl["total_kl_nats"],
                          active_units_0p01_test=kl["active_units_0.01"],
                          total_kl_nats_train=kltr["total_kl_nats"],
                          active_units_0p01_train=kltr["active_units_0.01"],
                          wall_clock_seconds=info["wall_clock_seconds"],
                          mean_predictor_val_mse=mp_va, mean_predictor_test_mse=mp_te))
        print(mrows[-1], flush=True)
    pd.DataFrame(mrows).to_csv(M.RESULTS / f"{PRE}ox_models.csv", index=False)

    # ---- arm D proposals: run k = training seed k, generation seed k
    out = {(arm, top): [] for arm in (ARM, ARM + "masked") for top in (4, 3)}
    for k in SEEDS:
        dec, _ = M.decode(models[k], M.N_PROP, k, [0.8], vocab_len=V)
        np.save(M.RESULTS / f"b1_decoded_{ARM}_run{k}.npy", dec.astype(np.float32))
        msk = M.mask_whitelist(dec, vocab)
        for arm, X in ((ARM, dec), (ARM + "masked", msk)):
            for top in (4, 3):
                d = M.filt(X, vocab, top)
                d.insert(0, "run", k); d.insert(1, "train_seed", k); d.insert(2, "gen_seed", k)
                out[(arm, top)].append(d)
        print("draws run", k, flush=True)
    for (arm, top), L in out.items():
        pd.concat(L, ignore_index=True).to_csv(M.RESULTS / f"b1_draws_{arm}_top{top}.csv", index=False)

    # ---- within-model sampling variance: training seed 0, generation seeds 0-4
    L = []
    for g in SEEDS:
        dec, _ = M.decode(models[0], M.N_PROP, g, [0.8], vocab_len=V)
        d = M.filt(dec, vocab, 4)
        d.insert(0, "run", g); d.insert(1, "train_seed", 0); d.insert(2, "gen_seed", g)
        L.append(d)
    pd.concat(L, ignore_index=True).to_csv(M.RESULTS / f"b1_draws_{ARM}seed0_top4.csv", index=False)
    print("Dseed0 done", flush=True)

    # ---- conditioning sweep
    L, EM = [], []
    for s in SEEDS:
        for r in REQ:
            dec, _ = M.decode(models[s], N_SWEEP, 1000 + s, None, cond_fixed=[r], vocab_len=V)
            d = M.filt(dec, vocab, 4)
            d.insert(0, "train_seed", s); d.insert(1, "req_u_g", r)
            L.append(d)
            raw = dec.mean(0)
            cl = np.clip(dec.astype(np.float64), 0, None)
            norm = (cl / np.clip(cl.sum(1, keepdims=True), 1e-12, None)).mean(0)
            for e, mr, mn in zip(vocab, raw, norm):
                EM.append(dict(train_seed=s, req_u_g=r, element=e,
                              mean_raw_output=float(mr), mean_fraction=float(mn)))
        print("sweep seed", s, flush=True)
    pd.concat(L, ignore_index=True).to_csv(M.RESULTS / f"b1_condsweep_{ARM}_top4.csv", index=False)
    pd.DataFrame(EM).to_csv(M.RESULTS / f"b1_condsweep_{ARM}_elementmeans.csv", index=False)
    print("done", flush=True)


if __name__ == "__main__":
    main()
