"""b1_family_split.py -- CVAE-ox with the selected configuration trained on the family-grouped
split (split_family == 'train', checkpoint selection on split_family == 'val', training seed 0),
test reconstruction MSE on split_family == 'test', next to the formula-level split value of
training seed 0. The vocabulary is rebuilt from the family-split train rows with the same rule.
The training schedule is a parameter: --schedule long (1,130 epochs, checkpoint oxLfam_*,
output results/b1_family_split.json, reference results/b1_ox_models.csv) or --schedule short
(150 epochs, checkpoint oxfam_*, output results/b1_short_family_split.json, reference
results/b1_short_ox_models.csv).
Usage: python b1_family_split.py --schedule {long,short}
"""
from __future__ import annotations
import argparse
import json
import pandas as pd
import b1_common as M
from b1_ox_grid import ox_data


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schedule", choices=sorted(M.SCHEDULES), default="long")
    S = M.schedule(ap.parse_args().schedule)
    E = S["epochs"]
    sel = json.loads((M.CKPT / S["selected"]).read_text())
    lam, beta = sel["lam"], sel["beta_max"]
    t, vocab, feats, conds, idx = ox_data("split_family")
    V = len(vocab)
    tag = f"{S['fam_ckpt']}_fb{lam}_b{beta}_s0"
    model, info, hist = M.train(feats, conds, idx["train"], idx["val"], V, lam, beta, 0,
                                select="val", epochs=E, tag=tag)
    M.save_model(model, info, hist, vocab, tag, ["u_g"])
    f = M._loss(lam, beta)
    te = M.evaluate(model, feats, conds, idx["test"], V, f, E, E, seed=12345)
    mu = feats[idx["train"], :V].mean(0)
    mp = float(((feats[idx["test"], :V] - mu) ** 2).sum(1).mean())
    kl = M.latent_kl(model, feats, conds, idx["test"])
    ref = pd.read_csv(M.RESULTS / f"{S['res']}ox_models.csv").set_index("train_seed").loc[0]
    out = {
        "schedule": S["name"], "epochs": E, "lambda": lam, "beta_max": beta, "train_seed": 0,
        "family_split": {"n_train": int(len(idx["train"])), "n_val": int(len(idx["val"])),
                         "n_test": int(len(idx["test"])), "vocab_size": V,
                         "selected_epoch": info["selected_epoch"],
                         "best_val_loss": info["best_val_loss_at_beta_max"],
                         "test_composition_mse": te["composition_mse"],
                         "test_property_mse": te["property_mse"],
                         "total_kl_nats_test": kl["total_kl_nats"],
                         "active_units_0p01_test": kl["active_units_0.01"],
                         "wall_clock_seconds": info["wall_clock_seconds"],
                         "mean_predictor_test_mse": mp},
        "formula_split": {"n_train": 2666, "n_val": 380, "n_test": 763,
                          "vocab_size": int(ref["vocab_size"]),
                          "test_composition_mse": float(ref["test_composition_mse"]),
                          "test_property_mse": float(ref["test_property_mse"]),
                          "mean_predictor_test_mse": float(ref["mean_predictor_test_mse"])
                          if "mean_predictor_test_mse" in ref else None,
                          "source": f"results/{S['res']}ox_models.csv, train_seed 0"},
        "ratio_family_over_formula_composition_mse":
            te["composition_mse"] / float(ref["test_composition_mse"]),
        "mse_definition": "sum over composition dimensions of squared error, mean over rows; "
                          "z sampled by reparameterisation with torch seed 12345",
    }
    M.write_json(M.RESULTS / f"{S['res']}family_split.json", out)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
