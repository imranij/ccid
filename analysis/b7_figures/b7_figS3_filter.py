"""b7_figS3_filter.py -- Supplementary figure on filter sensitivity (fig:si-filter).

Mean over five runs of (a) yield and (b) selectivity for the six proposal methods under
the reference filter setting and the eight one-at-a-time changes. One row per setting;
within a row each method has its own small vertical offset so that markers do not hide
each other.

Input: results/b6_filter_sensitivity.csv (arm, factor, setting, yield_mean,
selectivity_mean, n_runs). Output: rev3/figs/figS3_filter.pdf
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
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, MultipleLocator

fs = C.read("b6_filter_sensitivity.csv")
fs = fs[fs.arm.isin(C.ARMS)]
assert (fs.n_runs.astype(int) == 5).all()

# (factor, setting) -> row label, same wording as the SI table
SETTINGS = [
    (("reference", "reference"), "Reference (top-4)"),
    (("top_cations", "2"), "Top cations 2"),
    (("top_cations", "3"), "Top cations 3"),
    (("max_count", "3"), "Max count 3"),
    (("max_count", "6"), "Max count 6"),
    (("oxygen_range", "1-8"), "Oxygen 1–8"),
    (("oxygen_range", "1-16"), "Oxygen 1–16"),
    (("whitelist", "off"), "Whitelist off"),
    (("ox_table", "pymatgen"), "pymatgen states"),
]
OFFS = {a: 0.25 - 0.5 * i / (len(C.ARMS) - 1) for i, a in enumerate(C.ARMS)}

fig, axes = plt.subplots(1, 2, figsize=(S.WIDTH_IN, 100 * S.MM), sharey=True)
fig.subplots_adjust(left=0.145, right=0.975, top=0.94, bottom=0.20, wspace=0.13)
ys = list(range(len(SETTINGS)))[::-1]

PANELS = [("yield_mean", "Yield (formulas per 20,000 proposals, mean of 5 runs)", (0, 4150), 1000,
           FuncFormatter(lambda v, _p: f"{v:,.0f}")),
          ("selectivity_mean", "Selectivity (chem-pass share, mean of 5 runs)", (0, 1.0), 0.2,
           FuncFormatter(lambda v, _p: f"{v:.1f}"))]

for ax, (col, xlabel, xlim, step, fmt), ch in zip(axes, PANELS, "ab"):
    for y in ys:
        if y % 2 == 0:
            ax.axhspan(y - 0.5, y + 0.5, color="#F1F3F6", zorder=0, lw=0)
    for y, ((factor, setting), _lab) in zip(ys, SETTINGS):
        sub = fs[(fs.factor == factor) & (fs.setting.astype(str) == setting)].set_index("arm")
        assert set(sub.index) == set(C.ARMS), (factor, setting)
        for arm in C.ARMS:
            st = C.STYLE[arm]
            ax.plot([float(sub.loc[arm, col])], [y + OFFS[arm]], ls="none", marker=st["marker"],
                    ms=st["ms"] * 0.95, mfc=st["mfc"], mec=st["color"], mew=0.8, zorder=3)
    ax.set_xlim(*xlim)
    ax.xaxis.set_major_locator(MultipleLocator(step))
    ax.xaxis.set_major_formatter(fmt)
    ax.grid(axis="x", color="#DADDE2", lw=0.6, zorder=1)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_ylim(-0.5, len(SETTINGS) - 0.5)
    ax.tick_params(axis="y", length=0)
    C.letter(fig, ax, ch, dx_mm=24 if ch == "a" else 2)

axes[0].set_yticks(ys)
axes[0].set_yticklabels([lab for _k, lab in SETTINGS])

handles = [Line2D([], [], ls="none", marker=C.STYLE[a]["marker"], ms=C.STYLE[a]["ms"],
                  mfc=C.STYLE[a]["mfc"], mec=C.STYLE[a]["color"], mew=0.8, label=C.LABEL[a])
           for a in C.ARMS]
fig.legend(handles=handles, loc="lower center", ncol=6, bbox_to_anchor=(0.53, 0.0),
           fontsize=8.5, handletextpad=0.25, columnspacing=1.0)

C.save(fig, "figS3_filter.pdf")
