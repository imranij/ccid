"""b7_fig5_yield.py -- Figure 5 (fig:yield).

(a) Yield per run (distinct, novel, chem-pass formulas per 20,000 proposals) at top_cations = 4,
    one marker per run, black tick = mean of the five runs.
(b) Cumulative yield against the number of proposals, runs 0 to 4 concatenated in order
    (grid of 1,000 proposals up to 100,000), one line per method, labelled at the line end.

Inputs: results/b6_run_table.csv (arm, top_cations, run, yield),
        results/b6_cumulative.csv (arm, top_cations, proposals, cum_yield).
Output: rev3/figs/fig5_yield.pdf
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import sys
sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))

import numpy as np

import b7_data_common as C
import b7_style as S

C.setup()
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MultipleLocator

rt = C.read("b6_run_table.csv")
rt = rt[rt.top_cations.astype(int) == 4]
cu = C.read("b6_cumulative.csv")
cu = cu[cu.top_cations.astype(int) == 4]

fig = plt.figure(figsize=(S.WIDTH_IN, 66 * S.MM))
axa = fig.add_axes([0.135, 0.19, 0.29, 0.72])
axb = fig.add_axes([0.525, 0.19, 0.31, 0.72])
thousands = FuncFormatter(lambda v, _p: f"{v:,.0f}")

# (a) yield per run
ys = list(range(len(C.ARMS)))[::-1]
vals = []
for arm in C.ARMS:
    r = rt[rt.arm == arm].sort_values("run")
    assert len(r) == 5, arm
    vals.append([float(v) for v in r["yield"]])
C.row_dots(axa, ys, vals, [C.STYLE[a] for a in C.ARMS])
axa.set_xlim(0, 4200)
axa.xaxis.set_major_locator(MultipleLocator(1000))
axa.xaxis.set_major_formatter(thousands)
axa.grid(axis="x", color="#E3E5E8", lw=0.6, zorder=0)
axa.set_axisbelow(True)
axa.set_xlabel("Yield per run (formulas per 20,000 proposals)")
axa.set_ylim(-0.6, len(C.ARMS) - 0.4)
axa.set_yticks(ys)
axa.set_yticklabels([C.LABEL[a] for a in C.ARMS])
axa.tick_params(axis="y", length=0)
for t, a in zip(axa.get_yticklabels(), C.ARMS):
    if a == "D":
        t.set_color(S.NAVY); t.set_fontweight("bold")
C.letter(fig, axa, "a", dx_mm=23)

# (b) cumulative yield
for x in (20000, 40000, 60000, 80000):
    axb.axvline(x, color="#E3E5E8", lw=0.6, zorder=0)
ends = {}
for arm in C.ARMS:
    d = cu[cu.arm == arm].sort_values("proposals")
    x = np.r_[0, d.proposals.astype(float).values]
    y = np.r_[0, d.cum_yield.astype(float).values]
    assert x[-1] == 100000 and len(d) == 100, arm
    st = C.STYLE[arm]
    axb.plot(x, y, color=st["color"], ls=st["ls"], lw=C.LW[arm], zorder=3 if arm != "D" else 4)
    # marker at each run boundary to tie the line to its method
    idx = np.searchsorted(x, [20000, 40000, 60000, 80000, 100000])
    axb.plot(x[idx], y[idx], ls="none", marker=st["marker"], ms=st["ms"] * 0.9, mfc=st["mfc"],
             mec=st["color"], mew=0.8, zorder=5)
    ends[arm] = y[-1]

axb.set_xlim(0, 100000)
axb.set_ylim(0, 14000)
axb.xaxis.set_major_locator(MultipleLocator(20000))
axb.xaxis.set_major_formatter(thousands)
axb.yaxis.set_major_locator(MultipleLocator(2000))
axb.yaxis.set_major_formatter(thousands)
axb.set_xlabel("Proposals (runs 0 to 4 in order)")
axb.set_ylabel("Cumulative yield (formulas)")
C.letter(fig, axb, "b", dx_mm=16)

# direct labels at the line ends, spread apart so that no two overlap
min_gap = 900.0  # data units, about one text line at this axis height
order = sorted(ends, key=lambda a: ends[a])
pos = {}
last = -1e9
for a in order:
    p = max(ends[a], last + min_gap)
    pos[a] = p
    last = p
top = 14000 - 250
if last > top:  # push down from the top if the highest label went beyond the axis
    shift = last - top
    for a in reversed(order):
        pos[a] -= shift
        nxt = pos[a]
        below = [b for b in order if pos[b] < nxt and b != a]
        shift = max(0.0, (max(pos[b] for b in below) + min_gap - nxt) if below else 0.0)
        if shift <= 0:
            break
for a in C.ARMS:
    st = C.STYLE[a]
    axb.annotate(C.LABEL[a], xy=(100000, ends[a]), xytext=(103500, pos[a]),
                 textcoords="data", va="center", ha="left", fontsize=8.5, annotation_clip=False,
                 color=S.NAVY if a == "D" else S.INK, fontweight="bold" if a == "D" else "normal",
                 arrowprops=dict(arrowstyle="-", color="#9AA0A8", lw=0.5,
                                 shrinkA=0, shrinkB=1) if abs(pos[a] - ends[a]) > 150 else None)

C.save(fig, "fig5_yield.pdf")
