"""b7_fig3_filter.py -- Figure 3 (procedure, Methods): fig3_filter.pdf

The chemical filter step by step, with one real proposal carried through every step and
through the evaluation chain, plus one real rejected proposal.

Worked example (valid): row 32 of results/b1_decoded_D_run0.npy, vocabulary
results/b1_vocab_D.json (73 elements). That is proposal 32 of run 0 of CVAE-ox (arm D,
training seed 0, generation seed 0); its filter result is row run == 0, index 32 of
results/b1_draws_D_top4.csv. It is the first valid proposal of that run whose output is a
known, chemically acceptable, wide-gap test formula. No valid output of run 0 is a
low-hull test formula, so the figure does not claim one.
Rejected example: row 10 of the same array and draws file (status "risk elements present").

Every value drawn on the figure is computed here by re-running the filter steps of
composition_cvae_common.decode_composition_vector (top_cations = 4) and is asserted to
agree with that function and with the stored draws file. The evaluation values use
b0_common (formula_key, known_keys, T_ox split and target flags) and the chem-pass rule
of b1_common.chem_pass (a7_chem_sanity.annotate).

Run from the repository root:  python analysis/b7_figures/b7_fig3_filter.py
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys, json, math
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
sys.path.insert(0, _CCID_ROOT + "/analysis/b1_models")
sys.path.insert(0, _CCID_ROOT + "/analysis/b7_figures")
_os.environ.setdefault("OMP_NUM_THREADS", "1")
import b0_common as B0  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import composition_cvae_common as CC  # noqa: E402
import b7_common as F  # noqa: E402

R = _pl.Path(_CCID_ROOT) / "results"
ARRAY = R / "b1_decoded_D_run0.npy"
VOCAB = R / "b1_vocab_D.json"
DRAWS = R / "b1_draws_D_top4.csv"
ROW_VALID, ROW_REJECT, RUN = 32, 10, 0
TOP = 4


def trace(vec, vocab, top=TOP, max_count=4, o_max=12):
    """The steps of decode_composition_vector, keeping every intermediate value."""
    t = {}
    arr = np.clip(np.asarray(vec, dtype=np.float64), 0.0, None)
    arr = arr / arr.sum()
    t["n_entries"] = len(vocab)
    t["o_frac"] = float(arr[vocab.index("O")])
    cand = sorted([(e, arr[i]) for i, e in enumerate(vocab)
                   if e != "O" and e not in CC.NOBLE_GASES], key=lambda x: x[1], reverse=True)
    t["ranked"] = cand[:6]
    t["n_above"] = sum(1 for _, f in cand if f > 0.01)
    kept = [e for e, f in cand[:top] if f > 0.01]
    t["kept"] = kept
    fr = np.array([arr[vocab.index(e)] for e in kept])
    fr = fr / fr.sum()
    t["renorm"] = list(zip(kept, fr))
    raw = np.maximum(1, np.rint(fr * max_count).astype(int))
    t["raw"] = [int(v) for v in raw]
    g = int(raw[0])
    for v in raw[1:]:
        g = math.gcd(g, int(v))
    t["gcd"] = g
    red = [int(v) // g for v in raw]
    t["reduced"] = red
    counts = dict(zip(kept, red))
    balanced = [n for n in range(1, o_max + 1) if CC.charge_balance_possible({**counts, "O": n})]
    t["balanced_o"] = balanced
    t["cation_charge_options"] = {e: CC.OXIDATION_STATES.get(e) for e in kept}
    if balanced:
        tot = sum(red)
        best = min(balanced, key=lambda n: abs(n / (tot + n) - t["o_frac"]))
        t["o_count"] = best
        t["o_out_frac"] = best / (tot + best)
    return t


vocab = json.load(open(VOCAB))
X = np.load(ARRAY)
draws = pd.read_csv(DRAWS, keep_default_na=False)
d0 = draws[draws.run == RUN].reset_index(drop=True)
assert len(d0) == 20000 and len(X) == 20000

# ---------------------------------------------------------------- valid example
tv = trace(X[ROW_VALID], vocab)
rv = CC.decode_composition_vector(X[ROW_VALID], vocab, top_cations=TOP)
assert rv["valid"] and rv["reason"] == "charge-balanced oxide candidate"
assert rv["formula"] == CC.formula_from_counts({**dict(zip(tv["kept"], tv["reduced"])),
                                                 "O": tv["o_count"]})
key = B0.formula_key(rv["formula"])
assert d0.loc[ROW_VALID, "key"] == key and bool(d0.loc[ROW_VALID, "valid"])
assert d0.loc[ROW_VALID, "status"] == rv["reason"]
n_same = int(((d0.key == key) & d0.valid.astype(bool)).sum())
first = int(d0.index[(d0.key == key) & d0.valid.astype(bool)][0])
known = key in B0.known_keys()
dev = key in B0.split_keys("development")
tox = B0.load_T_ox().set_index("key")
in_test = key in tox.index and tox.loc[key, "split"] == "test"
wide = bool(tox.loc[key, "wide_gap"]) if in_test else False
lowh = bool(tox.loc[key, "low_hull"]) if in_test else False
import b1_common as B1  # noqa: E402
cp = B1.chem_pass([key])[key]
import a7_chem_sanity as CS  # noqa: E402
ann = CS.annotate(pd.DataFrame({"canonical_formula": [key]})).iloc[0]

# ---------------------------------------------------------------- rejected example
tr = trace(X[ROW_REJECT], vocab)
rr = CC.decode_composition_vector(X[ROW_REJECT], vocab, top_cations=TOP)
assert not rr["valid"] and d0.loc[ROW_REJECT, "status"] == rr["reason"]
assert rr["reason"] == "risk elements present" and tr["balanced_o"]
assert rr["formula"] == CC.formula_from_counts({**dict(zip(tr["kept"], tr["reduced"])),
                                                 "O": tr["o_count"]})
unusual = rr["unusual_elements"].split()
assert len(unusual) == 1 and unusual[0] not in CC.COMMON_CERAMIC_ELEMENTS
# low-hull among valid test outputs of the run (reported, not drawn)
_vk = set(d0.key[d0.valid.astype(bool)])
n_lowhull_run = int(sum(1 for k in _vk if k in tox.index and tox.loc[k, "split"] == "test"
                        and bool(tox.loc[k, "low_hull"])))

report = dict(
    valid_example=dict(file=str(ARRAY.relative_to(_CCID_ROOT)), row=ROW_VALID, run=RUN,
                       vocab=str(VOCAB.relative_to(_CCID_ROOT)),
                       o_frac=tv["o_frac"], ranked=[(e, float(f)) for e, f in tv["ranked"]],
                       n_cation_entries_above_0p01=tv["n_above"], kept=tv["kept"],
                       renorm=[(e, float(f)) for e, f in tv["renorm"]], raw=tv["raw"],
                       gcd=tv["gcd"], reduced=tv["reduced"], balanced_o=tv["balanced_o"],
                       o_count=tv["o_count"], o_out_frac=tv["o_out_frac"],
                       filter_formula=rv["formula"], key=key, status=rv["reason"],
                       valid_proposals_same_key_run0=n_same, first_index=first,
                       known=known, in_development=dev, in_test=bool(in_test),
                       wide_gap=wide, low_hull=lowh, chem_pass=cp,
                       assignment_note=ann["balance_note"],
                       open_shell=ann["open_shell_cations"]),
    rejected_example=dict(row=ROW_REJECT, o_frac=tr["o_frac"],
                          ranked=[(e, float(f)) for e, f in tr["ranked"]],
                          kept=tr["kept"], raw=tr["raw"], gcd=tr["gcd"],
                          reduced=tr["reduced"], charge_options=tr["cation_charge_options"],
                          balanced_o=tr["balanced_o"], o_count=tr.get("o_count"),
                          o_out_frac=tr.get("o_out_frac"), status=rr["reason"],
                          returned_formula=rr.get("formula"),
                          unusual_elements=rr["unusual_elements"]),
    low_hull_test_formulas_among_valid_outputs_run0=n_lowhull_run,
)
print(json.dumps(report, indent=1, default=str))
(_pl.Path(_CCID_ROOT) / "results" / "b7_fig3_worked_example.json").write_text(
    json.dumps(report, indent=1, default=str))

# ---------------------------------------------------------------- strings for the figure
import re  # noqa: E402
f3 = "{:.3f}".format
rk = dict(tv["ranked"])
kept = tv["kept"]
assert len(kept) == TOP and tv["reduced"] == [1] * TOP and tv["gcd"] == 1
dropped = [(e, f) for e, f in tv["ranked"] if e not in kept][0]     # largest cation dropped
assert dropped[1] > 0.01                                             # dropped by the limit of 4
ox = {e: CC.OXIDATION_STATES[e][0] for e in kept}
assert all(len(CC.OXIDATION_STATES[e]) == 1 for e in kept)
charge = sum(ox[e] * n for e, n in zip(kept, tv["reduced"]))
assert tv["balanced_o"] == [charge // 2] and tv["o_count"] == charge // 2


def tex_formula(s):
    return re.sub(r"(\d+)", lambda m: "$_{" + m.group(1) + "}$", s)


def conventional(k):
    """Reduced key as a conventional formula: cations alphabetically, O last."""
    from composition_cvae_common import parse_formula
    cnt = parse_formula(k)
    parts = [e + (str(int(cnt[e])) if cnt[e] != 1 else "") for e in sorted(cnt) if e != "O"]
    return tex_formula("".join(parts) + "O" + (str(int(cnt["O"])) if cnt["O"] != 1 else ""))


out_formula = tex_formula(rv["formula"])               # as returned by the filter
conv = conventional(key)
assert key == "LaLiO6ScTa" and wide and in_test and known and cp and not dev
assert not lowh
rej_formula = tex_formula(rr["formula"])
rej_bad = unusual[0]

H = 110.0
c = F.Canvas(H)
AW = dict(width=1.8, head_w=4.0, head_l=2.4)
IT = "italic"
LQ, RQ = "“", "”"
ARR, TIMES = "→", "×"

# ------------------------------------------------------------------ band 1: filter steps
yF = 0.4
cw, gx = 49.0, 9.0
xs = [2.5, 2.5 + cw + gx, 2.5 + 2 * (cw + gx)]
ch = 5.2 + 5 * F.LINE_MM + 1.4
ys = [yF + 6.2, yF + 6.2 + ch + 6.0]
FH = ys[1] + ch + 1.6 - yF
c.frame(0.4, yF, 169.2, FH, f"Chemical filter, applied to each proposal (top-{TOP} setting)",
        grey=True)
sgn = lambda q: f"+{q}"  # noqa: E731
steps = [
    ("1. Fraction vector", ["negative entries set to 0, divided by sum",
                            (f"O {tv['o_frac']:.3f}, " + ", ".join(f"{e} {rk[e]:.3f}" for e in kept[:3])
                             + ", \u2026", IT),
                            (f"({tv['n_entries']} entries)", IT),
                            f"rejects: {LQ}zero composition vector{RQ}"]),
    ("2. Cation selection", [f"the {TOP} largest cation fractions,", "each kept if above 0.01",
                             (", ".join(kept) + " kept,", IT),
                             (f"{dropped[0]} ({dropped[1]:.3f}) dropped by the limit of 4", IT),
                             f"rejects: {LQ}no cation selected{RQ}"]),
    ("3. Integer counts", ["kept fractions renormalised,", "times 4, rounded, at least 1",
                           (", ".join(f"{e} {f3(f)}" for e, f in tv["renorm"][:2]) + ",", IT),
                           (", ".join(f"{e} {f3(f)}" for e, f in tv["renorm"][2:])
                            + f" {ARR} 1 each", IT)]),
    ("4. GCD reduction", ["counts divided by their", "greatest common divisor",
                          (f"GCD of ({', '.join(str(v) for v in tv['raw'])}) is {tv['gcd']},",
                           IT), ("counts unchanged", IT)]),
    ("5. Oxygen count", ["count 1 to 12 that allows charge balance,",
                         "nearest to the oxygen fraction of step 1",
                         (" ".join(sgn(ox[e]) for e in kept) + f" = +{charge}, only "
                          f"O$_{tv['o_count']}$ balances", IT),
                         f"rejects: {LQ}no charge-balanced oxygen", f"count found{RQ}"]),
    ("6. Element check", ["all elements among the 40 whitelist", "cations and O",
                          (f"output {out_formula}, valid", IT),
                          f"rejects: {LQ}risk elements present{RQ}"]),
]
for i, (title, body) in enumerate(steps):
    r, k = divmod(i, 3)
    c.card(xs[k], ys[r], cw, ch, title, body, "navy")
for r in range(2):                                   # Z order: left to right in each row
    for k in range(2):
        yy = ys[r] + 5.2 + (ch - 5.2) / 2
        c.block_arrow(xs[k] + cw + 0.8, yy, xs[k + 1] - 0.8, yy, tag=f"z{r}{k}", **AW)
x3 = xs[2] + cw / 2
x4 = xs[0] + cw / 2
ymid_gap = ys[0] + ch + 3.0
c.elbow_arrow([(x3, ys[0] + ch + 0.3), (x3, ymid_gap), (x4, ymid_gap), (x4, ys[1] - 0.5)],
              lw_pt=4.3, head_w=4.0, head_l=2.0, tag="z-turn")
yFb = yF + FH

# ------------------------------------------------------------------ band 2: outputs
yO = yFb + 5.0
hO = 5.2 + 2 * F.LINE_MM + 1.4
xRj, wRj = 2.5, 110.0
xV, wV = xs[2], cw
c.card(xRj, yO, wRj, hO, "Rejected proposal",
       [(f"proposal {ROW_REJECT}: {', '.join(tr['kept'])} kept, counts "
         f"({', '.join(str(v) for v in tr['reduced'])}), O$_{tr['balanced_o'][0]}$ and "
         f"O$_{tr['balanced_o'][1]}$ balance, O$_{tr['o_count']}$ is nearest,", IT),
        (f"but {rej_bad} is not a whitelist cation, so {rej_formula} is rejected with status "
         f"{LQ}{rr['reason']}{RQ}", IT)],
       "light")
c.card(xV, yO, wV, hO, "Valid formula",
       [f"{out_formula} (reduced {conv}),",
        f"status {LQ}charge-balanced oxide candidate{RQ}"], "light")
c.block_arrow(x3, ys[1] + ch + 0.6, x3, yO - 0.6, tag="to-valid", **AW)
xrj_a = 30.0
c.block_arrow(xrj_a, yFb + 0.3, xrj_a, yO - 0.6, tag="to-reject", **AW)
c.lines(xrj_a + 3.0, yFb + 0.6, ["any failing step"], ha="left",
        container=(xrj_a + 2.4, yFb + 0.4, 40, F.LINE_MM + 0.4))

# ------------------------------------------------------------------ band 3: evaluation chain
yE = yO + hO + 5.0
hE = H - 0.5 - yE
c.frame(0.4, yE, 169.2, hE, "Evaluation of the valid formulas of each run", grey=True)
c.block_arrow(x3, yO + hO + 0.6, x3, yE - 0.3, tag="to-eval", **AW)
c.lines(x3 + 3.0, yO + hO + 0.6, ["valid formulas"], ha="left",
        container=(x3 + 2.4, yO + hO + 0.4, 30, F.LINE_MM + 0.4))
ew = 38.0
eg = (167.6 - 1.8 - 4 * ew) / 3
exs = [1.8 + i * (ew + eg) for i in range(4)]
eys = yE + 5.9
eh = yE + hE - 1.2 - eys
chain = [
    ("7. Distinct", ["one count per reduced formula",
                     (f"{n_same} proposals of run {RUN} give", IT),
                     (f"{conv}, counted once", IT)]),
    ("8. Known or novel", ["matched to the full table",
                           (f"{conv} is in the full table,", IT),
                           ("so it is known, not novel", IT)]),
    ("9. Chemically acceptable", ["balanced, no open-shell d/f,",
                                  "no forced Ti$^{3+}$ or Sn$^{2+}$",
                                  ("four closed-shell cations: passes", IT)]),
    ("10. Held-out target", ["unseen formula of the test split",
                             ("wide-gap test formula,", IT),
                             ("so it is rediscovered", IT)]),
]
for i, (t, b) in enumerate(chain):
    c.card(exs[i], eys, ew, eh, t, b, "navy")
for i in range(3):
    yy = eys + 5.2 + (eh - 5.2) / 2
    c.block_arrow(exs[i] + ew + 0.6, yy, exs[i + 1] - 0.6, yy, width=1.4, head_w=3.2, head_l=1.8,
                  tag=f"e{i}")

# sanity of the evaluation statements drawn above
assert known and not dev and in_test and wide and not lowh and cp
_req, _assign, _note = CS.reduction_requirement(key)
assert ann["open_shell_cations"] == "" and _req is False and _assign == {"La": 3, "Li": 1, "Sc": 3, "Ta": 5}

problems = c.check()
out = _pl.Path(F.FIG_DIR) / "fig3_filter.pdf"
c.save(str(out), png_dir=str(out.parent))
print("wrote", out)
sys.exit(1 if problems else 0)
