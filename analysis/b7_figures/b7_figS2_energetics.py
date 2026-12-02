"""b7_figS2_energetics.py -- Supplementary figure on the exploratory energetic screen.

(a) CHGNet decomposition energy against binary oxides for each candidate, by population,
    split by the source of the lowest-energy structure (prototype or PyXtal random
    structure); individual points with the median of each group as a horizontal line.
(b) MACE-MP-0 against CHGNet decomposition energy for the same 253 candidates (MACE
    refinement starts from the CHGNet best structure).

Input: results/b4_figure_data.csv. Output: rev3/figs/figS2_energetics.pdf
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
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
OUT = REV3 / "figs" / "figS2_energetics.pdf"

S.setup()
import matplotlib.pyplot as plt

d = pd.read_csv(ROOT / "results" / "b4_figure_data.csv")
assert len(d) == 253
ARMS = ["A", "B", "C", "D", "CVAE_dep"]
LABEL = {"A": "Uniform\nrelabelling", "B": "Frequency\nrelabelling", "C": "Ion\nsubstitution",
         "D": "CVAE-full", "CVAE_dep": "Batch\nfloor"}
SRC = {"prototype": dict(color=S.NAVY, marker="^", mfc=S.NAVY, off=-0.19, label="prototype structure lowest"),
       "random": dict(color=S.SLATE, marker="o", mfc=S.LIGHT, off=0.19, label="random structure lowest")}

fig = plt.figure(figsize=(S.WIDTH_IN, 2.95))
gs = fig.add_gridspec(1, 2, width_ratios=[1.75, 1.0], left=0.085, right=0.99, top=0.9, bottom=0.17, wspace=0.3)
ax = fig.add_subplot(gs[0]); bx = fig.add_subplot(gs[1])

rng = np.random.default_rng(7)  # horizontal jitter only
for i, a in enumerate(ARMS):
    for src, st in SRC.items():
        y = d[(d.arm == a) & (d.structure_source == src)]["dE_chgnet"].to_numpy()
        xj = i + st["off"] + rng.uniform(-0.09, 0.09, len(y))
        ax.scatter(xj, y, s=13, marker=st["marker"], facecolor=st["mfc"], edgecolor=st["color"], linewidth=0.6, zorder=3)
        m = float(np.median(y))
        ax.plot([i + st["off"] - 0.16, i + st["off"] + 0.16], [m, m], color=S.INK, lw=1.6, zorder=4,
                solid_capstyle="butt")
        ax.text(i + st["off"], -0.355, f"{len(y)}", ha="center", va="center", fontsize=8.5, color=S.INK)
ax.text(-0.62, -0.355, r"$n$", ha="center", va="center", fontsize=8.5, style="italic")
ax.axhline(0, color=S.GREY, lw=0.8, ls=":", zorder=1)
ax.set_xticks(range(len(ARMS))); ax.set_xticklabels([LABEL[a] for a in ARMS])
ax.tick_params(axis="x", length=0)
ax.set_xlim(-0.75, len(ARMS) - 0.45)
ax.set_ylim(-0.39, 0.6)
ax.set_ylabel(r"$\Delta E_{\mathrm{dec}}$, CHGNet (eV atom$^{-1}$)")
S.panel_letter(ax, "a", x=-0.115, y=1.035)
h = [Line2D([], [], ls="", marker=st["marker"], mfc=st["mfc"], mec=st["color"], mew=0.6, ms=5, label=st["label"])
     for st in SRC.values()]
h.append(Line2D([], [], color=S.INK, lw=1.6, label="median"))
ax.legend(handles=h, loc="upper left", ncol=1, borderaxespad=0.2, handletextpad=0.4, labelspacing=0.3)

MK = {"A": ("o", S.LIGHT, S.SLATE), "B": ("s", "white", S.SLATE), "C": ("D", S.NAVY, S.NAVY),
      "D": ("^", "white", S.NAVY), "CVAE_dep": ("v", S.SLATE, S.SLATE)}
lim = (-0.32, 0.58)
bx.plot(lim, lim, color=S.GREY, lw=0.8, ls="--", zorder=1)
bx.axhline(0, color=S.GREY, lw=0.6, ls=":", zorder=1); bx.axvline(0, color=S.GREY, lw=0.6, ls=":", zorder=1)
for a in ARMS:
    g = d[d.arm == a]
    mk, fc, ec = MK[a]
    bx.scatter(g.dE_chgnet, g.dE_mace, s=12, marker=mk, facecolor=fc, edgecolor=ec, linewidth=0.6, zorder=3,
               label=LABEL[a].replace("\n", " "))
bx.set_xlim(*lim); bx.set_ylim(*lim)
bx.set_aspect("equal")
bx.set_xticks([-0.2, 0, 0.2, 0.4]); bx.set_yticks([-0.2, 0, 0.2, 0.4])
bx.set_xlabel(r"$\Delta E_{\mathrm{dec}}$, CHGNet (eV atom$^{-1}$)")
bx.set_ylabel(r"$\Delta E_{\mathrm{dec}}$, MACE-MP-0 (eV atom$^{-1}$)")
bx.legend(loc="upper left", handletextpad=0.2, borderaxespad=0.1, labelspacing=0.3, markerscale=1.2, fontsize=8.5)
S.panel_letter(bx, "b", x=-0.36, y=1.035)

OUT.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT)
print("wrote", OUT)
