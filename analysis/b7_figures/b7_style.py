"""b7_style.py -- shared matplotlib settings for the b7 Supplementary figures.

House palette (navy, slate, light blue), a Times-metric serif, vector PDF with embedded
TrueType fonts, 170 mm width. Reads no file and writes no file.
"""
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

NAVY = "#1F3864"
SLATE = "#3F4A5A"
LIGHT = "#BDD7EE"
ARROW = "#2F4B7C"
GREY = "#8A9099"
INK = "#1A1A1A"
MM = 1 / 25.4
WIDTH_IN = 170 * MM


def setup() -> str:
    names = {f.name for f in font_manager.fontManager.ttflist}
    face = "Times New Roman" if "Times New Roman" in names else "Liberation Serif"
    plt.rcParams.update({
        "font.family": "serif", "font.serif": [face], "mathtext.fontset": "custom",
        "mathtext.rm": face, "mathtext.it": face + ":italic", "mathtext.bf": face + ":bold",
        "font.size": 9, "axes.labelsize": 9, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "legend.fontsize": 8.5, "axes.linewidth": 0.7, "xtick.major.width": 0.7,
        "ytick.major.width": 0.7, "axes.edgecolor": "#404040", "text.color": INK,
        "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
        "pdf.fonttype": 42, "ps.fonttype": 42, "axes.spines.top": False, "axes.spines.right": False,
        "legend.frameon": False, "savefig.dpi": 300,
    })
    return face


def panel_letter(ax, letter: str, x: float = -0.13, y: float = 1.02) -> None:
    ax.text(x, y, f"({letter})", transform=ax.transAxes, fontsize=10, fontweight="bold",
            va="bottom", ha="left")
