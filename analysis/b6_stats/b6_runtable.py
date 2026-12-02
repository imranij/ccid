"""b6_runtable.py -- per-run table, arm summary, held-out rediscovery, cumulative curves,
overlap between arms, cross-check against the b1 and b2 reports, and the cluster-level
arrays used by the hierarchical bootstrap (b6_pairwise.py).

Every count is taken over the valid proposals of one run (valid == True); 'distinct'
means distinct formula_key within the run. All shares in the run table are shares of the
run's distinct valid formulas.

Outputs (results/): b6_run_table.csv, b6_arm_summary.csv, b6_rediscovery.csv,
b6_rediscovery_breakdown.csv, b6_cumulative.csv, b6_saturation.csv, b6_overlap.csv,
b6_variance_split.csv, b6_crosscheck.csv, b6_access_check.json
Cache: analysis/b6_stats/cache/clusters_top<K>.pkl
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402

import pickle  # noqa: E402
import time  # noqa: E402
from itertools import combinations  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

R = S.RESULTS
TS = S.TARGET_SETS


def run_row(g: pd.DataFrame, K: int) -> tuple[dict, dict]:
    """Metrics of one run; also returns the per-key sets needed downstream."""
    v = g[g["valid"]]
    uk = list(dict.fromkeys(v["key"]))
    a = S.ann_frame(uk) if uk else pd.DataFrame(
        columns=["chem_pass", "open_shell", "family", "n_cat", "hfzral"])
    kn, dev = S.known(), S.dev_keys()
    novel = [k for k in uk if k not in kn]
    unseen = [k for k in uk if k not in dev]
    yld = [k for k in novel if a.loc[k, "chem_pass"]]
    n_dv = len(uk)
    m = dict(proposals=len(g), valid=int(len(v)), validity=len(v) / max(1, len(g)),
             distinct_valid=n_dv,
             in_development=int(sum(k in dev for k in uk)),
             known=int(n_dv - len(novel)), novel=len(novel), unseen=len(unseen),
             chem_pass=int(a["chem_pass"].sum()) if n_dv else 0,
             selectivity=float(a["chem_pass"].mean()) if n_dv else np.nan,
             yield_=len(yld),
             families=int(a["family"].nunique()) if n_dv else 0,
             yield_families=int(a.loc[yld, "family"].nunique()) if yld else 0,
             open_shell_share=float(a["open_shell"].mean()) if n_dv else np.nan,
             hfzral_share=float(a["hfzral"].mean()) if n_dv else np.nan,
             mean_n_cations=float(a["n_cat"].mean()) if n_dv else np.nan,
             share_4_cations=float((a["n_cat"] == 4).mean()) if n_dv else np.nan)
    sets = dict(valid=set(uk), yield_=set(yld), unseen=set(unseen))
    return m, sets


def clusters(g: pd.DataFrame, arm: str) -> dict:
    """Cluster-level sums for the within-run bootstrap.
    Non-substitution arms: cluster = family of the filter's output formula (a9 family_id);
    proposals for which the filter returned no formula are singleton clusters (aggregated
    as n_singletons, each with one proposal and nothing valid).
    Substitution arms: cluster = parent formula; a distinct formula produced validly from
    k parents in the run is credited 1/k to each of them, so the sums over all clusters
    equal the run's observed values exactly."""
    kn, dev, tg = S.known(), S.dev_keys(), S.targets()
    v = g[g["valid"]]
    uk = list(dict.fromkeys(v["key"]))
    S.annotate(uk)
    per_key = pd.DataFrame({"key": uk})
    per_key["dv"] = 1.0
    per_key["chem"] = [float(S.ann(k)[0]) for k in uk]
    per_key["yield_"] = [float(S.ann(k)[0] and k not in kn) for k in uk]
    per_key["unseen"] = [float(k not in dev) for k in uk]
    for ts in TS:
        per_key[f"hits_{ts}"] = [float(k in tg[ts]) for k in uk]
    kcols = ["dv", "chem", "yield_", "unseen"] + [f"hits_{ts}" for ts in TS]
    if "parent" in g.columns and S.ARMS[arm]["kind"] in ("substitution", "threshold"):
        cl = g["parent"].astype(str)
        prop = g.groupby(cl).agg(n_prop=("valid", "size"), n_valid=("valid", "sum"))
        pk = v[["key"]].assign(cl=cl[v.index].values).drop_duplicates()
        kcount = pk.groupby("key")["cl"].transform("size")
        pk = pk.assign(w=1.0 / kcount.values).merge(per_key, on="key")
        for c in kcols:
            pk[c] = pk[c] * pk["w"]
        ksum = pk.groupby("cl")[kcols].sum()
        out = prop.join(ksum, how="left").fillna(0.0)
        n_single = 0
    else:
        has = g["key"] != ""
        S.annotate(set(g.loc[has, "key"]))
        fam = g.loc[has, "key"].map(lambda k: S.ann(k)[2])
        prop = pd.DataFrame({"fam": fam.values, "valid": g.loc[has, "valid"].values}) \
            .groupby("fam").agg(n_prop=("valid", "size"), n_valid=("valid", "sum"))
        per_key["fam"] = [S.ann(k)[2] for k in uk]
        ksum = per_key.groupby("fam")[kcols].sum()
        out = prop.join(ksum, how="left").fillna(0.0)
        n_single = int((~has).sum())
    out = out.astype(float)
    return dict(M=out[["n_prop", "n_valid"] + kcols].to_numpy(), cols=["n_prop", "n_valid"] + kcols,
                n_singletons=n_single)


