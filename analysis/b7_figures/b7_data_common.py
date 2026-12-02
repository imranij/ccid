"""b7_data_common.py -- shared settings for the data figures (fig4 to fig7, figS3, figS4).

Builds on b7_style (fonts, palette, 170 mm width). Fixes the order of the six proposal
methods, their short labels (as in the tables of the paper) and one colour and marker per method, so a
method looks the same in every data figure.

Colour roles: navy for the learned model (CVAE-ox), slate and grey for the four model-free
methods, light blue with a slate edge for ion substitution. Every method also has its own
marker shape, so the figures stay readable in grey scale and for colour-blind readers.
Reads no file; FIGS is the output folder of the figure scripts (REV3_ROOT/figs, by default
the folder rev3/figs next to the repository).
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import os
import sys

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))

import pandas as pd

import b7_style as S

ROOT = _pl.Path(_CCID_ROOT)
RES = ROOT / "results"
REV3 = _pl.Path(os.environ.get("REV3_ROOT") or (ROOT.parent / "rev3"))
FIGS = REV3 / "figs"

# fixed order, top to bottom in row plots and in legends
ARMS = ["A", "B", "Bgap", "R", "C", "D"]
LABEL = {"A": "Random", "B": "Frequency", "Bgap": "Gap frequency", "R": "Closed-shell rule",
         "C": "Ion substitution", "D": "CVAE-ox"}

# colour, marker, face colour, marker size (pt), line style for line plots
STYLE = {
    "A":    dict(color=S.GREY,  marker="o", mfc="white",  ms=4.6, ls=(0, (1.2, 1.2))),
    "B":    dict(color=S.GREY,  marker="s", mfc=S.GREY,   ms=4.2, ls=(0, (4, 1.5))),
    "Bgap": dict(color=S.SLATE, marker="D", mfc=S.SLATE,  ms=4.0, ls=(0, (6, 1.5, 1.2, 1.5))),
    "R":    dict(color=S.SLATE, marker="v", mfc="white",  ms=5.0, ls="-"),
    "C":    dict(color=S.SLATE, marker="X", mfc=S.LIGHT,  ms=6.0, ls=(0, (2.5, 1.2))),
    "D":    dict(color=S.NAVY,  marker="^", mfc=S.NAVY,   ms=5.2, ls="-"),
}
LW = {"A": 1.1, "B": 1.1, "Bgap": 1.2, "R": 1.2, "C": 1.2, "D": 2.0}


def setup():
    return S.setup()


def read(name: str) -> pd.DataFrame:
    return pd.read_csv(RES / name, keep_default_na=False)


def run_offsets(n: int = 5, spread: float = 0.44):
    """Fixed vertical offsets for the n runs of one row (run 0 at the top)."""
    if n == 1:
        return [0.0]
    return [spread / 2 - spread * i / (n - 1) for i in range(n)]


def row_dots(ax, rows, values_by_row, style_by_row, mean_halfwidth=0.38, ms_scale=0.85):
    """One row per method: each run as a marker (fixed vertical offset), the mean as a
    short vertical tick across the row. rows: list of y positions."""
    for y, vals, st in zip(rows, values_by_row, style_by_row):
        offs = run_offsets(len(vals))
        for v, o in zip(vals, offs):
            ax.plot([v], [y + o], ls="none", marker=st["marker"], ms=st["ms"] * ms_scale,
                    mfc=st["mfc"], mec=st["color"], mew=0.8, zorder=3)
        m = sum(vals) / len(vals)
        ax.plot([m, m], [y - mean_halfwidth, y + mean_halfwidth], color=S.INK, lw=1.2,
                solid_capstyle="butt", zorder=4)


def save(fig, name: str):
    out = FIGS / name
    fig.savefig(out)
    print("[b7] wrote", out)
    return out


def letter(fig, ax, ch: str, dx_mm: float = 0.0, y: float | None = None) -> None:
    """Panel letter in bold, placed in figure coordinates at the left edge of the axes
    label area (dx_mm to the left of the axes) and at the top of the figure."""
    bb = ax.get_position()
    w_mm = fig.get_figwidth() * 25.4
    x = bb.x0 - dx_mm / w_mm
    fig.text(max(x, 0.002), 0.995 if y is None else y, f"({ch})", fontsize=10, fontweight="bold",
             ha="left", va="top")
