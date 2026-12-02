"""b7_figS1_collapse.py -- Supplementary figure on latent-collapse diagnostics.

(a) KL of each latent dimension against N(0, I), averaged over the 20,118 training records,
    dimensions sorted from largest to smallest, for the six loss variants (floor type x
    beta_max) at initialisation seed 42.
(b) Per-coordinate decoder sensitivity (s.d. of the decoded composition, averaged over the
    77 elements, when one latent coordinate varies and the others are held at 0), sorted.

Input: results/b3_collapse_table.csv (columns kl_per_dim_sorted, decoder_sd_per_dim_sorted).
Output: rev3/figs/figS1_collapse.pdf
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))

import numpy as np
import pandas as pd
from matplotlib.lines import Line2D

import b7_style as S

ROOT = _pl.Path(_CCID_ROOT)
REV3 = _pl.Path(os.environ.get("REV3_ROOT") or (ROOT.parent / "rev3"))
OUT = REV3 / "figs" / "figS1_collapse.pdf"

S.setup()
import matplotlib.pyplot as plt

t = pd.read_csv(ROOT / "results" / "b3_collapse_table.csv").set_index("tag")

# (tag, floor, beta_max); every tag here has initialisation seed 42
MODELS = [
    ("fb0.0_b0.1", "none", 0.1), ("buggy_b0.1", "batch", 0.1), ("fb0.5_b0.1", "perdim", 0.1),
    ("fb0.0_b0.01", "none", 0.01), ("b3_buggy_b0.01_s42", "batch", 0.01), ("fb0.5_b0.01", "perdim", 0.01),
]
for tag, _, beta in MODELS:
    assert int(t.loc[tag, "init_seed"]) == 42 and float(t.loc[tag, "beta_max"]) == beta, tag

STYLE = {  # floor -> colour, marker, marker size, line width, z-order
    "none": dict(color=S.SLATE, marker="o", ms=3.4, lw=1.0, z=4),
    "batch": dict(color=S.LIGHT, marker="s", ms=5.2, lw=3.2, z=2),
    "perdim": dict(color=S.NAVY, marker="^", ms=4.0, lw=1.2, z=3),
}
LS = {0.1: "-", 0.01: (0, (4, 2))}
FLOOR_NAME = {"none": "no floor", "batch": "batch-total floor, 16 nats", "perdim": r"per-dimension floor, $\lambda$ = 0.5"}

fig, axes = plt.subplots(1, 2, figsize=(S.WIDTH_IN, 2.85))
fig.subplots_adjust(left=0.075, right=0.985, top=0.92, bottom=0.30, wspace=0.28)
x = np.arange(1, 33)

for ax, col in zip(axes, ["kl_per_dim_sorted", "decoder_sd_per_dim_sorted"]):
    for tag, floor, beta in MODELS:
        st = STYLE[floor]
        y = np.array(json.loads(t.loc[tag, col]), dtype=float)
        filled = beta == 0.1
        ax.plot(x, y, ls=LS[beta], color=st["color"], lw=st["lw"], zorder=st["z"],
                marker=st["marker"], ms=st["ms"], markevery=1,
                mfc=st["color"] if filled else "white",
                mec=S.SLATE if floor == "batch" else st["color"], mew=0.7)

ax = axes[0]
ax.axhline(0.5, color=S.GREY, lw=0.8, ls=":", zorder=1)
ax.text(32.3, 0.53, r"per-dimension floor $\lambda$ = 0.5 nats", ha="right", va="bottom", fontsize=8.5, color=S.SLATE)
ax.set_xlim(0, 33); ax.set_ylim(-0.03, 1.3)
ax.set_xticks([1, 8, 16, 24, 32])
ax.set_xlabel("Latent dimension, ranked by KL")
ax.set_ylabel("KL per dimension (nats)")
S.panel_letter(ax, "a", x=-0.16)

ax = axes[1]
ax.set_yscale("log")
ax.axhline(1e-4, color=S.GREY, lw=0.8, ls=":", zorder=1)
ax.text(32.3, 1.12e-4, r"threshold $10^{-4}$", ha="right", va="bottom", fontsize=8.5, color=S.SLATE)
ax.set_xlim(0, 33); ax.set_ylim(1.2e-5, 3e-3)
ax.set_xticks([1, 8, 16, 24, 32])
ax.set_yticks([1e-5, 1e-4, 1e-3]); ax.set_yticklabels([r"$10^{-5}$", r"$10^{-4}$", r"$10^{-3}$"]); ax.minorticks_off()
ax.set_xlabel("Latent coordinate, ranked by sensitivity")
ax.set_ylabel("Decoder s.d. (element fraction)")
S.panel_letter(ax, "b", x=-0.16)

handles = []
for floor in ("none", "batch", "perdim"):
    for beta in (0.1, 0.01):
        st = STYLE[floor]
        handles.append(Line2D([], [], ls=LS[beta], color=st["color"], lw=st["lw"], marker=st["marker"], ms=st["ms"],
                              mfc=st["color"] if beta == 0.1 else "white",
                              mec=S.SLATE if floor == "batch" else st["color"], mew=0.7,
                              label=rf"{FLOOR_NAME[floor]}, $\beta_{{\max}}$ = {beta}"))
fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, 0.0), handlelength=3.2,
           columnspacing=1.6, borderaxespad=0.3)

OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT)
print("wrote", OUT)