def rediscovery_rows(arm, K, run, sets, reach):
    tg = S.targets()
    rows = []
    for ts in TS:
        hits = sets["valid"] & tg[ts]
        rows.append(dict(arm=arm, top_cations=K, run=run, target_set=ts,
                         targets_withheld_from_arm=S.ARMS[arm]["heldout"],
                         n_targets=len(tg[ts]), hits=len(hits),
                         recall=len(hits) / len(tg[ts]),
                         reachable_targets=len(reach[ts]),
                         hits_reachable=len(hits & reach[ts]),
                         recall_reachable=len(hits & reach[ts]) / max(1, len(reach[ts])),
                         distinct_valid_unseen=len(sets["unseen"]),
                         precision=len(hits) / len(sets["unseen"]) if sets["unseen"] else np.nan))
    return rows


def breakdown_rows(arm, K, pooled_valid, reach):
    """Pooled (5-run) hits per target set split by number of cations and by source table."""
    t = S.tox().set_index("key")
    tg = S.targets()
    rows = []
    for ts in TS:
        T = sorted(tg[ts])
        sub = t.loc[T]
        for by in ("n_cations", "sources"):
            for val, h in sub.groupby(by):
                ks = set(h.index)
                rows.append(dict(arm=arm, top_cations=K, target_set=ts, split_by=by,
                                 value=str(val), n_targets=len(ks),
                                 reachable_targets=len(ks & reach[ts]),
                                 hits_pooled=len(ks & pooled_valid)))
    return rows


def cumulative_rows(arm, K, d):
    """Runs concatenated in order 0..4; grid every 1,000 proposals up to 100,000."""
    kn, tg = S.known(), S.targets()
    d = d.sort_values(["run"], kind="stable").reset_index(drop=True)
    rows = []
    seen, seen_y = set(), set()
    seen_t = {ts: set() for ts in TS}
    keys = d["key"].to_numpy()
    valid = d["valid"].to_numpy()
    n = len(d)
    for end in range(1000, min(n, 100000) + 1, 1000):
        for i in range(end - 1000, end):
            if not valid[i]:
                continue
            k = keys[i]
            if k in seen:
                continue
            seen.add(k)
            if k not in kn and S.ann(k)[0]:
                seen_y.add(k)
            for ts in TS:
                if k in tg[ts]:
                    seen_t[ts].add(k)
        r = dict(arm=arm, top_cations=K, proposals=end, cum_distinct_valid=len(seen),
                 cum_yield=len(seen_y))
        for ts in TS:
            r[f"cum_hits_{ts}"] = len(seen_t[ts])
        rows.append(r)
    return rows


