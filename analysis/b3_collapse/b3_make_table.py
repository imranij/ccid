"""b3_make_table.py -- cell means over seeds and the booktabs table body.

Reads results/b3_collapse_table.csv, writes results/b3_collapse_cells.csv (mean and s.d. per
cell) and results/b3_collapse_table.tex (booktabs body, tabular column spec in the first line).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

import b3_common as B

df = pd.read_csv(B.RESULTS / "b3_collapse_table.csv")
df["cell"] = df["floor"] + "|" + df["beta_max"].astype(str) + "|" + df["cond_mode"]
df.loc[df["tag"] == "deposited", "cell"] = "deposited"

ORDER = [
    ("none|0.1|normal", "None", "0.1", "conditional"),
    ("batch_total|0.1|normal", "Batch total, 16 nats", "0.1", "conditional"),
    ("per_dim|0.1|normal", r"Per dimension, $\lambda=0.5$", "0.1", "conditional"),
    ("none|0.01|normal", "None", "0.01", "conditional"),
    ("batch_total|0.01|normal", "Batch total, 16 nats", "0.01", "conditional"),
    ("per_dim|0.01|normal", r"Per dimension, $\lambda=0.5$", "0.01", "conditional"),
    ("none|0.1|zero", "None", "0.1", "removed (zero)"),
    ("none|0.1|noisy", "None", "0.1", r"noisy condition, s.d.\ 0.3"),
    ("deposited", "Batch total, 16 nats", "0.1", "conditional, GPU run"),
]
COLS = ["kl_total_train", "au_kl_0.01", "au_kl_lambda+0.01", "decoder_dims_sd_gt_1e-4", "decoder_sd_over_z",
        "agg_post_kl_moment", "distinct_valid_top4", "distinct_valid_top3", "test_composition_mse"]

cells = []
for key, floor, beta, cond in ORDER:
    g = df[df["cell"] == key]
    if g.empty:
        continue
    r = {"cell": key, "floor": floor, "beta_max": beta, "condition": cond, "n_seeds": len(g),
         "tags": ";".join(g["tag"])}
    for c in COLS:
        r[c + "_mean"] = float(g[c].mean())
        r[c + "_sd"] = float(g[c].std(ddof=1)) if len(g) > 1 else np.nan
    cells.append(r)
cells = pd.DataFrame(cells)
cells.to_csv(B.RESULTS / "b3_collapse_cells.csv", index=False)


def fmt(r, c, nd, sci=False):
    m, s = r[c + "_mean"], r[c + "_sd"]
    if sci:
        e = int(np.floor(np.log10(abs(m)))) if m != 0 else 0
        mm = m / 10 ** e
        txt = f"{mm:.1f}" + (rf" \pm {s / 10 ** e:.1f}" if np.isfinite(s) else "")
        return rf"${txt}\times10^{{{e}}}$" if not np.isfinite(s) else rf"$({txt})\times10^{{{e}}}$"
    txt = f"{m:.{nd}f}"
    if np.isfinite(s):
        txt += rf" \pm {s:.{nd}f}"
    return f"${txt}$"


lines = [
    "% tabular spec: llcl rrrrrrrr",
    r"\toprule",
    r"KL floor & $\beta_{\max}$ & Seeds & Condition input & KL (nats) & AU$_{0.01}$ & AU$_{\lambda+0.01}$ & "
    r"Decoder dims & Decoder s.d.\ over $z$ & Agg.\ KL (nats) & Distinct valid & Test MSE \\",
    r"\midrule",
]
for i, r in cells.iterrows():
    if r["cell"] in ("none|0.1|zero", "deposited"):
        lines.append(r"\midrule")
    lines.append(" & ".join([
        r["floor"], r["beta_max"], str(r["n_seeds"]), r["condition"],
        fmt(r, "kl_total_train", 2), fmt(r, "au_kl_0.01", 1 if r["n_seeds"] > 1 else 0),
        fmt(r, "au_kl_lambda+0.01", 1 if r["n_seeds"] > 1 else 0),
        fmt(r, "decoder_dims_sd_gt_1e-4", 1 if r["n_seeds"] > 1 else 0),
        fmt(r, "decoder_sd_over_z", 0, sci=True), fmt(r, "agg_post_kl_moment", 3),
        fmt(r, "distinct_valid_top4", 0), fmt(r, "test_composition_mse", 4),
    ]) + r" \\")
lines.append(r"\bottomrule")
(B.RESULTS / "b3_collapse_table.tex").write_text("\n".join(lines) + "\n")
print(cells[["cell", "n_seeds"] + [c + "_mean" for c in COLS]].to_string())
print("\n".join(lines))
