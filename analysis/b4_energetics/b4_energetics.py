"""b4_energetics.py -- re-analysis of the existing exploratory uMLIP energetic screen.

No structure is relaxed here. The script reads the relaxation tables written by the a4, a7
and a9 analyses and the per-candidate table results/a9_energetics_all.csv (spinel-builder
corrected version), and writes:

  results/b4_protocol_counts.csv      relaxation counts, convergence and hypothesis families
  results/b4_stratified.csv / .tex    decomposition energy by arm, potential and stratum
  results/b4_search_uncertainty.csv   spread between structure hypotheses per arm
  results/b4_search_per_candidate.csv per-candidate search statistics (CHGNet)
  results/b4_sample_composition.csv   element, family, cation-count and known shares
  results/b4_cross_potential.csv      CHGNet against MACE-MP-0 per arm
  results/b4_power.csv                minimum detectable difference in the <= 0 share
  results/b4_figure_data.csv          per-candidate data for one Supplementary figure
  results/b4_consistency_checks.csv   recomputed values against the a9 files
  results/b4_repeat_formulas.csv      formulas relaxed independently in more than one arm, with the spread
                                      of their decomposition energies

Arm labels are those of the files: A, B, C, D and CVAE_dep (see the b4 report for the
exact definition of each sample).
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import os
import sys

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
import b0_common as B0  # noqa: E402  (puts the other code folders on sys.path)

import json  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy import stats  # noqa: E402
from pymatgen.core import Composition  # noqa: E402

RES = _pl.Path(_CCID_ROOT) / "results"
ARMS = ["A", "B", "C", "D", "CVAE_dep"]
Y = "decomposition_energy_eV_per_atom"
REF14 = ["Al", "Ga", "Sc", "Y", "La", "Zr", "Hf", "Ti", "Sn", "Si", "Ba", "Sr", "Ca", "Mg"]

# raw CHGNet / MACE hypothesis tables, as the a9 analysis reads them
RAW = {
    "A": ("a7_hypothesis_relaxations_chgnet.csv", "a7_hypothesis_relaxations_mace.csv",
          "a7_energetics_random_sample.csv"),
    "B": ("a9_hypothesis_relaxations_B_chgnet.csv", "a9_hypothesis_relaxations_B_mace.csv",
          "a9_energetics_sample_B.csv"),
    "C": ("a9_hypothesis_relaxations_C_chgnet.csv", "a9_hypothesis_relaxations_C_mace.csv",
          "a9_energetics_sample_C.csv"),
    "D": ("a9_hypothesis_relaxations_D_chgnet.csv", "a9_hypothesis_relaxations_D_mace.csv",
          "a9_energetics_sample_D.csv"),
    "CVAE_dep": ("a4_hypothesis_relaxations_chgnet.csv", "a4_hypothesis_relaxations_mace.csv",
                 None),
}


def wilson(k: int, n: int, z: float = 1.959963984540054):
    if n == 0:
        return np.nan, np.nan
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, c - h), min(1.0, c + h)


def family_of_tag(tag: str) -> str:
    t = str(tag)
    for fam in ("pyxtal", "pyrochlore", "defect_fluorite", "dperovskite", "spinel", "k2nif4",
                "perovskite"):
        if t.startswith(fam):
            return fam
    return "other"


def source_of_tag(tag: str) -> str:
    return "random" if str(tag).startswith("pyxtal") else "prototype"


def load_corrected_chgnet(arm: str) -> pd.DataFrame:
    """CHGNet hypotheses of one arm with the eight mis-built spinel hypotheses replaced by
    their rebuilt versions (same rule as a9_energetics_analyze.load_arm)."""
    ch = pd.read_csv(RES / RAW[arm][0])
    ch["energy_per_atom"] = pd.to_numeric(ch["energy_per_atom"], errors="coerce")
    aud = pd.read_csv(RES / "a9_energetics_hypothesis_audit.csv")
    bad = aud[(aud["arm"] == arm) & (aud["valid"] == False)]  # noqa: E712
    if len(bad):
        badset = set(zip(bad["formula"], bad["tag"]))
        ch = ch[[(f, t) not in badset for f, t in zip(ch["formula"], ch["tag"])]]
        fx = pd.read_csv(RES / "a9_hypothesis_relaxations_fix_chgnet.csv")
        ch = pd.concat([ch, fx[fx["arm"] == arm].drop(columns="arm")], ignore_index=True)
    if RAW[arm][2]:
        samp = set(pd.read_csv(RES / RAW[arm][2])["canonical_formula"])
        ch = ch[ch["formula"].isin(samp)]
    return ch.reset_index(drop=True)


def main():
    allf = pd.read_csv(RES / "a9_energetics_all.csv")
    full = allf[allf["mode"] == "full"].copy()
    known = B0.known_keys()
    full["key"] = full["canonical_formula"].map(B0.formula_key)
    full["known_b0"] = full["key"].isin(known)
    full["source"] = full["best_prototype"].map(source_of_tag)
    # candidates entering the energetic statistics: those with a decomposition energy
    full = full[full[Y].notna()].copy()
    ch_full = full[full["pot"] == "chgnet"].set_index(["arm", "canonical_formula"])
    checks = []

    # ------------------------------------------------------------------ protocol counts
    prot = []
    audit = pd.read_csv(RES / "a9_energetics_hypothesis_audit.csv")
    fixc = pd.read_csv(RES / "a9_hypothesis_relaxations_fix_chgnet.csv")
    fixm = pd.read_csv(RES / "a9_hypothesis_relaxations_fix_mace.csv")
    tot_chg = tot_mace = 0
    for arm in ARMS:
        rc = pd.read_csv(RES / RAW[arm][0])
        rm = pd.read_csv(RES / RAW[arm][1])
        tot_chg += len(rc); tot_mace += len(rm)
        cc = load_corrected_chgnet(arm)
        if arm == "CVAE_dep":
            with_ref = set(ch_full.loc["CVAE_dep"].index)
            cc_ref = cc[cc["formula"].isin(with_ref)]
        else:
            cc_ref = cc
        fam = cc_ref["tag"].map(family_of_tag).value_counts()
        nproto = cc_ref.assign(p=cc_ref["tag"].map(source_of_tag) == "prototype") \
            .groupby("formula")["p"].sum()
        row = dict(arm=arm,
                   chgnet_file=RAW[arm][0], mace_file=RAW[arm][1],
                   n_candidates_relaxed=int(rc["formula"].nunique()),
                   n_candidates_with_dE=int((full["arm"] == arm).sum() // 2),
                   chgnet_relaxations_as_run=len(rc),
                   chgnet_relaxations_rebuilt_spinel=int((fixc["arm"] == arm).sum()),
                   mace_relaxations_as_run=len(rm),
                   mace_relaxations_rebuilt_spinel=int((fixm["arm"] == arm).sum()),
                   n_misbuilt_hypotheses=int(((audit["arm"] == arm) & (audit["valid"] == False)).sum()),  # noqa: E712
                   chgnet_hyp_converged_share_all=float(cc_ref["converged"].astype(bool).mean()),
                   chgnet_hyp_at_step_cap_share=float((cc_ref["nsteps"] >= 150).mean()),
                   n_chgnet_hyp_in_dE_set=len(cc_ref),
                   share_candidates_with_any_prototype=float((nproto > 0).mean()),
                   )
        for f_, n_ in fam.items():
            row[f"n_hyp_{f_}"] = int(n_)
        # pyxtal space groups and formula units actually produced
        px = cc_ref[cc_ref["tag"].str.startswith("pyxtal")]["tag"].value_counts()
        row["pyxtal_tags"] = "; ".join(f"{t}:{n}" for t, n in px.items())
        for pot in ("chgnet", "mace"):
            g = full[(full["arm"] == arm) & (full["pot"] == pot)]
            row[f"best_converged_share_{pot}"] = float(g["converged"].astype(bool).mean())
            row[f"best_converged_k_{pot}"] = int(g["converged"].astype(bool).sum())
            row[f"n_{pot}"] = len(g)
        prot.append(row)
    prot = pd.DataFrame(prot)
    tot = dict(arm="TOTAL", chgnet_relaxations_as_run=tot_chg,
               chgnet_relaxations_rebuilt_spinel=len(fixc), mace_relaxations_as_run=tot_mace,
               mace_relaxations_rebuilt_spinel=len(fixm),
               n_misbuilt_hypotheses=int((audit["valid"] == False).sum()))  # noqa: E712
    for calc in ("chgnet", "mace"):
        r = pd.read_csv(RES / f"a4_reference_oxides_{calc}.csv")
        tot[f"reference_relaxations_{calc}"] = len(r)
    tot["mace_seedstart_discarded"] = len(pd.read_csv(
        RES / "a7_hypothesis_relaxations_mace_SEEDSTART_discarded.csv"))
    prot = pd.concat([prot, pd.DataFrame([tot])], ignore_index=True)
    prot.to_csv(RES / "b4_protocol_counts.csv", index=False)

    # ------------------------------------------------------------------ stratified
    srows = []
    full["n_cat_label"] = full["n_cations"].astype(int).astype(str)
    for arm in ARMS:
        for pot in ("chgnet", "mace"):
            g = full[(full["arm"] == arm) & (full["pot"] == pot)]
            strata = [("all", "all", g)]
            for s in ("prototype", "random"):
                strata.append(("best_structure_source", s, g[g["source"] == s]))
            for nc in sorted(g["n_cations"].unique()):
                strata.append(("n_cations", str(int(nc)), g[g["n_cations"] == nc]))
            for s in ("known", "novel"):
                strata.append(("known_in_T_full", s, g[g["known_b0"] == (s == "known")]))
            for st, lev, h in strata:
                x = h[Y].astype(float)
                k = int((x <= 0).sum()); n = len(x)
                lo, hi = wilson(k, n)
                srows.append(dict(arm=arm, potential=pot, stratum=st, level=lev, n=n,
                                  median=float(x.median()) if n else np.nan,
                                  q25=float(x.quantile(.25)) if n else np.nan,
                                  q75=float(x.quantile(.75)) if n else np.nan,
                                  k_le0=k, share_le0=k / n if n else np.nan,
                                  wilson_lo=lo, wilson_hi=hi))
    strat = pd.DataFrame(srows)
    strat.to_csv(RES / "b4_stratified.csv", index=False)
    write_tex(strat)

    # ------------------------------------------------------------------ search uncertainty
    per = []
    for arm in ARMS:
        cc = load_corrected_chgnet(arm)
        cc = cc[np.isfinite(cc["energy_per_atom"])]
        if arm == "CVAE_dep":
            cc = cc[cc["formula"].isin(set(ch_full.loc["CVAE_dep"].index))]
        for f, g in cc.groupby("formula"):
            e = np.sort(g["energy_per_atom"].values)
            b = g.loc[g["energy_per_atom"].idxmin()]
            e_distinct = e[e > e[0] + 1e-3]
            gap2 = e[1] - e[0] if len(e) > 1 else np.nan
            gap2d = e_distinct[0] - e[0] if len(e_distinct) else np.nan
            proto = g[g["tag"].map(source_of_tag) == "prototype"]["energy_per_atom"]
            rand = g[g["tag"].map(source_of_tag) == "random"]["energy_per_atom"]
            per.append(dict(arm=arm, canonical_formula=f, n_hyp=len(g),
                            n_proto=len(proto), n_random=len(rand),
                            spread=float(e[-1] - e[0]), gap_second=gap2,
                            gap_second_distinct=gap2d,
                            best_tag=b["tag"], best_source=source_of_tag(b["tag"]),
                            best_converged=bool(b["converged"]),
                            best_nsteps=int(b["nsteps"]),
                            best_proto_minus_best_random=(float(proto.min() - rand.min())
                                                          if len(proto) and len(rand) else np.nan)))
    per = pd.DataFrame(per)
    per.to_csv(RES / "b4_search_per_candidate.csv", index=False)
    # check: spread equals a9's spread column
    m = per.merge(ch_full.reset_index()[["arm", "canonical_formula", "spread_eV_per_atom",
                                         "best_prototype"]],
                  on=["arm", "canonical_formula"])
    checks.append(dict(check="spread recomputed vs a9_energetics_all spread_eV_per_atom (CHGNet, full)",
                       n=len(m), max_abs_diff=float((m["spread"] - m["spread_eV_per_atom"]).abs().max()),
                       n_mismatch=int((m["best_tag"] != m["best_prototype"]).sum())))
    urows = []
    for arm in ARMS:
        g = per[per["arm"] == arm]
        n = len(g)
        r = dict(arm=arm, n=n,
                 n_hyp_min=int(g["n_hyp"].min()), n_hyp_median=float(g["n_hyp"].median()),
                 n_hyp_max=int(g["n_hyp"].max()),
                 share_with_prototype=float((g["n_proto"] > 0).mean()),
                 spread_min=float(g["spread"].min()), spread_median=float(g["spread"].median()),
                 spread_max=float(g["spread"].max()))
        for col, lab in (("gap_second", "raw"), ("gap_second_distinct", "distinct")):
            k = int((g[col] < 0.02).sum())
            r[f"k_gap_lt_0p02_{lab}"] = k
            r[f"share_gap_lt_0p02_{lab}"] = k / n
            r[f"median_gap_{lab}"] = float(g[col].median())
        k = int((~g["best_converged"]).sum())
        lo, hi = wilson(k, n)
        r.update(k_best_not_converged=k, share_best_not_converged=k / n,
                 share_best_not_converged_lo=lo, share_best_not_converged_hi=hi,
                 k_best_is_prototype=int((g["best_source"] == "prototype").sum()),
                 share_best_is_prototype=float((g["best_source"] == "prototype").mean()))
        both = g["best_proto_minus_best_random"].dropna()
        r["n_with_both_sources"] = len(both)
        r["median_best_proto_minus_best_random"] = float(both.median()) if len(both) else np.nan
        urows.append(r)
    pd.DataFrame(urows).to_csv(RES / "b4_search_uncertainty.csv", index=False)

    # ------------------------------------------------------------------ sample composition
    import a9_common as K  # noqa: E402
    crows = []
    cov = {
        "A": dict(n_pool=json.load(open(RES / "a7_population_summary.json"))["n_random_uniform41"],
                  n_eligible=len(pd.read_csv(RES / "a7_energetics_random_eligible.csv")),
                  pool_file="a7_population_summary.json (n_random_uniform41)",
                  eligible_file="a7_energetics_random_eligible.csv (rows)"),
        "B": dict(n_pool=json.load(open(RES / "a7_population_summary.json"))["n_random_freq41"],
                  n_eligible=len(pd.read_csv(RES / "a9_energetics_eligible_B.csv")),
                  pool_file="a7_population_summary.json (n_random_freq41)",
                  eligible_file="a9_energetics_eligible_B.csv (rows)"),
    }
    sj = json.load(open(RES / "a9_umlip_sample_summary.json"))
    for a in ("C", "D"):
        cov[a] = dict(n_pool=sj[a]["n_unique_valid"], n_eligible=sj[a]["n_eligible"],
                      pool_file=f"a9_umlip_sample_summary.json ({a}.n_unique_valid)",
                      eligible_file=f"a9_umlip_sample_summary.json ({a}.n_eligible)")
    dep_all = allf[(allf["arm"] == "CVAE_dep") & (allf["mode"] == "full") & (allf["pot"] == "chgnet")]
    cov["CVAE_dep"] = dict(n_pool=len(dep_all), n_eligible=int(dep_all[Y].notna().sum()),
                           pool_file="a9_energetics_all.csv (CVAE_dep, full, chgnet rows)",
                           eligible_file="a9_energetics_all.csv (rows with decomposition energy)")
    for arm in ARMS:
        g = full[(full["arm"] == arm) & (full["pot"] == "chgnet")]
        n = len(g)
        fl = g["canonical_formula"].tolist()
        els = [{str(e) for e in Composition(f).elements if str(e) != "O"} for f in fl]
        add = lambda q, v, src="computed": crows.append(dict(arm=arm, quantity=q, value=v, source=src))  # noqa: E731
        add("n_candidates", n)
        c = cov[arm]
        add("n_unique_valid_pool", c["n_pool"], c["pool_file"])
        add("n_eligible_14_cation", c["n_eligible"], c["eligible_file"])
        add("share_pool_eligible_14_cation", c["n_eligible"] / c["n_pool"], "ratio of the two rows above")
        kk = int(g["known_b0"].sum()); lo, hi = wilson(kk, n)
        add("k_known_T_full", kk, "b0_common.formula_key + known_keys()")
        add("share_known_T_full", kk / n); add("share_known_lo", lo); add("share_known_hi", hi)
        add("k_in_training_table_a9", int(g["in_training_table"].sum()),
            "a9_energetics_all.csv in_training_table")
        for nc in (1, 2, 3):
            add(f"k_n_cations_{nc}", int((g["n_cations"] == nc).sum()))
        fam = pd.Series([K.family_id(f) for f in fl])
        vc = fam.value_counts()
        add("n_distinct_families", int(fam.nunique()), "a9_common.family_id")
        add("largest_family_size", int(vc.iloc[0]), "a9_common.family_id")
        add("n_singleton_families", int((vc == 1).sum()), "a9_common.family_id")
        st = pd.Series([f"{len(s)}c_{int(round(Composition(f).reduced_composition['O']))}O"
                        for f, s in zip(fl, els)]).value_counts()
        add("stoichiometry_classes", "; ".join(f"{k_}:{v_}" for k_, v_ in st.items()),
            "cation count and O count of the reduced formula")
        rec = g["decomposition_recipe"].astype(str)
        add("k_reduced_reference_Ti2O3", int(rec.str.contains("Ti2O3").sum()),
            "a9_energetics_all.csv decomposition_recipe")
        add("k_reduced_reference_SnO", int(rec.str.contains('"SnO"').sum()),
            "a9_energetics_all.csv decomposition_recipe")
        for el in REF14:
            add(f"elem_share_{el}", float(np.mean([el in s for s in els])))
    comp = pd.DataFrame(crows)
    comp.to_csv(RES / "b4_sample_composition.csv", index=False)
    kchk = full[full["pot"] == "chgnet"]
    checks.append(dict(check="known flag b0 (T_full via formula_key) vs a9 in_training_table",
                       n=len(kchk), n_mismatch=int((kchk["known_b0"] != kchk["in_training_table"]).sum())))

    # ------------------------------------------------------------------ cross potential
    xrows = []
    piv = full.pivot_table(index=["arm", "canonical_formula"], columns="pot", values=Y).dropna()
    src = ch_full["source"]
    for arm in ARMS:
        p = piv.loc[arm]
        for lev, sel in (("all", p.index),
                         ("prototype", [f for f in p.index if src[(arm, f)] == "prototype"]),
                         ("random", [f for f in p.index if src[(arm, f)] == "random"])):
            q = p.loc[sel]
            d = q["mace"] - q["chgnet"]
            agree = ((q["mace"] <= 0) == (q["chgnet"] <= 0))
            xrows.append(dict(arm=arm, stratum=lev, n=len(q),
                              mean_diff=float(d.mean()), median_diff=float(d.median()),
                              MAD=float(d.abs().mean()), max_abs=float(d.abs().max()),
                              sign_agreement=float(agree.mean()),
                              k_le0_both=int(((q["mace"] <= 0) & (q["chgnet"] <= 0)).sum()),
                              k_le0_chgnet_only=int(((q["mace"] > 0) & (q["chgnet"] <= 0)).sum()),
                              k_le0_mace_only=int(((q["mace"] <= 0) & (q["chgnet"] > 0)).sum()),
                              spearman=float(stats.spearmanr(q["chgnet"], q["mace"])[0])))
    xp = pd.DataFrame(xrows)
    xp.to_csv(RES / "b4_cross_potential.csv", index=False)
    old = pd.read_csv(RES / "a9_energetics_cross_potential.csv").set_index("arm")
    new = xp[xp["stratum"] == "all"].set_index("arm")
    checks.append(dict(check="cross-potential MAD and sign agreement vs a9_energetics_cross_potential.csv",
                       n=len(new),
                       max_abs_diff=float(max((new["MAD"] - old.loc[new.index, "MAD"]).abs().max(),
                                              (new["sign_agreement"] - old.loc[new.index, "sign_agreement"]).abs().max()))))

    # ------------------------------------------------------------------ power
    prow = []
    za, zb = stats.norm.ppf(0.975), stats.norm.ppf(0.80)
    n = 50
    p1 = 0.25
    h = (za + zb) * np.sqrt(2 / n)
    phi1 = np.arcsin(np.sqrt(p1))
    for direction, sgn in (("increase", 1), ("decrease", -1)):
        # Cohen's h = 2 asin(sqrt p2) - 2 asin(sqrt p1); detectable |h| = (za + zb) sqrt(2/n)
        p2 = np.sin(phi1 + sgn * h / 2) ** 2
        prow.append(dict(method="arcsine (Cohen h), normal approx.", n_per_arm=n, base_rate=p1,
                         direction=direction, detectable_rate=float(p2),
                         min_detectable_difference=float(abs(p2 - p1)), alpha=0.05, power=0.80))
    # exact power of the two-sided Fisher test, by enumeration
    k = np.arange(n + 1)
    pv = np.ones((n + 1, n + 1))
    for i in range(n + 1):
        for j in range(n + 1):
            pv[i, j] = stats.fisher_exact([[i, n - i], [j, n - j]])[1]
    rej = pv <= 0.05
    b1 = stats.binom.pmf(k, n, p1)
    grid = np.round(np.arange(0.0, 1.0001, 0.005), 3)
    pw = np.array([float(b1 @ rej @ stats.binom.pmf(k, n, p2)) for p2 in grid])
    up = grid[(grid > p1) & (pw >= 0.80)]
    dn = grid[(grid < p1) & (pw >= 0.80)]
    prow.append(dict(method="Fisher exact, two-sided, enumerated", n_per_arm=n, base_rate=p1,
                     direction="increase", detectable_rate=float(up.min()),
                     min_detectable_difference=float(up.min() - p1), alpha=0.05, power=0.80))
    prow.append(dict(method="Fisher exact, two-sided, enumerated", n_per_arm=n, base_rate=p1,
                     direction="decrease", detectable_rate=float(dn.max()),
                     min_detectable_difference=float(p1 - dn.max()), alpha=0.05, power=0.80))
    # n per arm needed for a 10-point difference (0.25 vs 0.35), arcsine approximation
    h10 = abs(2 * np.arcsin(np.sqrt(0.35)) - 2 * np.arcsin(np.sqrt(0.25)))
    prow.append(dict(method="arcsine, n per arm for 0.25 vs 0.35", n_per_arm=int(np.ceil(2 * ((za + zb) / h10) ** 2)),
                     base_rate=p1, direction="increase", detectable_rate=0.35,
                     min_detectable_difference=0.10, alpha=0.05, power=0.80))
    pd.DataFrame(prow).to_csv(RES / "b4_power.csv", index=False)

    # ------------------------------------------------------------------ figure data
    ch = full[full["pot"] == "chgnet"].set_index(["arm", "canonical_formula"])
    ma = full[full["pot"] == "mace"].set_index(["arm", "canonical_formula"])
    fig = pd.DataFrame(dict(
        arm=[a for a, _ in ch.index], canonical_formula=[f for _, f in ch.index],
        reduced_formula=ch["formula"].values, key=ch["key"].values,
        n_cations=ch["n_cations"].astype(int).values,
        dE_chgnet=ch[Y].values,
        dE_mace=ma.reindex(ch.index)[Y].values,
        best_structure_tag=ch["best_prototype"].values,
        structure_source=ch["source"].values,
        best_converged_chgnet=ch["converged"].astype(bool).values,
        best_converged_mace=ma.reindex(ch.index)["converged"].values,
        spread_chgnet=ch["spread_eV_per_atom"].values,
        n_hypotheses=ch["n_hypotheses"].astype(int).values,
        known_T_full=ch["known_b0"].values))
    fig["arm"] = pd.Categorical(fig["arm"], ARMS, ordered=True)
    fig = fig.sort_values(["arm", "dE_chgnet"]).reset_index(drop=True)
    fig.to_csv(RES / "b4_figure_data.csv", index=False)

    # formulas relaxed independently in more than one arm: a direct look at search noise
    rep = fig.groupby("key").filter(lambda g: g["arm"].nunique() > 1)
    if len(rep):
        rr = []
        for key, g in rep.groupby("key"):
            rr.append(dict(key=key, reduced_formula=g["reduced_formula"].iloc[0],
                           arms=";".join(map(str, g["arm"])),
                           best_tags=";".join(g["best_structure_tag"]),
                           dE_chgnet_values=";".join(f"{v:.4f}" for v in g["dE_chgnet"]),
                           dE_chgnet_range=float(g["dE_chgnet"].max() - g["dE_chgnet"].min()),
                           dE_mace_range=float(g["dE_mace"].max() - g["dE_mace"].min())))
        pd.DataFrame(rr).to_csv(RES / "b4_repeat_formulas.csv", index=False)
        print(pd.DataFrame(rr).to_string())

    pd.DataFrame(checks).to_csv(RES / "b4_consistency_checks.csv", index=False)
    print(prot.T.to_string())
    print(pd.DataFrame(urows).T.to_string())
    print(xp.to_string())
    print(pd.DataFrame(prow).to_string())
    print(pd.DataFrame(checks).to_string())


ARM_TEX = {"A": "A", "B": "B", "C": "C", "D": "D", "CVAE_dep": "Batch-floor"}


def _f(x, nd=3):
    return "--" if not np.isfinite(x) else f"{x:+.{nd}f}".replace("-", "$-$")


def write_tex(strat: pd.DataFrame):
    """Booktabs body: one row per arm and stratum, CHGNet and MACE-MP-0 side by side."""
    lines = []
    order = [("all", "all", "All"), ("best_structure_source", "prototype", "Prototype best"),
             ("best_structure_source", "random", "Random best"),
             ("n_cations", "1", "1 cation"), ("n_cations", "2", "2 cations"),
             ("n_cations", "3", "3 cations")]
    for arm in ARMS:
        first = True
        for st, lev, lab in order:
            r = {}
            for pot in ("chgnet", "mace"):
                q = strat[(strat["arm"] == arm) & (strat["potential"] == pot)
                          & (strat["stratum"] == st) & (strat["level"] == lev)]
                r[pot] = q.iloc[0] if len(q) else None
            if r["chgnet"] is None or r["chgnet"]["n"] == 0:
                continue
            cells = [ARM_TEX[arm] if first else "", lab, str(int(r["chgnet"]["n"]))]
            for pot in ("chgnet", "mace"):
                q = r[pot]
                cells += [f"{_f(q['median'])} [{_f(q['q25'])}, {_f(q['q75'])}]",
                          f"{100*q['share_le0']:.0f} ({100*q['wilson_lo']:.0f}--{100*q['wilson_hi']:.0f})"]
            lines.append(" & ".join(cells) + r" \\")
            first = False
        lines.append(r"\addlinespace")
    if lines and lines[-1] == r"\addlinespace":
        lines.pop()
    (RES / "b4_stratified.tex").write_text(
        "% Columns: arm & stratum & n & CHGNet median [IQR] & CHGNet share <= 0 (%, Wilson 95% CI)"
        " & MACE-MP-0 median [IQR] & MACE-MP-0 share <= 0 (%, Wilson 95% CI)\n"
        "% Decomposition energy into binary oxides, eV per atom. Strata use the CHGNet best structure.\n"
        + "\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
