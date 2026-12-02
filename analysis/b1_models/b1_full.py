"""b1_full.py -- CVAE-full (sensitivity variant): the a8_train recipe on the full 25,148-record
table (two pooled conditions, vocabulary min_count 5 over the table, seed-42 random 80/10/10
split, per-dimension free bits lambda 0.5, beta_max 0.01, final-epoch model as in a8_train),
with training seeds 0-4. Only the torch seed changes between runs; the split stays seed 42.

Outputs (results/):
  b1_draws_Dfull_top4.csv, _top3.csv, b1_draws_Dfullmasked_top4.csv, _top3.csv
  b1_decoded_Dfull_run<k>.npy, b1_vocab_Dfull.json, b1_vocab_Dfullmasked.json
  b1_full_models.csv, b1_leakage.json
"""
from __future__ import annotations
import argparse
import numpy as np
import pandas as pd
import b1_common as M
from composition_cvae_common import build_element_vocab, featurize, load_material_table, split_indices

SEEDS = [0, 1, 2, 3, 4]
LAM, BETA = 0.5, 0.01


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-train", action="store_true")
    a = ap.parse_args()
    table = load_material_table(M.ROOT, include_double=True)
    vocab = build_element_vocab(table, min_count=M.MIN_COUNT)
    feats, conds = featurize(table, vocab)
    sp = split_indices(len(table), seed=42)
    V = len(vocab)
    print("records", len(table), "vocab", V, {k: len(v) for k, v in sp.items()}, flush=True)
    M.write_json(M.RESULTS / "b1_vocab_Dfull.json", vocab)
    M.write_json(M.RESULTS / "b1_vocab_Dfullmasked.json", vocab)
    f = M._loss(LAM, BETA)

    models, rows = {}, []
    for s in SEEDS:
        tag = f"full_fb{LAM}_b{BETA}_s{s}"
        if a.skip_train and (M.CKPT / f"{tag}.pt").exists():
            model, ck = M.load_model(tag); info = ck["info"]
        else:
            model, info, hist = M.train(feats, conds, sp["train"], sp["val"], V, LAM, BETA, s,
                                        select="final", tag=tag)
            M.save_model(model, info, hist, vocab, tag, ["stability_utility", "gap_utility"])
        models[s] = model
        te = M.evaluate(model, feats, conds, sp["test"], V, f, M.EPOCHS, M.EPOCHS, seed=12345)
        kl = M.latent_kl(model, feats, conds, sp["test"])
        rows.append(dict(variant="CVAE-full", lam=LAM, beta_max=BETA, train_seed=s, vocab_size=V,
                         epochs=M.EPOCHS, selected_epoch=info["selected_epoch"],
                         best_val_loss=info["best_val_loss_a8"],
                         test_composition_mse=te["composition_mse"],
                         test_property_mse=te["property_mse"],
                         total_kl_nats_test=kl["total_kl_nats"],
                         active_units_0p01_test=kl["active_units_0.01"],
                         wall_clock_seconds=info["wall_clock_seconds"]))
        print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(M.RESULTS / "b1_full_models.csv", index=False)

    # ---- leakage on the random split
    keys = table["formula"].map(M.B.formula_key).to_numpy()
    tr_keys = set(keys[sp["train"]])
    te_idx = sp["test"]
    in_tr = np.array([keys[i] in tr_keys for i in te_idx])
    va_in = np.array([keys[i] in tr_keys for i in sp["val"]])
    e_in = M.evaluate(models[0], feats, conds, te_idx[in_tr], V, f, M.EPOCHS, M.EPOCHS, seed=12345)
    e_out = M.evaluate(models[0], feats, conds, te_idx[~in_tr], V, f, M.EPOCHS, M.EPOCHS, seed=12345)
    e_all = M.evaluate(models[0], feats, conds, te_idx, V, f, M.EPOCHS, M.EPOCHS, seed=12345)
    leak = {
        "n_records": int(len(table)), "n_train": int(len(sp["train"])), "n_val": int(len(sp["val"])),
        "n_test": int(len(te_idx)),
        "test_rows_formula_in_train": int(in_tr.sum()),
        "share_test_rows_formula_in_train": float(in_tr.mean()),
        "val_rows_formula_in_train": int(va_in.sum()),
        "share_val_rows_formula_in_train": float(va_in.mean()),
        "distinct_test_keys": int(len(set(keys[te_idx]))),
        "distinct_test_keys_in_train": int(len(set(keys[te_idx]) & tr_keys)),
        "train_seed_for_mse": 0,
        "test_composition_mse_all": e_all["composition_mse"],
        "test_composition_mse_formula_in_train": e_in["composition_mse"],
        "test_composition_mse_formula_not_in_train": e_out["composition_mse"],
        "test_property_mse_formula_in_train": e_in["property_mse"],
        "test_property_mse_formula_not_in_train": e_out["property_mse"],
        "mse_definition": "sum over composition dimensions of squared error, mean over rows; "
                          "z sampled by reparameterisation with torch seed 12345 (a8_train.evaluate)",
        "key": "b0_common.formula_key",
    }
    M.write_json(M.RESULTS / "b1_leakage.json", leak)
    print(leak, flush=True)

    # ---- proposals: stability ~ N(0.9, 0.30), gap ~ N(0.8, 0.30); run k = train seed k = gen seed k
    out = {(arm, top): [] for arm in ("Dfull", "Dfullmasked") for top in (4, 3)}
    for k in SEEDS:
        dec, _ = M.decode(models[k], M.N_PROP, k, [0.9, 0.8], vocab_len=V)
        np.save(M.RESULTS / f"b1_decoded_Dfull_run{k}.npy", dec.astype(np.float32))
        msk = M.mask_whitelist(dec, vocab)
        for arm, X in (("Dfull", dec), ("Dfullmasked", msk)):
            for top in (4, 3):
                d = M.filt(X, vocab, top)
                d.insert(0, "run", k); d.insert(1, "train_seed", k); d.insert(2, "gen_seed", k)
                out[(arm, top)].append(d)
        print("draws run", k, flush=True)
    for (arm, top), L in out.items():
        pd.concat(L, ignore_index=True).to_csv(M.RESULTS / f"b1_draws_{arm}_top{top}.csv", index=False)
    print("done", flush=True)


if __name__ == "__main__":
    main()
