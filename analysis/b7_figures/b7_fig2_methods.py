"""b7_fig2_methods.py -- Figure 2 (architecture, Methods): fig2_methods.pdf

The parts of the evaluation and what contains what: the data (full table, oxide table,
development and test splits), the six proposal methods with the information each takes
from the development split, the boundary that keeps the test split away from every method,
the runs, the shared filter and the evaluation.

Every number on the figure is read here from a result file:
  results/b0_summary.json        table and split sizes, held-out target-set sizes
  results/b2_arm_weights.csv     records behind the Frequency and Gap frequency weights,
                                 number of cations in the Random and Closed-shell pools
  results/b2_arm_c_parents.json  sampleable parents of ion substitution at threshold 1e-3
Fixed settings of the study (not results): 20,000 proposals per run,
5 runs, top-4 primary and top-3 sensitivity filter setting, substitution threshold 1e-3,
generation condition N(0.8, 0.30).

Run from the repository root:  python analysis/b7_figures/b7_fig2_methods.py
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys, json
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b7_figures")
import b7_common as F  # noqa: E402
import pandas as pd  # noqa: E402

R = _pl.Path(_CCID_ROOT) / "results"
s0 = json.load(open(R / "b0_summary.json"))
w = pd.read_csv(R / "b2_arm_weights.csv")
par = json.load(open(R / "b2_arm_c_parents.json"))


def n_records(arm):
    v = w[(w.arm == arm) & (w.K == 4) & (w.kind == "cation_weight")]["n_records"].iloc[0]
    return int(v)


def n_pool(arm):
    return int(((w.arm == arm) & (w.K == 4) & (w.kind == "cation_weight")).sum())


fmt = "{:,}".format
N_FULL = s0["T_full_records"]
N_FULL_F = s0["T_full_distinct_formulas"]
N_OX = s0["T_ox_formulas"]
N_TR, N_VA, N_TE = s0["T_ox_split"]["train"], s0["T_ox_split"]["val"], s0["T_ox_split"]["test"]
N_WG, N_LH = s0["test_wide_gap"], s0["test_low_hull"]
N_DEV = N_TR + N_VA
assert n_records("B") == N_DEV
N_GAPREC = n_records("Bgap")
N_A, N_R = n_pool("A"), n_pool("R")
N_PAR = par["thresholds"]["1e-3"]["n_sampleable_parents"]
print(dict(N_FULL=N_FULL, N_FULL_F=N_FULL_F, N_OX=N_OX, N_TR=N_TR, N_VA=N_VA, N_TE=N_TE,
           N_WG=N_WG, N_LH=N_LH, N_DEV=N_DEV, N_GAPREC=N_GAPREC, N_A=N_A, N_R=N_R, N_PAR=N_PAR))

H = 110.0
c = F.Canvas(H)
B = "bold"
AW = dict(width=1.6, head_w=3.6, head_l=2.2)

# ------------------------------------------------------------------ row 1: tables
y1, h1 = 1.0, 14.0
xFT, wFT = 2.0, 38.0
xOX, wOX = 60.0, 38.0
c.box(xFT, y1, wFT, h1, [("Full table, $T_\\mathrm{full}$", "normal", B),
                         f"{fmt(N_FULL)} records,", f"{fmt(N_FULL_F)} distinct formulas"],
      fc=F.LIGHT)
c.box(xOX, y1, wOX, h1, [("Oxide table, $T_\\mathrm{ox}$", "normal", B),
                         f"{fmt(N_OX)} formulas,", "one record per formula"], fc=F.LIGHT)
ya = y1 + 4.6
c.block_arrow(xFT + wFT + 0.8, ya, xOX - 0.8, ya, tag="full->ox", **AW)
c.lines((xFT + wFT + xOX) / 2, ya + 2.4, ["O the only", "anion"],
        container=(xFT + wFT, ya + 2.2, xOX - xFT - wFT, 2 * F.LINE_MM + 0.4))

# right channel: test split, evaluation at the bottom
xT, wT = 140.0, 28.0
yT, hT = 22.0, 20.0
xc = xT + wT / 2
c.box(xT, yT, wT, hT, [("Test split", "normal", B), f"{fmt(N_TE)} formulas;",
                       "targets: all test,", f"{N_WG} wide-gap,", f"{N_LH} low-hull"],
      fc=F.LIGHT)
c.elbow_arrow([(xOX + wOX + 0.8, ya), (xc, ya), (xc, yT - 0.6)], lw_pt=4.5, head_w=3.6,
              head_l=2.2, tag="ox->test")
c.lines((xOX + wOX + xc) / 2 - 2, ya + 2.4, ["test, 20%"],
        container=(xOX + wOX, ya + 2.2, xc - xOX - wOX - 3, F.LINE_MM + 0.4))
c.lines(xc, yT + hT + 0.8, [("held out from", "italic"), ("every method", "italic")],
        container=(xT - 2, yT + hT + 0.6, wT + 4, 2 * F.LINE_MM + 0.4))

# ------------------------------------------------------------------ frame: available to methods
xA, yA, wA = 1.0, 19.0, 134.0
yS = 35.5                       # top of the two method sub-frames
pad = 2.0
bh = 13.0                       # model-free boxes
hsh = 3 * F.LINE_MM + 1.6       # shared sampler box
hS = 6.0 + 2 * bh + pad + pad + hsh + pad
hA = yS + hS + 1.5 - yA
c.frame(xA, yA, wA, hA, "Available to the proposal methods", grey=False, title_ha="left")
xD, wD, yD, hD = 58.0, 58.0, yA + 2.0, 9.5
c.box(xD, yD, wD, hD, [("Development split", "normal", B),
                       f"{fmt(N_DEV)} formulas: train {fmt(N_TR)}, validation {N_VA}"],
      fc=F.LIGHT)
xo = xOX + wOX / 2
c.block_arrow(xo, y1 + h1 + 0.6, xo, yD - 0.6, tag="ox->dev", **AW)
c.lines(xo + 2.6, y1 + h1 + 0.6, ["train 70%, validation 10%"], ha="left",
        container=(xo + 1.6, y1 + h1 + 0.4, 50, F.LINE_MM + 0.4))

xMF, wMF = 3.0, 84.0
xLM = xMF + wMF + 2.0
wLM = xA + wA - 2.0 - xLM
c.frame(xMF, yS, wMF, hS, "Model-free methods")
c.frame(xLM, yS, wLM, hS, "Ion substitution and CVAE-ox")
c.block_arrow(xo, yD + hD + 0.6, xo, yS - 0.4, tag="dev->methods", **AW)

bw = (wMF - 3 * pad) / 2
by0 = yS + 6.0
mf = [
    [("Random", "normal", B), f"{N_A} whitelist cations, equal", "weights; uses no data"],
    [("Frequency", "normal", B), "weights: element frequency", f"in {fmt(N_DEV)} development records"],
    [("Gap frequency", "normal", B), f"weights: frequency in {N_GAPREC}",
     "development records, $u_g$ ≥ 0.5"],
    [("Closed-shell rule", "normal", B), f"{N_R} closed-shell cations, equal",
     "weights; fixed list, no data"],
]
for i, lines in enumerate(mf):
    r, k = divmod(i, 2)
    c.box(xMF + pad + k * (bw + pad), by0 + r * (bh + pad), bw, bh, lines)
ysh = by0 + 2 * (bh + pad)
c.box(xMF + pad, ysh, wMF - 2 * pad, hsh,
      ["each proposal: $n$ ≤ 4 distinct cations, flat Dirichlet fractions,",
       "oxygen fraction uniform on (0, 1); $n$ uniform on 1 to 4 for Random",
       "and Closed-shell rule, as in the weighting records otherwise"])

lw_ = wLM - 2 * pad
lh = (hS - 6.0 - 2 * pad) / 2
c.box(xLM + pad, by0, lw_, lh,
      [("Ion substitution", "normal", B), f"parents: {fmt(N_PAR)} development",
       "formulas; probabilities of", "Hautier et al. (pymatgen),",
       "joint probability ≥ 10$^{-3}$"])
c.box(xLM + pad, by0 + lh + pad, lw_, lh,
      [("CVAE-ox", "normal", B), "trained on the $T_\\mathrm{ox}$ train split,",
       "conditioned on $u_g$ only,", "checkpoint chosen on validation,",
       "requested $u_g$ ~ $N$(0.8, 0.30)"])

# ------------------------------------------------------------------ row 3: runs, filter, evaluation
yB = yA + hA
y3 = yB + 5.5
h3 = H - 0.8 - y3
xr0, rw, rg = 3.0, 10.4, 1.6
for i in range(5):
    c.box(xr0 + i * (rw + rg), y3 + 1.5, rw, h3 - 3.0, [f"run {i}"])
x_runs_end = xr0 + 5 * rw + 4 * rg
xa = 30.0
c.block_arrow(xa, yB + 0.4, xa, y3 - 0.4, tag="methods->runs", **AW)
c.lines(xa + 2.6, yB + 0.9, ["20,000 proposals per run, 5 runs per method"], ha="left",
        container=(xa + 1.6, yB + 0.7, 80, F.LINE_MM + 0.4))
xF_, wF_ = x_runs_end + 10.0, 50.0
c.box(xF_, y3, wF_, h3, [("Chemical filter", "normal", B), "identical code for every method,",
                         "top-4 primary, top-3 sensitivity"], fc=F.NAVY, color="white")
c.block_arrow(x_runs_end + 0.8, y3 + h3 / 2, xF_ - 0.8, y3 + h3 / 2, tag="runs->filter", **AW)
c.box(xT, y3, wT, h3, [("Evaluation", "normal", B), "novelty: full table,",
                       "targets: test split"])
c.block_arrow(xF_ + wF_ + 0.8, y3 + h3 / 2 + 1.2, xT - 0.8, y3 + h3 / 2 + 1.2,
              tag="filter->eval", **AW)
c.lines((xF_ + wF_ + xT) / 2, y3 + h3 / 2 - 1.4 - F.LINE_MM, ["valid formulas"],
        container=(xF_ + wF_, y3 + h3 / 2 - 1.6 - F.LINE_MM, xT - xF_ - wF_, F.LINE_MM + 0.4))
c.block_arrow(xc, yT + hT + 2 * F.LINE_MM + 1.6, xc, y3 - 0.6, tag="test->eval", **AW)

problems = c.check()
out = _pl.Path(F.FIG_DIR) / "fig2_methods.pdf"
c.save(str(out), png_dir=str(out.parent))
print("wrote", out)
sys.exit(1 if problems else 0)
