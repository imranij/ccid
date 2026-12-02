"""test_b6.py -- invariants of the b6 outputs (plain asserts; run with `python test_b6.py`).

Reads results/b6_*.csv, results/b6_*.json and the b0 result files. Writes nothing. Also run
by tests/test_b6_outputs.py.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

R = S.RESULTS
n_checks = 0


def check(cond, msg):
    global n_checks
    assert bool(cond), msg
    n_checks += 1


def main():
    rt = pd.read_csv(R / "b6_run_table.csv")
    summ = pd.read_csv(R / "b6_arm_summary.csv")
    red = pd.read_csv(R / "b6_rediscovery.csv", keep_default_na=False)

    # run table
    check((rt["proposals"] == 20000).all(), "every run has 20,000 proposals")
    check(rt.groupby(["arm", "top_cations"]).size().eq(5).all(), "every arm/setting has 5 runs")
    check((rt["valid"] <= rt["proposals"]).all(), "valid <= proposals")
    check((rt["distinct_valid"] <= rt["valid"]).all(), "distinct valid <= valid")
    check((rt["yield"] <= rt["novel"]).all(), "yield <= novel")
    check((rt["novel"] <= rt["distinct_valid"]).all(), "novel <= distinct valid")
    check((rt["known"] + rt["novel"] == rt["distinct_valid"]).all(), "known + novel = distinct valid")
    check((rt["in_development"] + rt["unseen"] == rt["distinct_valid"]).all(),
          "in development + unseen = distinct valid")
    check((rt["in_development"] <= rt["known"]).all(), "development formulas are known formulas")
    check((rt["chem_pass"] <= rt["distinct_valid"]).all(), "chem-pass <= distinct valid")
    check(np.allclose(rt["selectivity"], rt["chem_pass"] / rt["distinct_valid"]), "selectivity = chem-pass share")
    check(np.allclose(rt["validity"], rt["valid"] / rt["proposals"]), "validity = valid / proposals")
    check((rt["yield_families"] <= rt["families"]).all(), "yield families <= families")
    check((rt["families"] <= rt["distinct_valid"]).all(), "families <= distinct valid")
    for c in ("open_shell_share", "hfzral_share", "share_4_cations", "selectivity", "validity"):
        check(rt[c].between(0, 1).all(), f"{c} in [0, 1]")
    check(rt["mean_n_cations"].between(1, 4).all(), "mean number of cations in [1, 4]")
    check((rt.loc[rt["top_cations"] == 3, "share_4_cations"] == 0).all(), "no 4-cation output at top-3")

    # arm summary consistent with run table
    for _, s in summ.iterrows():
        h = rt[(rt["arm"] == s["arm"]) & (rt["top_cations"] == s["top_cations"])]
        for m in ("validity", "distinct_valid", "selectivity", "yield", "families"):
            check(np.isclose(h[m].mean(), s[f"{m}_mean"]), f"summary mean {s['arm']} {m}")
            check(np.isclose(h[m].std(), s[f"{m}_std"]), f"summary sd {s['arm']} {m}")
            check(h[m].min() == s[f"{m}_min"] and h[m].max() == s[f"{m}_max"], f"summary range {s['arm']} {m}")

    # rediscovery
    for c in ("hits", "n_targets", "reachable_targets", "hits_reachable", "distinct_valid_unseen"):
        red[c] = pd.to_numeric(red[c])
    for c in ("recall", "recall_reachable"):
        red[c] = pd.to_numeric(red[c])
    check((red["recall"] <= 1).all() and (red["recall_reachable"] <= 1).all(), "recall <= 1")
    check((red["hits"] <= red["reachable_targets"]).all(), "hits <= reachable targets")
    check((red["hits"] == red["hits_reachable"]).all(), "every hit is a reachable target")
    check((red["hits"] <= red["distinct_valid_unseen"]).all(), "hits <= distinct valid unseen")
    sizes = red.groupby("target_set")["n_targets"].first().to_dict()
    check(sizes == {"test_all": 763, "test_wide_gap": 179, "test_low_hull": 90}, f"target sizes {sizes}")
    per = red[red["run"] != "pooled"].copy()
    per["run"] = per["run"].astype(int)
    m = per.merge(rt, on=["arm", "top_cations", "run"])
    check((m["distinct_valid_unseen"] == m["unseen"]).all(), "rediscovery unseen = run-table unseen")
    pool = red[red["run"] == "pooled"].set_index(["arm", "top_cations", "target_set"])["hits"]
    mx = per.groupby(["arm", "top_cations", "target_set"])["hits"].max()
    check((pool.reindex(mx.index) >= mx).all(), "pooled hits >= hits of every run")

    # cumulative curves
    cum = pd.read_csv(R / "b6_cumulative.csv")
    for (a, K), h in cum.groupby(["arm", "top_cations"]):
        h = h.sort_values("proposals")
        for c in [c for c in h.columns if c.startswith("cum_")]:
            check((np.diff(h[c]) >= 0).all(), f"cumulative {c} non-decreasing {a} {K}")
        r0 = rt[(rt["arm"] == a) & (rt["top_cations"] == K) & (rt["run"] == 0)].iloc[0]
        h20 = h[h["proposals"] == 20000].iloc[0]
        check(h20["cum_distinct_valid"] == r0["distinct_valid"], f"cumulative at 20,000 = run 0 ({a}, {K})")
        check(h20["cum_yield"] == r0["yield"], f"cumulative yield at 20,000 = run 0 ({a}, {K})")
        p = red[(red["arm"] == a) & (red["top_cations"] == K) & (red["run"] == "pooled")]
        last = h[h["proposals"] == 100000].iloc[0]
        for ts in S.TARGET_SETS:
            check(last[f"cum_hits_{ts}"] == p[p["target_set"] == ts]["hits"].iloc[0],
                  f"cumulative hits at 100,000 = pooled hits ({a}, {K}, {ts})")

    # overlap
    ov = pd.read_csv(R / "b6_overlap.csv")
    check(ov["jaccard"].between(0, 1).all(), "Jaccard in [0, 1]")
    check((ov["intersection"] <= ov[["n_1", "n_2"]].min(axis=1)).all(), "intersection <= smaller set")

    # pairwise
    pw = pd.read_csv(R / "b6_pairwise.csv")
    check((pw["p_perm"] >= 2 / 252 - 1e-12).all(), "permutation p >= 2/252")
    check((pw["p_holm"] >= pw["p_perm"] - 1e-12).all(), "Holm-adjusted p >= raw p")
    check((pw["n_permutations"] == 252).all(), "252 permutations")
    ok = pw.dropna(subset=["ci_lo", "ci_hi"])
    check((ok["ci_lo"] <= ok["ci_hi"]).all(), "interval ordered")

    # filter sensitivity reference agrees with the draws files
    p = R / "b6_filter_sensitivity_check.csv"
    if p.exists():
        c = pd.read_csv(p)
        check((c["key_mismatch"] == 0).all() and (c["valid_mismatch"] == 0).all(),
              "re-filtered reference vectors reproduce the draws files")
        fs = pd.read_csv(R / "b6_filter_sensitivity.csv")
        ref = fs[fs["factor"] == "reference"].set_index("arm")
        sm = summ[summ["top_cations"] == 4].set_index("arm")
        for a in ref.index:
            check(np.isclose(ref.loc[a, "distinct_valid_mean"], sm.loc[a, "distinct_valid_mean"]),
                  f"filter-sensitivity reference = run table ({a})")
            check(np.isclose(ref.loc[a, "yield_mean"], sm.loc[a, "yield_mean"]),
                  f"filter-sensitivity reference yield = run table ({a})")

    # conditioning
    p = R / "b6_conditioning.csv"
    if p.exists():
        cm = pd.read_csv(p)
        sw = cm[cm["req_u_g"].notna()]
        check((sw["n"] == 4000).all(), "4,000 proposals per sweep cell")
        check(sw.groupby("seed").size().eq(11).all(), "11 requested values per seed")
        check((cm["distinct_valid"] <= cm["validity"] * cm["n"] + 1e-9).all(), "conditioning distinct <= valid")
        check((cm["yield"] <= cm["distinct_valid"]).all(), "conditioning yield <= distinct valid")

    # access check
    import json
    ac = json.loads((R / "b6_access_check.json").read_text())
    for k, v in ac.items():
        if isinstance(v, dict) and "parents_in_test" in v:
            check(v["parents_in_test"] == 0, f"{k}: no test parent")
        if isinstance(v, dict) and "uses_development_only" in v:
            check(v["uses_development_only"], f"{k}: development-only weights")
    print(f"test_b6: {n_checks} checks passed")


if __name__ == "__main__":
    main()
