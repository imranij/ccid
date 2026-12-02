"""b7_fig4_counts.py -- Figure 4 (fig:counts).

Per method at the primary filter setting (top_cations = 4): (a) validity, (b) distinct valid
formulas per run, (c) selectivity. Each of the five runs is one marker; the black tick is
the mean of the five runs. Linear axes from zero.

Input: results/b6_run_table.csv (columns arm, top_cations, run, validity, distinct_valid,
selectivity). Output: rev3/figs/fig4_counts.pdf
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import sys
sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))

import b7_data_common as C
import b7_style as S

C.setup()
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

rt = C.read("b6_run_table.csv")
rt = rt[rt.top_cations.astype(int) == 4]

PANELS = [
    ("validity", "Validity (valid share of proposals)", (0, 0.72), 0.1, "{:.1f}"),
    ("distinct_valid", "Distinct valid formulas per run", (0, 8800), 2000, "{:,.0f}"),
    ("selectivity", "Selectivity (chem-pass share)", (0, 0.72), 0.1, "{:.1f}"),
]

fig, axes = plt.subplots(1, 3, figsize=(S.WIDTH_IN, 58 * S.MM), sharey=True)
fig.subplots_adjust(left=0.135, right=0.985, top=0.90, bottom=0.20, wspace=0.12)
ys = list(range(len(C.ARMS)))[::-1]          # Random at the top

for ax, (col, xlabel, xlim, step, fmt), letter in zip(axes, PANELS, "abc"):
    vals = []
    for arm in C.ARMS:
        r = rt[rt.arm == arm].sort_values("run")
        assert len(r) == 5, (arm, col)
        vals.append([float(v) for v in r[col]])
    C.row_dots(ax, ys, vals, [C.STYLE[a] for a in C.ARMS])
    ax.set_xlim(*xlim)
    ax.xaxis.set_major_locator(MultipleLocator(step))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _p, f=fmt: f.format(v)))
    ax.grid(axis="x", color="#E3E5E8", lw=0.6, zorder=0)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_ylim(-0.6, len(C.ARMS) - 0.4)
    ax.tick_params(axis="y", length=0)
    C.letter(fig, ax, letter, dx_mm=23 if letter == "a" else 2)

axes[0].set_yticks(ys)
axes[0].set_yticklabels([C.LABEL[a] for a in C.ARMS])
for t, a in zip(axes[0].get_yticklabels(), C.ARMS):
    if a == "D":
        t.set_color(S.NAVY); t.set_fontweight("bold")

C.save(fig, "fig4_counts.pdf")
