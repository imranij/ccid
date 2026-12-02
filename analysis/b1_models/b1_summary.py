"""b1_summary.py -- one row per trained b1 model: results/b1_training_summary.csv.

Test metrics of the eight grid models (training seed 100) are computed here, after the
selection had been fixed from validation data and generation counts only.
Also reports the test composition MSE of a constant predictor (mean train composition) as a
reference scale for each split. Covers both CVAE-ox schedules (arm D = 1,130 epochs, primary;
arm Dshort = 150 epochs, sensitivity) and CVAE-full (arm Dfull), with explicit arm and schedule
columns.
"""
from __future__ import annotations
import json
import pandas as pd
import b1_common as M
from b1_ox_grid import ox_data
from composition_cvae_common import build_element_vocab, featurize, load_material_table, split_indices


def mean_pred_mse(feats, V, tr, te):
    mu = feats[tr, :V].mean(0)
    return float(((feats[te, :V] - mu) ** 2).sum(1).mean())


def row(variant, tag, feats, conds, idx_te, V, split_name, arm, schedule):
    model, ck = M.load_model(tag)
    info = ck["info"]
    f = M._loss(info["lambda"], info["beta_max"])
    E = int(info["epochs"])   # evaluate at the model's own final epoch, so beta = beta_max
    te = M.evaluate(model, feats, conds, idx_te, V, f, E, E, seed=12345)
    kl = M.latent_kl(model, feats, conds, idx_te)
    sel = info["select"] == "val"
    return dict(arm=arm, schedule=schedule, variant=variant, split=split_name, lam=info["lambda"], beta_max=info["beta_max"],
                train_seed=info["train_seed"], vocab_size=V, epochs=info["epochs"],
                checkpoint=("best validation epoch" if sel else "final epoch"),
                selected_epoch=info["selected_epoch"],
                best_val_loss=info["best_val_loss_at_beta_max"] if sel else info["best_val_loss_a8"],
                best_val_loss_definition=("validation loss at beta_max" if sel
                                          else "a8_train best_val_loss (current-epoch beta)"),
                test_composition_mse=te["composition_mse"], test_property_mse=te["property_mse"],
                total_kl_nats=kl["total_kl_nats"], active_units_0p01=kl["active_units_0.01"],
                active_units_muvar_0p01=kl["active_units_muvar_0.01"],
                wall_clock_seconds=info["wall_clock_seconds"])


def main():
    rows = []
    t, vocab, feats, conds, idx = ox_data("split")
    V = len(vocab)
    mp_ox = mean_pred_mse(feats, V, idx["train"], idx["test"])
    tf, vf, ff, cf, xf = ox_data("split_family")
    Vf = len(vf)
    mp_fam = mean_pred_mse(ff, Vf, xf["train"], xf["test"])
    for sname in ("long", "short"):
        S = M.schedule(sname)
        sel = json.loads((M.CKPT / S["selected"]).read_text())
        lam_s, b_s = sel["lam"], sel["beta_max"]
        arm = S["arm"]
        for lam in (0.1, 0.25, 0.5, 1.0):
            for b in (0.01, 0.1):
                r = row("CVAE-ox (selection grid)", f"{S['ckpt']}_fb{lam}_b{b}_s100", feats, conds,
                        idx["test"], V, "split", arm, sname)
                r["mean_predictor_test_mse"] = mp_ox; rows.append(r)
        for s in range(5):
            r = row("CVAE-ox", f"{S['ckpt']}_fb{lam_s}_b{b_s}_s{s}", feats, conds, idx["test"], V,
                    "split", arm, sname)
            r["mean_predictor_test_mse"] = mp_ox; rows.append(r)
        r = row("CVAE-ox (family split)", f"{S['fam_ckpt']}_fb{lam_s}_b{b_s}_s0", ff, cf, xf["test"],
                Vf, "split_family", arm, sname)
        r["mean_predictor_test_mse"] = mp_fam; rows.append(r)
    table = load_material_table(M.ROOT, include_double=True)
    vocab = build_element_vocab(table, min_count=M.MIN_COUNT)
    feats, conds = featurize(table, vocab)
    sp = split_indices(len(table), seed=42)
    V = len(vocab)
    mp_full = mean_pred_mse(feats, V, sp["train"], sp["test"])
    for s in range(5):
        tag = f"full_fb0.5_b0.01_s{s}"
        if (M.CKPT / f"{tag}.pt").exists():
            r = row("CVAE-full", tag, feats, conds, sp["test"], V, "random seed-42 rows",
                    "Dfull", "full-table 150 epochs")
            r["mean_predictor_test_mse"] = mp_full; rows.append(r)
    out = pd.DataFrame(rows)
    out.to_csv(M.RESULTS / "b1_training_summary.csv", index=False)
    print(out.to_string())


if __name__ == "__main__":
    main()