def crosscheck(rt: pd.DataFrame) -> pd.DataFrame:
    """Compare per-run values with the b2 descriptives and the b1 run-stats files."""
    out = []
    b2 = pd.read_csv(R / "b2_arm_descriptives.csv")
    b2map = {"A": "A", "B": "B", "Bgap": "Bgap", "R": "R", "C": "C",
             "C_thr1e-2": "C_thr1e-2", "C_thr1e-4": "C_thr1e-4"}
    pairs = [("validity", "validity"), ("distinct_valid", "distinct_valid"),
             ("novel", "novel_count"), ("unseen", "unseen_count"), ("families", "families"),
             ("selectivity", "chem_pass_share"), ("yield", "novel_chem_pass"),
             ("open_shell_share", "open_shell_share")]
    for _, r in rt.iterrows():
        if r["arm"] in b2map:
            ref = b2[(b2["arm"] == b2map[r["arm"]]) & (b2["top_cations"] == r["top_cations"])
                     & (b2["run"] == r["run"])]
            src = "b2_arm_descriptives.csv"
            cols = pairs
            stale = False
        else:
            refs = []
            for f, mp in (("b1_short_draws_run_stats.csv",
                           {"Dshort": "D", "Dshortmasked": "Dmasked", "Dshortseed0": "Dseed0",
                            "Dfull": "Dfull", "Dfullmasked": "Dfullmasked"}),
                          ("b1_draws_run_stats.csv",
                           {"D": "D", "Dmasked": "Dmasked", "Dseed0": "Dseed0",
                            "Dfull": "Dfull", "Dfullmasked": "Dfullmasked"})):
                p = R / f
                if p.exists() and r["arm"] in mp:
                    refs.append((f, mp[r["arm"]], p))
            if not refs:
                continue
            f, lab, p = refs[0] if r["arm"] not in ("D", "Dmasked", "Dseed0") else refs[-1]
            b1 = pd.read_csv(p)
            ref = b1[(b1["arm"] == lab) & (b1["top_cations"] == r["top_cations"])
                     & (b1["run"] == r["run"])]
            src = f
            stale = p.stat().st_mtime < _pl.Path(S.ARMS[r["arm"]]["draws"][r["top_cations"]]).stat().st_mtime
            cols = [("validity", "validity"), ("distinct_valid", "distinct_valid"),
                    ("novel", "distinct_novel"), ("selectivity", "selectivity"),
                    ("yield", "novel_chem_pass")]
        if ref.empty:
            continue
        ref = ref.iloc[0]
        for mine, theirs in cols:
            a, b = float(r[mine]), float(ref[theirs])
            out.append(dict(arm=r["arm"], top_cations=r["top_cations"], run=r["run"],
                            metric=mine, b6_value=a, reference_file=src, reference_column=theirs,
                            reference_value=b, match=bool(abs(a - b) < 1e-9 * max(1, abs(b))),
                            reference_older_than_draws=stale))
    return pd.DataFrame(out)


def access_check() -> dict:
    """Verify that no arm used test formulas: B and Bgap weights reproduce from development
    records only, arm C parents are development formulas, learned-model vocabulary follows
    the train-split rule."""
    import b2_common as W
    t = S.tox()
    dev = t[t["split"].isin(["train", "val"])]
    test = set(t.loc[t["split"] == "test", "key"])
    w = pd.read_csv(R / "b2_arm_weights.csv")
    res = {}
    for arm, recs in (("B", dev), ("Bgap", dev[dev["u_g"] >= 0.5])):
        wl = W.whitelist_cations()
        mine = W.frequency_weights(recs, wl); mine = mine / mine.sum()
        allrec = t if arm == "B" else t[t["u_g"] >= 0.5]
        alt = W.frequency_weights(allrec, wl); alt = alt / alt.sum()
        ww = w[(w["arm"] == arm) & (w["K"] == 4) & (w["kind"] == "cation_weight")].set_index("item")["value"]
        ww = np.array([ww.get(e, 0.0) for e in wl])
        res[arm] = dict(max_abs_diff_vs_development_weights=float(np.abs(mine - ww).max()),
                        max_abs_diff_vs_weights_with_test=float(np.abs(alt - ww).max()),
                        uses_development_only=bool(np.abs(mine - ww).max() < 1e-9))
    for arm in ("C", "C_thr1e-2", "C_thr1e-4"):
        for K in (4, 3):
            if not S.available(arm, K):
                continue
            d = pd.read_csv(S.ARMS[arm]["draws"][K], usecols=["parent_key"], keep_default_na=False)
            pk = set(d["parent_key"].astype(str))
            res[f"{arm}_top{K}"] = dict(n_parents=len(pk), parents_in_test=len(pk & test),
                                        parents_not_in_development=len(pk - S.dev_keys()))
    sys.path.insert(0, _CCID_ROOT + "/analysis/b1_models")
    import b1_common as M  # noqa: E402  (vocabulary rule)
    train = t[t["split"] == "train"]
    rule = M.ox_vocab(train)
    for arm in ("D", "Dshort"):
        p = S.ARMS[arm]["vocab"]
        if _pl.Path(p).exists():
            res[f"{arm}_vocab"] = dict(matches_train_split_rule=S.load_vocab(arm) == rule,
                                       n=len(S.load_vocab(arm)))
    # CVAE-full: its training rows (seed-42 row split of the full table, b1_full.py)
    try:
        from composition_cvae_common import load_material_table, split_indices
        table = load_material_table(S.ROOT, include_double=True)
        sp = split_indices(len(table), seed=42)
        keys = table["formula"].map(S.B.formula_key).to_numpy()
        tr = set(keys[sp["train"]])
        res["Dfull_training_rows"] = {
            ts: dict(n_targets=len(T), targets_in_training_rows=len(T & tr),
                     reachable_top4_in_training_rows=len(S.reachable_targets(4)[ts] & tr))
            for ts, T in S.targets().items()}
    except Exception as e:  # noqa: BLE001
        res["Dfull_training_rows"] = f"not computed: {e!r}"
    return res


