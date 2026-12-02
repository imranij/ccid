"""b8_si_filter.py -- facts about the chemical filter for the Supplementary section on the
filter, its reachable space and its sensitivity.

Recomputes, with analysis/b2_baselines/b2_filter.py:
  * the reachable integer cation-count vectors for 1-4 cations (max_count 4);
  * the size of the reachable output space at every setting of the sensitivity grid;
  * the number of development, test, wide-gap test and low-hull test formulas of T_ox that
    the filter can output at every setting (b2_filter.is_reachable);
  * reachability of named stoichiometries;
  * the agreement total of results/b2_filter_verification.csv;
  * order checks over results/b2_filter_sensitivity.csv (methods A, R, C, run 0).

Outputs
  results/b8_si_filter_facts.json
  <si-dir>/tab_si_reachable.tex
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
import b0_common as B  # noqa: E402
import b2_filter as F  # noqa: E402

import argparse  # noqa: E402
import json  # noqa: E402
import time  # noqa: E402

import pandas as pd  # noqa: E402

SETTINGS = [  # (label in table, factor, setting, params)
    ("Primary (four cations)", "reference", "reference", {}),
    ("Three cations", "top_cations", "3", dict(top_cations=3)),
    ("Two cations", "top_cations", "2", dict(top_cations=2)),
    ("Largest count 3", "max_count", "3", dict(max_count=3)),
    ("Largest count 6", "max_count", "6", dict(max_count=6)),
    ("Oxygen count 1--8", "oxygen_range", "1-8", dict(o_max=8)),
    ("Oxygen count 1--16", "oxygen_range", "1-16", dict(o_max=16)),
    ("Whitelist off", "whitelist", "off", dict(whitelist=False)),
    ("pymatgen oxidation states", "ox_table", "pymatgen", dict(ox_table="pymatgen")),
]

EXAMPLES = ["Al2O3", "La2O3", "Li2O", "Nb2O5", "Y2O3", "MgO", "ZrO2", "HfO2", "WO3",
            "MgAl2O4", "Sr2TiO4", "Ca2SiO4", "Y3Al5O12", "Bi4Ti3O12", "SrTiO3", "LiNbO3",
            "BaZrO3", "Ba2YNbO6", "LaAlO3", "BaTi4O9", "SrNb2O6"]


def self_decodes(key, **p):
    """True if the formula's own exact fraction vector passes the filter and decodes back to
    the same reduced formula (covers outputs reached only through exact rounding ties)."""
    c = B.parse_formula(key)
    vocab = sorted(c)
    tot = sum(c.values())
    vec = [c[e] / tot for e in vocab]
    r = F.decode_vector(vec, vocab, **{**F.DEFAULTS, **p})
    return bool(r.get("valid")) and B.formula_key(r["formula"]) == key


def fmt(n):
    return f"{int(n):,}".replace(",", "{,}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--si-dir", default=str(B.ROOT.parent / "rev3" / "si"))
    a = ap.parse_args()
    si = _pl.Path(a.si_dir)
    out = {}

    # count vectors
    cv = {}
    for n in (1, 2, 3, 4):
        vecs = F._reachable_count_vectors(n, 4)
        cv[n] = dict(n_ordered=len(vecs), multisets=sorted({tuple(sorted(v)) for v in vecs}))
    out["count_vectors_max4"] = {str(k): dict(n_ordered=v["n_ordered"],
                                             multisets=[list(m) for m in v["multisets"]])
                                 for k, v in cv.items()}

    # verification file
    ver = pd.read_csv(B.RESULTS / "b2_filter_verification.csv")
    out["verification"] = dict(n_vectors=int(ver["n_vectors"].sum()),
                               n_agree_all_fields=int(ver["n_agree_all_fields"].sum()),
                               n_mismatch=int(ver["n_mismatch"].sum()),
                               vector_sets=sorted(ver["vector_set"].unique().tolist()),
                               top_cations=sorted(ver["top_cations"].unique().tolist()))

    # T_ox target sets
    ox = B.load_T_ox()
    dev = ox[ox["split"].isin(["train", "val"])]
    test = ox[ox["split"] == "test"]
    sets = {"development": dev, "test": test, "test_wide_gap": test[test["wide_gap"]],
            "test_low_hull": test[test["low_hull"]]}
    out["set_sizes"] = {k: len(v) for k, v in sets.items()}

    rs_file = json.load(open(B.RESULTS / "b2_filter_reachable_space.json"))
    rows = []
    out["settings"] = {}
    for lab, fac, st, p in SETTINGS:
        t0 = time.time()
        rs = F.reachable_space(**p)
        d = dict(label=lab, factor=fac, setting=st, params=rs["params"], space_total=rs["total"],
                 space_by_n={k: v["n_formulas"] for k, v in rs["by_n"].items()},
                 n_allowed_cations=rs["n_allowed_cations"], seconds=round(time.time() - t0, 1))
        key = "reference=reference" if fac == "reference" else f"{fac}={st}"
        if key in rs_file:
            d["matches_b2_file"] = rs_file[key]["total"] == rs["total"]
        for sname, g in sets.items():
            rg = g["key"].map(lambda k: F.is_reachable(k, **p))
            sd = g["key"].map(lambda k: self_decodes(k, **p))
            r = rg | sd
            d[f"general_position_{sname}"] = int(rg.sum())
            d[f"self_decodes_{sname}"] = int(sd.sum())
            d[f"self_decodes_not_general_{sname}"] = int((sd & ~rg).sum())
            d[f"reachable_{sname}"] = int(r.sum())
            d[f"reachable_{sname}_by_ncat"] = {int(k): int(v) for k, v in
                                               g[r]["n_cations"].value_counts().sort_index().items()}
        out["settings"][f"{fac}={st}"] = d
        rows.append(d)
        print(lab, d["space_total"], [d[f"self_decodes_not_general_{x}"] for x in sets], d["reachable_development"], d["reachable_test"],
              d["reachable_test_wide_gap"], d["reachable_test_low_hull"], d.get("matches_b2_file"), flush=True)

    # examples
    out["examples"] = {e: dict(key=B.formula_key(e),
                               top4=F.is_reachable(B.formula_key(e)),
                               top3=F.is_reachable(B.formula_key(e), top_cations=3),
                               in_T_ox=B.formula_key(e) in set(ox["key"]))
                       for e in EXAMPLES}
    # one-cation reachable formulas at the primary setting
    from itertools import product as _p  # noqa
    from composition_cvae_common import COMMON_CERAMIC_ELEMENTS, HIGH_RISK_ELEMENTS
    one = []
    for e in sorted(COMMON_CERAMIC_ELEMENTS - {"O"} - HIGH_RISK_ELEMENTS):
        for o in range(1, 13):
            k = B.formula_key(f"{e}O{o}")
            if F.is_reachable(k):
                one.append(k)
    out["one_cation_reachable"] = one

    # T_ox one-cation formulas by stoichiometry
    oc = ox[ox["n_cations"] == 1]["key"].tolist()
    out["T_ox_one_cation_reachable_top4"] = sum(F.is_reachable(k) for k in oc)
    # two-cation T_ox formulas by cation-count ratio
    def ratio(k):
        c = {e: int(round(v)) for e, v in B.parse_formula(k).items() if e != "O"}
        return ":".join(str(x) for x in sorted(c.values()))
    tc = ox[ox["n_cations"] == 2].copy()
    tc["ratio"] = tc["key"].map(ratio)
    tc["reach"] = tc["key"].map(F.is_reachable)
    out["T_ox_two_cation_ratio_counts"] = tc["ratio"].value_counts().to_dict()
    out["T_ox_two_cation_reachable_by_ratio"] = tc.groupby("ratio")["reach"].sum().astype(int).to_dict()
    # why 1:1 formulas fail: whitelist or charge balance
    wl = COMMON_CERAMIC_ELEMENTS - HIGH_RISK_ELEMENTS
    tc["all_wl"] = tc["key"].map(lambda k: set(B.parse_formula(k)) <= wl)
    out["T_ox_two_cation_1to1_all_whitelist"] = int(((tc["ratio"] == "1:1") & tc["all_wl"]).sum())
    out["T_ox_two_cation_1to1_all_whitelist_reachable"] = int(((tc["ratio"] == "1:1") & tc["all_wl"] & tc["reach"]).sum())
    out["T_ox_two_cation_1to1"] = int((tc["ratio"] == "1:1").sum())
    out["T_ox_two_cation_1to1_reachable"] = int(((tc["ratio"] == "1:1") & tc["reach"]).sum())
    # whitelist membership of target sets
    for sname, g in sets.items():
        out[f"{sname}_all_whitelist"] = int(g["key"].map(lambda k: set(B.parse_formula(k)) <= wl).sum())
    fc = ox[ox["n_cations"] == 4]
    out["T_ox_four_cation_all_whitelist"] = int(fc["key"].map(lambda k: set(B.parse_formula(k)) <= wl).sum())
    out["T_ox_four_cation_reachable_top4"] = int(fc["key"].map(F.is_reachable).sum())
    out["T_ox_four_cation_count_multisets"] = fc["key"].map(
        lambda k: ":".join(str(x) for x in sorted(int(round(v)) for e, v in B.parse_formula(k).items() if e != "O"))
    ).value_counts().to_dict()
    # all-whitelist T_ox formulas that the primary filter cannot output, by cation count, and
    # whether the formula itself admits a charge-balanced assignment under the project table
    def own_balance(k):
        c = {e: int(round(v)) for e, v in B.parse_formula(k).items()}
        return F._balance(tuple(c.items()), "project")
    unr = {}
    for n in (1, 2, 3, 4):
        g = ox[ox["n_cations"] == n]
        aw = g["key"].map(lambda k: set(B.parse_formula(k)) <= wl)
        rr = g["key"].map(F.is_reachable)
        bad = g[aw & ~rr]
        unr[n] = dict(n=len(g), all_whitelist=int(aw.sum()), reachable=int(rr.sum()),
                      whitelist_unreachable=len(bad),
                      whitelist_unreachable_own_formula_balances=int(bad["key"].map(own_balance).sum()),
                      oxygen_counts=sorted({int(B.parse_formula(k)["O"]) for k in g["key"]}),
                      examples=bad["key"].head(5).tolist())
    out["T_ox_whitelist_unreachable_by_ncat"] = unr

    # sensitivity order checks (A, R, C; run 0)
    s = pd.read_csv(B.RESULTS / "b2_filter_sensitivity.csv")
    out["sensitivity_methods"] = sorted(s["arm"].unique().tolist())
    out["sensitivity_runs"] = sorted(s["run"].unique().tolist())
    chk = {}
    for (fac, st), g in s.groupby(["factor", "setting"], sort=False):
        g = g.set_index("arm")
        chk[f"{fac}={st}"] = dict(
            distinct_A_gt_R_gt_C=bool(g.at["A", "distinct_valid"] > g.at["R", "distinct_valid"] > g.at["C", "distinct_valid"]),
            novel_A_gt_R_gt_C=bool(g.at["A", "novel_count"] > g.at["R", "novel_count"] > g.at["C", "novel_count"]),
            novel_chem_pass_R_gt_A_gt_C=bool(g.at["R", "novel_chem_pass"] > g.at["A", "novel_chem_pass"] > g.at["C", "novel_chem_pass"]),
            chem_pass_share_R_gt_C_gt_A=bool(g.at["R", "chem_pass_share"] > g.at["C", "chem_pass_share"] > g.at["A", "chem_pass_share"]),
            validity={m: round(float(g.at[m, "validity"]), 3) for m in "ARC"},
            distinct_valid={m: int(g.at[m, "distinct_valid"]) for m in "ARC"})
    out["sensitivity_checks"] = chk
    ref = s[s["is_reference"]].set_index("arm")
    rng = {}
    for m in "ARC":
        g = s[s["arm"] == m]
        rng[m] = dict(validity_min=float(g["validity"].min()), validity_max=float(g["validity"].max()),
                      distinct_min=int(g["distinct_valid"].min()), distinct_max=int(g["distinct_valid"].max()),
                      distinct_ref=int(ref.at[m, "distinct_valid"]),
                      setting_min_distinct=g.loc[g["distinct_valid"].idxmin(), ["factor", "setting"]].tolist(),
                      setting_max_distinct=g.loc[g["distinct_valid"].idxmax(), ["factor", "setting"]].tolist())
    out["sensitivity_ranges"] = rng

    # descriptives: binaries and one/two-cation coverage
    rc = json.load(open(B.RESULTS / "b2_reachable_check.json"))
    out["reachable_check_outside_total"] = int(sum(v["n_outside_space"] for k, v in rc.items()
                                                   if isinstance(v, dict) and "n_outside_space" in v))
    out["space_1_2_cations_primary"] = rc["space_1_2_cations_primary"]
    ds = pd.read_csv(B.RESULTS / "b2_arm_descriptives.csv")
    out["runs_with_all_22_binaries"] = {f"{m}_top{k}": int(((ds["arm"] == m) & (ds["top_cations"] == k) & (ds["n_cat1"] == 22)).sum())
                                        for m in ("A", "B", "Bgap", "R") for k in (4, 3)}

    json.dump(out, open(B.RESULTS / "b8_si_filter_facts.json", "w"), indent=1, default=str)

    # table body
    L = ["\\begin{tabular}{lrrrrr}", "\\toprule",
         "Filter setting & Reachable & Development & Test & Wide-gap & Low-hull \\\\",
         " & formulas & (" + fmt(len(dev)) + ") & (" + fmt(len(test)) + ") & test (" +
         fmt(len(sets['test_wide_gap'])) + ") & test (" + fmt(len(sets['test_low_hull'])) + ") \\\\",
         "\\midrule"]
    for i, d in enumerate(rows):
        tie = any(d[f"self_decodes_not_general_{x}"] > 0 for x in sets)
        lab = d["label"] + ("$^{\\ast}$" if tie else "")
        L.append(f"{lab} & {fmt(d['space_total'])} & {fmt(d['reachable_development'])} & "
                 f"{fmt(d['reachable_test'])} & {fmt(d['reachable_test_wide_gap'])} & "
                 f"{fmt(d['reachable_test_low_hull'])} \\\\")
        if i == 1:
            L.append("\\midrule")
    L += ["\\bottomrule", "\\end{tabular}"]
    (si / "tab_si_reachable.tex").write_text("\n".join(L) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "settings"}, indent=1, default=str))


if __name__ == "__main__":
    main()
