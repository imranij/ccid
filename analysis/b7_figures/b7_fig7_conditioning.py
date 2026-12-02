"""b7_fig7_conditioning.py -- Figure 7 (fig:conditioning).

Response of CVAE-ox to the requested gap utility (4,000 proposals per training seed and
requested value, top_cations = 4, five training seeds).
(a) mean data u_g of valid output rows that are held-out test formulas and that are
    development formulas (proposal-weighted, column mean_u_g_*_rows), one marker per seed,
    line through the mean over seeds; seed cells without such a formula are left out of
    the mean. Dotted: identity line.
(b) wide-gap held-out targets hit per 4,000 proposals; horizontal line = gap-conditioned
    frequency sampling, first 4,000 proposals of each of its five runs (Bgap_mean).
(c) validity and selectivity.

Inputs: results/b6_conditioning.csv (arm, seed, req_u_g, validity, selectivity,
        n_valid_rows_test, mean_u_g_test_rows, n_valid_rows_dev, mean_u_g_dev_rows,
        widegap_hits), results/b6_conditioning_tests.csv (response, Bgap_mean).
Output: rev3/figs/fig7_conditioning.pdf
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import sys
sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))

import numpy as np
import pandas as pd

import b7_data_common as C
import b7_style as S

C.setup()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

cd = C.read("b6_conditioning.csv")
d = cd[(cd.arm == "D")].copy()
assert (d.is_placeholder.astype(str) == "False").all()
d["req"] = d.req_u_g.astype(float)
d["seed"] = d.seed.astype(int)
assert len(d) == 55 and d.seed.nunique() == 5 and d.req.nunique() == 11
ct = C.read("b6_conditioning_tests.csv").set_index("response")
bgap_hits = float(ct.loc["widegap_hits", "Bgap_mean"])

REQ = np.round(np.arange(0, 1.0001, 0.1), 1)
OFF = {s: (s - 2) * 0.012 for s in range(5)}   # small horizontal offsets per training seed

SER = {  # within this figure: filled navy circle and open slate square
    "first": dict(color=S.NAVY, marker="o", mfc=S.NAVY, ms=3.6, lw=1.6),
    "second": dict(color=S.SLATE, marker="s", mfc="white", ms=3.4, lw=1.2),
}


def numeric(col, mask_col=None):
    v = pd.to_numeric(d[col].replace("", np.nan), errors="coerce")
    if mask_col is not None:
        v = v.where(d[mask_col].astype(int) > 0)
    return v


def series(ax, values, st, label):
    for s in range(5):
        m = d.seed == s
        ax.plot(d.req[m] + OFF[s], values[m], ls="none", marker=st["marker"], ms=st["ms"],
                mfc=st["mfc"], mec=st["color"], mew=0.7, alpha=0.9, zorder=3, clip_on=False)
    mean = values.groupby(d.req).mean()          # mean over seeds, empty cells skipped
    ax.plot(mean.index, mean.values, color=st["color"], lw=st["lw"], zorder=4, label=label)
    return mean


def handle(st, label):
    return Line2D([], [], color=st["color"], lw=st["lw"], marker=st["marker"], ms=st["ms"],
                  mfc=st["mfc"], mec=st["color"], mew=0.7, label=label)


fig, axes = plt.subplots(1, 3, figsize=(S.WIDTH_IN, 64 * S.MM))
fig.subplots_adjust(left=0.07, right=0.99, top=0.90, bottom=0.19, wspace=0.40)

# (a) data gap utility of outputs
ax = axes[0]
ax.plot([0, 1], [0, 1], color=S.GREY, lw=0.8, ls=(0, (1, 1.5)), zorder=1)
ax.text(0.40, 0.355, "identity", ha="center", va="top", fontsize=8, color=S.GREY, rotation=45,
        rotation_mode="anchor", transform_rotates_text=True)
mt = series(ax, numeric("mean_u_g_test_rows", "n_valid_rows_test"), SER["first"], "test formulas")
md = series(ax, numeric("mean_u_g_dev_rows", "n_valid_rows_dev"), SER["second"], "development formulas")
ax.set_ylim(-0.02, 1.02)
ax.set_ylabel(r"Mean data $u_g$ of outputs")
ax.legend(handles=[handle(SER["first"], "test"),
                   handle(SER["second"], "development")],
          loc="lower right", bbox_to_anchor=(1.03, -0.02), fontsize=8, handlelength=1.8,
          borderaxespad=0.2)

# (b) wide-gap held-out targets hit
ax = axes[1]
ax.axhline(bgap_hits, color=S.SLATE, lw=1.0, ls=(0, (4, 2)), zorder=1)
ax.text(0.02, bgap_hits + 0.6, f"Gap frequency, {bgap_hits:.1f}", ha="left", va="bottom",
        fontsize=8, color=S.SLATE)
mh = series(ax, d.widegap_hits.astype(float), SER["first"], "CVAE-ox")
ax.set_ylim(0, 26)
ax.yaxis.set_major_locator(MultipleLocator(5))
ax.set_ylabel("Wide-gap targets hit\nper 4,000 proposals")

# (c) validity and selectivity
ax = axes[2]
mv = series(ax, d.validity.astype(float), SER["first"], "validity")
ms_ = series(ax, d.selectivity.astype(float), SER["second"], "selectivity")
ax.set_ylim(0, 1.0)
ax.set_ylabel("Share")
ax.legend(handles=[handle(SER["second"], "selectivity"), handle(SER["first"], "validity")],
          loc="upper left", fontsize=8, handlelength=1.8, borderaxespad=0.2)

for ax, ch in zip(axes, "abc"):
    ax.set_xlim(-0.04, 1.04)
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.set_xlabel(r"Requested gap utility $u_g$")
    if ch != "b":
        ax.yaxis.set_major_locator(MultipleLocator(0.2))
    C.letter(fig, ax, ch, dx_mm=11)

print("[b7] means per request")
print(pd.DataFrame({"test_u_g": mt, "dev_u_g": md, "widegap_hits": mh, "validity": mv,
                    "selectivity": ms_}).round(3).to_string())
C.save(fig, "fig7_conditioning.pdf")
