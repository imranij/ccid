"""b6_conditioning.py -- response of the learned model to the requested gap utility.

Input: the condition sweep of the learned model (D when present, otherwise the 150-epoch
model Dshort as a labelled placeholder): b1_condsweep_<ARM>_top4.csv (4,000 proposals per
training seed per requested u_g in 0.0..1.0, filter top-4) and
b1_condsweep_<ARM>_elementmeans.csv (mean decoded element fractions before the filter).
Comparators: gap-conditioned frequency sampling (Bgap) and element-frequency sampling (B),
whose outputs do not depend on a request; the first 4,000 proposals of each of their five
top-4 runs are used so that counts are on the same 4,000-proposal footing.

Outputs (results/):
  b6_conditioning.csv               per arm x seed/run x requested value: validity, distinct
                                    valid, Hf/Zr/Al share, 4-cation share, selectivity, yield,
                                    data u_g of valid outputs that are oxide-table formulas
                                    (development and test separately), wide-gap target hits
  b6_conditioning_tests.csv         Spearman correlations of requested value with each
                                    response (seed-level means; 95% interval by resampling
                                    seeds, 2,000 replicates) and over requested-value means
  b6_conditioning_profile_match.csv cosine similarity and Spearman rank correlation between
                                    the mean decoded element-fraction profile and the mean
                                    composition of development records per u_g bin (bins:
                                    zero-gap group, then width 0.2 over positive gaps)
  b6_conditioning_profile_matched.csv each requested value against the bin that contains
                                    it (request 0 -> zero-gap group; 0.1 -> (0,0.2); 0.2, 0.3
                                    -> [0.2,0.4); ...; 0.8, 0.9, 1.0 -> [0.8,1.0]), with the
                                    rank of that bin among the six and the comparators'
                                    similarity to the same bin
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402

N_SUB = 4000
NB = 2000
SEED = 20261126
BINS = [("zero", None, None), ("(0,0.2)", 0.0, 0.2), ("[0.2,0.4)", 0.2, 0.4),
        ("[0.4,0.6)", 0.4, 0.6), ("[0.6,0.8)", 0.6, 0.8), ("[0.8,1.0]", 0.8, 1.01)]


def matching_bin(req: float) -> str:
    """Data bin that contains a requested value: the zero-gap group for a request of 0,
    otherwise the width-0.2 bin of positive-gap records containing it (1.0 falls in the
    closed top bin [0.8, 1.0])."""
    if req == 0:
        return "zero"
    for name, lo, hi in BINS[1:]:
        if lo <= req < hi:
            return name
    raise ValueError(req)


def cell_metrics(g: pd.DataFrame) -> dict:
    t = S.tox()
    t_dev = t[t["split"].isin(["train", "val"])].set_index("key")["u_g"]
    t_test = t[t["split"] == "test"].set_index("key")["u_g"]
    wg = S.targets()["test_wide_gap"]
    v = g[g["valid"]]
    uk = list(dict.fromkeys(v["key"]))
    a = S.ann_frame(uk) if uk else None
    kn = S.known()
    out = dict(n=len(g), validity=len(v) / len(g), distinct_valid=len(uk),
               hfzral_share=float(a["hfzral"].mean()) if uk else np.nan,
               share_4_cations=float((a["n_cat"] == 4).mean()) if uk else np.nan,
               selectivity=float(a["chem_pass"].mean()) if uk else np.nan,
               yield_=int(sum(a.loc[k, "chem_pass"] and k not in kn for k in uk)) if uk else 0)
    for nm, ser in (("dev", t_dev), ("test", t_test)):
        rows = v["key"][v["key"].isin(ser.index)]
        dk = sorted(set(rows))
        out[f"n_valid_rows_{nm}"] = int(len(rows))
        out[f"mean_u_g_{nm}_rows"] = float(ser.loc[rows].mean()) if len(rows) else np.nan
        out[f"n_distinct_{nm}"] = len(dk)
        out[f"mean_u_g_{nm}_distinct"] = float(ser.loc[dk].mean()) if dk else np.nan
    out["widegap_hits"] = len(set(uk) & wg)
    out["widegap_hit_rate_per_valid"] = float(v["key"].isin(wg).mean()) if len(v) else np.nan
    return out


def dev_bin_profiles(vocab: list[str]) -> pd.DataFrame:
    """Mean element-fraction vector (over the given vocabulary, renormalised) of the
    development records in each u_g bin."""
    t = S.tox()
    dev = t[t["split"].isin(["train", "val"])]
    idx = {e: i for i, e in enumerate(vocab)}
    X = np.zeros((len(dev), len(vocab)))
    for r, f in enumerate(dev["formula"]):
        c = S.B.parse_formula(f)
        for e, n in c.items():
            if e in idx:
                X[r, idx[e]] = n
    X = X / X.sum(1, keepdims=True)
    u = dev["u_g"].to_numpy()
    prof = {}
    for name, lo, hi in BINS:
        m = (u == 0) if lo is None else ((u > 0) & (u >= lo) & (u < hi))
        prof[name] = (X[m].mean(0), int(m.sum()))
    return prof


def compare(p: np.ndarray, q: np.ndarray, vocab: list[str], cation_only: bool):
    p, q = p.copy(), q.copy()
    if cation_only:
        o = vocab.index("O")
        p[o] = 0.0; q[o] = 0.0
    p = p / p.sum(); q = q / q.sum()
    cos = float(p @ q / (np.linalg.norm(p) * np.linalg.norm(q)))
    keep = np.ones(len(vocab), bool)
    if cation_only:
        keep[vocab.index("O")] = False
    rho = float(spearmanr(p[keep], q[keep]).statistic)
    return cos, rho


def seed_boot_spearman(df: pd.DataFrame, col: str, rng) -> tuple[float, float, float, int]:
    d = df[["seed", "req_u_g", col]].dropna()
    rho = spearmanr(d["req_u_g"], d[col]).statistic
    seeds = sorted(d["seed"].unique())
    bs = []
    for _ in range(NB):
        pick = rng.choice(seeds, size=len(seeds), replace=True)
        dd = pd.concat([d[d["seed"] == s] for s in pick])
        if dd[col].nunique() < 2:
            continue
        bs.append(spearmanr(dd["req_u_g"], dd[col]).statistic)
    return float(rho), float(np.nanpercentile(bs, 2.5)), float(np.nanpercentile(bs, 97.5)), len(d)


def main():
    arm = S.conditioning_arm()
    if arm is None:
        S.log("no conditioning sweep available; nothing written")
        return
    placeholder = arm != "D"
    c = S.ARMS[arm]["condsweep"]
    d = pd.read_csv(c["sweep"], keep_default_na=False)
    d["valid"] = d["valid"].astype(str) == "True"
    S.annotate(set(d.loc[d["valid"], "key"]))
    rows = []
    for (s, r), g in d.groupby(["train_seed", "req_u_g"]):
        rows.append(dict(arm=arm, label=S.label(arm), is_placeholder=placeholder,
                         seed=int(s), req_u_g=float(r), **cell_metrics(g)))
    for comp in ("Bgap", "B"):
        if not S.available(comp, 4):
            continue
        dc = S.load_draws(comp, 4)
        for run, g in dc.groupby("run"):
            rows.append(dict(arm=comp, label=S.label(comp), is_placeholder=False, seed=int(run),
                             req_u_g=np.nan, **cell_metrics(g.iloc[:N_SUB])))
    cm = pd.DataFrame(rows).rename(columns={"yield_": "yield"})
    S.write_csv(cm, "b6_conditioning.csv")

    # direct tests
    rng = np.random.default_rng(SEED)
    sweep = cm[cm["arm"] == arm]
    tests = []
    for col in ("mean_u_g_dev_rows", "mean_u_g_test_rows", "mean_u_g_dev_distinct",
                "mean_u_g_test_distinct", "widegap_hits", "widegap_hit_rate_per_valid",
                "hfzral_share", "share_4_cations", "validity", "distinct_valid", "selectivity",
                "yield"):
        rho, lo, hi, n = seed_boot_spearman(sweep, col, rng)
        mm = sweep.groupby("req_u_g")[col].mean().dropna()
        r2 = spearmanr(mm.index, mm.values)
        tests.append(dict(arm=arm, is_placeholder=placeholder, response=col,
                          spearman_seed_level=rho, ci_lo=lo, ci_hi=hi, n_points=n,
                          n_seeds=sweep["seed"].nunique(), n_boot=NB,
                          spearman_request_means=float(r2.statistic),
                          p_request_means=float(r2.pvalue),
                          value_at_req_0=float(mm.iloc[0]) if len(mm) else np.nan,
                          value_at_req_1=float(mm.iloc[-1]) if len(mm) else np.nan))
        for comp in ("Bgap", "B"):
            h = cm[cm["arm"] == comp]
            if len(h):
                tests[-1][f"{comp}_mean"] = float(h[col].mean())
                tests[-1][f"{comp}_sd"] = float(h[col].std())
    S.write_csv(pd.DataFrame(tests), "b6_conditioning_tests.csv")

    # element-profile match
    em = pd.read_csv(c["elementmeans"])
    voc = S.load_vocab(arm)
    pm = []
    prof_d = dev_bin_profiles(voc)
    for r, h in em.groupby("req_u_g"):
        p = h.groupby("element")["mean_fraction"].mean().reindex(voc).fillna(0.0).to_numpy()
        for name, (q, nrec) in prof_d.items():
            for co in (True, False):
                cos, rho = compare(p, q, voc, co)
                pm.append(dict(arm=arm, is_placeholder=placeholder, req_u_g=float(r), data_bin=name,
                               n_dev_records=nrec, profile="cations" if co else "with_O",
                               cosine=cos, spearman=rho))
    for comp in ("Bgap", "B"):
        if not S.available(comp, 4):
            continue
        cv = S.load_vocab(comp)
        prof_c = dev_bin_profiles(cv)
        acc = []
        for run in S.RUNS:
            X = S.load_decoded(comp, run)
            if X is None:
                continue
            X = np.clip(X[:N_SUB].astype(np.float64), 0, None)
            X = X / X.sum(1, keepdims=True)
            acc.append(X.mean(0))
        if not acc:
            continue
        p = np.mean(acc, axis=0)
        for name, (q, nrec) in prof_c.items():
            for co in (True, False):
                cos, rho = compare(p, q, cv, co)
                pm.append(dict(arm=comp, is_placeholder=False, req_u_g=np.nan, data_bin=name,
                               n_dev_records=nrec, profile="cations" if co else "with_O",
                               cosine=cos, spearman=rho))
    pm = pd.DataFrame(pm)
    # best-matching bin per requested value
    pm["best_bin_by_cosine"] = False
    for _, h in pm.groupby(["arm", "req_u_g", "profile"], dropna=False):
        pm.loc[h["cosine"].idxmax(), "best_bin_by_cosine"] = True
    pm["matching_bin"] = [(not pd.isna(r)) and matching_bin(r) == b
                          for r, b in zip(pm["req_u_g"], pm["data_bin"])]
    S.write_csv(pm, "b6_conditioning_profile_match.csv")

    # each requested value against the bin that contains it; comparators at the same bin
    mt = []
    order = [b[0] for b in BINS]
    for (r, prof), h in pm[pm["arm"] == arm].groupby(["req_u_g", "profile"]):
        mb = matching_bin(r)
        h = h.set_index("data_bin")
        rank = int((h["cosine"] > h.loc[mb, "cosine"]).sum()) + 1
        row = dict(arm=arm, is_placeholder=placeholder, req_u_g=r, profile=prof, matching_bin=mb,
                   cosine_matching=h.loc[mb, "cosine"], spearman_matching=h.loc[mb, "spearman"],
                   rank_of_matching_bin=rank, n_bins=len(h),
                   best_bin=h["cosine"].idxmax(), cosine_best=h["cosine"].max())
        for comp in ("Bgap", "B"):
            c2 = pm[(pm["arm"] == comp) & (pm["profile"] == prof)].set_index("data_bin")
            if len(c2):
                row[f"{comp}_cosine_matching"] = c2.loc[mb, "cosine"]
                row[f"{comp}_spearman_matching"] = c2.loc[mb, "spearman"]
        mt.append(row)
    mt = pd.DataFrame(mt)
    mt["matching_bin_index"] = mt["matching_bin"].map(order.index)
    mt["best_bin_index"] = mt["best_bin"].map(order.index)
    S.write_csv(mt, "b6_conditioning_profile_matched.csv")


if __name__ == "__main__":
    main()