def main():
    t0 = time.time()
    rt_rows, red_rows, br_rows, cum_rows = [], [], [], []
    pooled = {}
    for K in S.SETTINGS:
        reach = S.reachable_targets(K)
        cl_store = {}
        arms = S.available_arms(K)
        for arm in arms:
            d = S.load_draws(arm, K)
            S.annotate(set(d.loc[d["key"] != "", "key"]))
            pv, py = set(), set()
            for run, g in d.groupby("run"):
                m, sets = run_row(g, K)
                rt_rows.append(dict(arm=arm, label=S.label(arm), kind=S.ARMS[arm]["kind"],
                                    top_cations=K, run=int(run), **m))
                red_rows += rediscovery_rows(arm, K, int(run), sets, reach)
                pv |= sets["valid"]; py |= sets["yield_"]
                cl_store[(arm, int(run))] = clusters(g, arm)
            # cumulative over the 5 runs
            uns = {k for k in pv if k not in S.dev_keys()}
            for r in rediscovery_rows(arm, K, -1, dict(valid=pv, unseen=uns, yield_=py), reach):
                r["run"] = "pooled"
                red_rows.append(r)
            br_rows += breakdown_rows(arm, K, pv, reach)
            cum_rows += cumulative_rows(arm, K, d)
            pooled[(arm, K)] = dict(valid=pv, yield_=py)
            S.log(f"top{K} {arm}: done ({time.time() - t0:.0f}s)")
        with open(S.CACHE / f"clusters_top{K}.pkl", "wb") as fh:
            pickle.dump(cl_store, fh)
    S.save_ann()

    rt = pd.DataFrame(rt_rows).rename(columns={"yield_": "yield"})
    S.write_csv(rt, "b6_run_table.csv")
    num = [c for c in rt.columns if c not in ("arm", "label", "kind", "top_cations", "run")]
    g = rt.groupby(["arm", "label", "kind", "top_cations"], sort=False)[num]
    summ = pd.concat({s: g.agg(s) for s in ("mean", "std", "min", "max")}, axis=1)
    summ.columns = [f"{c}_{s}" for s, c in summ.columns]
    summ = summ.reset_index()
    summ.insert(4, "n_runs", g.size().values)
    S.write_csv(summ, "b6_arm_summary.csv")

    red = pd.DataFrame(red_rows)
    # enrichment: precision divided by Random's precision at the same setting and target set
    # (per-run rows: mean of Random's per-run precision; pooled rows: Random's pooled precision)
    red["random_precision"] = np.nan
    for (K, ts), h in red.groupby(["top_cations", "target_set"]):
        a = h[h["arm"] == "A"]
        if a.empty:
            continue
        per_run = a.loc[a["run"] != "pooled", "precision"].mean()
        pool = a.loc[a["run"] == "pooled", "precision"].iloc[0]
        idx = h.index
        red.loc[idx, "random_precision"] = np.where(h["run"] == "pooled", pool, per_run)
    red["enrichment"] = red["precision"] / red["random_precision"]
    S.write_csv(red, "b6_rediscovery.csv")
    S.write_csv(pd.DataFrame(br_rows), "b6_rediscovery_breakdown.csv")

    cum = pd.DataFrame(cum_rows)
    S.write_csv(cum, "b6_cumulative.csv")
    sat = []
    for (arm, K), h in cum.groupby(["arm", "top_cations"], sort=False):
        h = h.set_index("proposals")
        if 100000 not in h.index or 80000 not in h.index:
            continue
        run4 = rt[(rt["arm"] == arm) & (rt["top_cations"] == K) & (rt["run"] == 4)].iloc[0]
        mean_run = rt[(rt["arm"] == arm) & (rt["top_cations"] == K)]
        for met, col, rcol in (("yield", "cum_yield", "yield"),
                               ("distinct_valid", "cum_distinct_valid", "distinct_valid")):
            new5 = h.loc[100000, col] - h.loc[80000, col]
            sat.append(dict(arm=arm, top_cations=K, metric=met,
                            cum_after_run0=int(h.loc[20000, col]),
                            cum_after_runs0_3=int(h.loc[80000, col]),
                            cum_after_runs0_4=int(h.loc[100000, col]),
                            run4_value=int(run4[rcol]), new_in_run4=int(new5),
                            share_of_run4_new=new5 / run4[rcol] if run4[rcol] else np.nan,
                            new_in_run4_over_mean_run=new5 / mean_run[rcol].mean()
                            if mean_run[rcol].mean() else np.nan,
                            growth_1_to_5_runs=h.loc[100000, col] / h.loc[20000, col]
                            if h.loc[20000, col] else np.nan))
    S.write_csv(pd.DataFrame(sat), "b6_saturation.csv")

    ov = []
    for K in S.SETTINGS:
        arms = [a for (a, k) in pooled if k == K]
        for a, b in combinations(arms, 2):
            for what in ("valid", "yield_"):
                x, y = pooled[(a, K)][what], pooled[(b, K)][what]
                u = len(x | y)
                ov.append(dict(top_cations=K, arm_1=a, arm_2=b,
                               set=("distinct_valid" if what == "valid" else "yield"),
                               n_1=len(x), n_2=len(y), intersection=len(x & y), union=u,
                               jaccard=len(x & y) / u if u else np.nan))
    S.write_csv(pd.DataFrame(ov), "b6_overlap.csv")

    # sampling vs training variance of the learned model
    vs = []
    for full, seed0 in (("D", "Dseed0"), ("Dshort", "Dshortseed0")):
        a = rt[(rt["arm"] == full) & (rt["top_cations"] == 4)]
        b = rt[(rt["arm"] == seed0) & (rt["top_cations"] == 4)]
        if a.empty or b.empty:
            S.log(f"variance split {full}/{seed0}: files absent, skipped")
            continue
        for met in ("validity", "distinct_valid", "selectivity", "yield", "families"):
            sa, sb = a[met].std(), b[met].std()
            vs.append(dict(arm=full, seed0_arm=seed0, metric=met,
                           mean_training_and_sampling_seeds=a[met].mean(),
                           sd_training_and_sampling_seeds=sa,
                           mean_sampling_seed_only=b[met].mean(), sd_sampling_seed_only=sb,
                           variance_ratio=(sa ** 2 / sb ** 2) if sb > 0 else np.nan,
                           share_variance_from_sampling=min(1.0, sb ** 2 / sa ** 2) if sa > 0 else np.nan))
    S.write_csv(pd.DataFrame(vs), "b6_variance_split.csv")

    cc = crosscheck(rt)
    S.write_csv(cc, "b6_crosscheck.csv")
    if not cc.empty:
        bad = cc[~cc["match"]]
        S.log(f"cross-check: {len(cc)} comparisons, {len(bad)} mismatches")
        if len(bad):
            print(bad.to_string())
    S.save_json(access_check(), R / "b6_access_check.json")
    S.log(f"done {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
