"""b7_fig6_rediscovery.py -- Figure 6 (fig:rediscovery).

Held-out rediscovery at top_cations = 4, hits pooled over the five runs of each method.
(a) one panel per target set (all test, wide-gap, low-hull). The light-blue bar runs from
    zero to the number of reachable targets (the most any method could hit); the marker on a
    stem is the number of distinct targets hit.
(b) the all-test hits split by the number of cations of the target formula (2, 3 and 4;
    no one-cation test formula is reachable at this setting).
CVAE-full is left out because its training rows contain most test formulas.

Inputs: results/b6_rediscovery.csv (arm, top_cations, run == 'pooled', target_set,
        targets_withheld_from_arm, n_targets, hits, reachable_targets),
        results/b6_rediscovery_breakdown.csv (split_by == 'n_cations', value, n_targets,
        reachable_targets, hits_pooled).
Output: rev3/figs/fig6_rediscovery.pdf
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
from matplotlib.ticker import MaxNLocator

rd = C.read("b6_rediscovery.csv")
rd = rd[(rd.top_cations.astype(int) == 4) & (rd.run == "pooled") & rd.arm.isin(C.ARMS)]
bk = C.read("b6_rediscovery_breakdown.csv")
bk = bk[(bk.top_cations.astype(int) == 4) & (bk.split_by == "n_cations") & (bk.target_set == "test_all")
        & bk.arm.isin(C.ARMS)]
assert (rd.targets_withheld_from_arm.astype(str) == "True").all()

TOP = [("test_all", "All test"), ("test_wide_gap", "Wide-gap test"), ("test_low_hull", "Low-hull test")]
BOTTOM = [("2", "All test, two cations"), ("3", "All test, three cations"), ("4", "All test, four cations")]

fig, axes = plt.subplots(2, 3, figsize=(S.WIDTH_IN, 112 * S.MM), sharey=True)
fig.subplots_adjust(left=0.135, right=0.985, top=0.905, bottom=0.085, wspace=0.14, hspace=0.62)
ys = list(range(len(C.ARMS)))[::-1]


def draw(ax, hits: dict, reach: int, n_all: int, title: str):
    for y, arm in zip(ys, C.ARMS):
        st = C.STYLE[arm]
        ax.barh(y, reach, height=0.62, color=S.LIGHT, edgecolor="none", zorder=1)
        h = hits[arm]
        ax.plot([0, h], [y, y], color=st["color"], lw=1.2, zorder=2, solid_capstyle="butt")
        ax.plot([h], [y], ls="none", marker=st["marker"], ms=st["ms"] * 1.1, mfc=st["mfc"],
                mec=st["color"], mew=0.8, zorder=3, clip_on=False)
        # hit count in a fixed column to the right of the reachable ceiling
        ax.text(reach * 1.20, y, f"{h:d}", va="center", ha="right", fontsize=8.5,
                color=S.NAVY if arm == "D" else S.INK,
                fontweight="bold" if arm == "D" else "normal", zorder=4)
    ax.axvline(reach, color=S.SLATE, lw=0.8, ls=(0, (2, 1.5)), zorder=1.5)
    ax.set_xlim(0, reach * 1.22)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=5, integer=True, steps=[1, 2, 2.5, 5, 10]))
    ax.set_title(f"{title}\n{reach} of {n_all} targets reachable", fontsize=8.5, loc="left", pad=3)
    ax.set_ylim(-0.6, len(C.ARMS) - 0.4)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("Targets hit (5 runs pooled)")


for ax, (ts, title) in zip(axes[0], TOP):
    d = rd[rd.target_set == ts].set_index("arm")
    reach = int(d.reachable_targets.astype(int).unique().item())
    n_all = int(d.n_targets.astype(int).unique().item())
    assert (d.hits.astype(int) <= reach).all()
    draw(ax, {a: int(d.loc[a, "hits"]) for a in C.ARMS}, reach, n_all, title)

for ax, (nc, title) in zip(axes[1], BOTTOM):
    d = bk[bk.value.astype(str) == nc].set_index("arm")
    reach = int(d.reachable_targets.astype(int).unique().item())
    n_all = int(d.n_targets.astype(int).unique().item())
    draw(ax, {a: int(d.loc[a, "hits_pooled"]) for a in C.ARMS}, reach, n_all, title)

# the three cation groups must add up to the all-test hits (no one-cation target is reachable)
one = bk[bk.value.astype(str) == "1"]
assert (one.reachable_targets.astype(int) == 0).all()
tot = bk[bk.value.astype(str).isin(["2", "3", "4"])].groupby("arm").hits_pooled.apply(lambda s: s.astype(int).sum())
alltest = rd[rd.target_set == "test_all"].set_index("arm").hits.astype(int)
assert (tot.loc[C.ARMS] == alltest.loc[C.ARMS]).all()

for row in axes:
    row[0].set_yticks(ys)
    row[0].set_yticklabels([C.LABEL[a] for a in C.ARMS])
    for t, a in zip(row[0].get_yticklabels(), C.ARMS):
        if a == "D":
            t.set_color(S.NAVY); t.set_fontweight("bold")
C.letter(fig, axes[0][0], "a", dx_mm=23)
C.letter(fig, axes[1][0], "b", dx_mm=23, y=axes[1][0].get_position().y1 + 0.075)

C.save(fig, "fig6_rediscovery.pdf")
