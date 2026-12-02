"""b7_fig1_concept.py -- Figure 1 (conceptual, Introduction): fig1_concept.pdf

The usual evaluation of a composition generator (one learned model, a chemical filter,
metrics read on their own) set against the evaluation of this paper (six proposal methods,
among them model-free ones, through the identical filter, then the same measurements).
The figure contains no numbers.

Reads no result file. Writes fig1_concept.pdf to b7_common.FIG_DIR (B7_FIG_DIR, by default
the folder rev3/figs next to the repository).
Run from the repository root:  python analysis/b7_figures/b7_fig1_concept.py
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b7_figures")
import b7_common as F  # noqa: E402

H = 109.0
c = F.Canvas(H)

# columns (x, width): proposal, filter, measurement, reading
X0, X1 = 4.0, 166.0
WP, WF, WM, WR = 32.5, 24.5, 36.0, 30.0
GAP = ((X1 - X0) - (WP + WF + WM + WR)) / 3
xP = X0
xF = xP + WP + GAP
xM = xF + WF + GAP
xR = xM + WM + GAP
cols = [(xP, WP), (xF, WF), (xM, WM), (xR, WR)]

# column headings
for (x, w), s in zip(cols, ["Proposal method", "Chemical filter", "Measurement", "Reading"]):
    c.text(x + w / 2, 3.2, s, size=F.TITLE_PT, weight="bold", container=(x - 3, 0.3, w + 6, 6))


def arrow_with_label(x_left, x_right, y, label, label_above=True):
    c.block_arrow(x_left + 0.8, y, x_right - 0.8, y, tag=label[0])
    ly = y - 2.7 - 2 * F.LINE_MM if label_above else y + 2.7
    c.lines((x_left + x_right) / 2, ly, label, container=(x_left, ly - 0.2, x_right - x_left,
                                                            2 * F.LINE_MM + 0.4))


# ------------------------------------------------------------------ band (a): usual
ya, ha = 7.0, 25.0
c.frame(0.4, ya, 169.2, ha, "Usual evaluation")
yc, hc = ya + 6.3, 17.0
c.card(xP, yc, WP, hc, "Learned model", ["one trained generator,", "no baseline"], "slate")
c.card(xF, yc, WF, hc, "Chemical filter", ["stoichiometry,", "charge balance,", "element list"],
       "slate")
c.card(xM, yc, WM, hc, "Reported metrics", ["validity, uniqueness,", "novelty"], "light")
c.card(xR, yc, WR, hc, "Model credited", ["method and filter", "not separated"], "light")
ymid = yc + 5.2 + (hc - 5.2) / 2
arrow_with_label(xP + WP, xF, ymid + 1.5, ["fraction", "vectors"])
arrow_with_label(xF + WF, xM, ymid + 1.5, ["valid", "formulas"])
arrow_with_label(xM + WM, xR, ymid + 1.5, ["single", "values"])

# ------------------------------------------------------------------ band (b): this study
yb = ya + ha + 3.0
hb = H - 0.6 - yb
c.frame(0.4, yb, 169.2, hb, "Evaluation in this study", grey=True)
ysf = yb + 6.0                        # sub-frame top
pad = 1.6
y_cards = ysf + 6.0
h_stack = hb - (y_cards - yb) - pad - 1.6
# proposal methods (slate), three cards
n = 3
g = 3.0
hp = (h_stack - (n - 1) * g) / n
c.frame(xP - pad, ysf, WP + 2 * pad, h_stack + (y_cards - ysf) + pad, "Six proposal methods")
prop = [
    ("Model-free methods", ["Random, Frequency,", "Gap frequency,", "Closed-shell rule"]),
    ("Ion substitution", ["substitute ions in", "known parent oxides"]),
    ("Learned model", ["CVAE-ox, conditioned", "on gap utility"]),
]
for i, (t, b) in enumerate(prop):
    c.card(xP, y_cards + i * (hp + g), WP, hp, t, b, "slate")
# measurements (navy): three shared cards in a group, conditioning card for CVAE-ox only
gm = 2.0
G = 4.4                                    # gap between the shared group and the CVAE-ox card
hm = (h_stack - 2 * gm - G) / 4
y_shared_end = y_cards + 3 * hm + 2 * gm
c.frame(xM - pad, ysf, WM + 2 * pad, y_shared_end + pad - ysf, "Shared measurements",
        grey=True)
meas = [
    ("Proportions", ["validity, distinct,", "selectivity"]),
    ("Absolute yield", ["novel chemically", "acceptable formulas"]),
    ("Held-out rediscovery", ["withheld known", "oxides recovered"]),
]
for i, (t, b) in enumerate(meas):
    c.card(xM, y_cards + i * (hm + gm), WM, hm, t, b, "navy")
y_cond = y_shared_end + G
c.card(xM, y_cond, WM, hm, "Conditioning response", ["CVAE-ox only, against", "requested gap utility"],
       "navy")
# thin connector: the conditioning test applies to the learned model only
y_conn = y_cond + 5.2 + (hm - 5.2) / 2
y_lm = y_cards + 2 * (hp + g)
assert y_lm + 0.5 < y_conn < y_lm + hp - 0.5
c.connector([(xP + WP, y_conn), (xM, y_conn)], lw_pt=0.6, ls=(0, (3, 2)))
# identical filter and reading (navy), centred on the shared group
ymid_b = y_cards + (y_shared_end - y_cards) / 2
hf = 5.2 + 4 * F.LINE_MM + 2.2
c.card(xF, ymid_b - hf / 2, WF, hf, "Identical filter",
       ["same code and", "settings, same", "number of proposals", "for every method"],
       "navy")
hr = 5.2 + 4 * F.LINE_MM + 2.2
c.card(xR, ymid_b - hr / 2, WR, hr, "Matched comparison",
       ["each value read", "against model-free", "baselines, with", "intervals over runs"],
       "navy")
ay = ymid_b + 1.5
arrow_with_label(xP + WP + pad, xF, ay, ["fraction", "vectors"])
arrow_with_label(xF + WF, xM - pad, ay, ["valid", "formulas"])
arrow_with_label(xM + WM + pad, xR, ay, ["per-run", "values"])

problems = c.check()
out = _pl.Path(F.FIG_DIR) / "fig1_concept.pdf"
c.save(str(out), png_dir=str(out.parent))
print("wrote", out)
sys.exit(1 if problems else 0)
