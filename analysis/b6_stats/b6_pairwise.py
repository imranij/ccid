"""b6_pairwise.py -- differences between arms with seed-level statistics.

For each metric and setting:
  (a) 95% percentile interval of the difference of arm means from a hierarchical bootstrap
      (2,000 replicates, fixed seeds): resample the 5 runs of each arm with replacement,
      then within each resampled run resample clusters with replacement (families of the
      filter's output formula; parents for ion substitution) and recompute the run metric;
      the arm statistic is the mean of the 5 resampled run metrics. Arms are resampled
      independently (they share no runs).
  (b) exact two-sided run-level permutation test of the difference of means (5 against 5
      runs, all 252 splits; smallest attainable p = 2/252 = 0.0079).
  (c) Holm adjustment of the permutation p-values within each family of comparisons
      (family = metric x setting x comparison type).
Comparison types: 'vs_learned' (each of A, B, Bgap, R, C minus the learned model),
'variant_vs_learned' (learned-model variants minus the learned model), 'vs_random'
(every other arm minus Random).
Input: analysis/b6_stats/cache/clusters_top<K>.pkl (written by b6_runtable.py) and
results/b6_run_table.csv. Output: results/b6_pairwise.csv, results/b6_bootstrap_arm.csv
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402

import pickle  # noqa: E402
import time  # noqa: E402
import zlib  # noqa: E402
from itertools import combinations  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

NB = 2000
SEED = 20261125
TS = S.TARGET_SETS
METRICS = ["validity", "distinct_valid", "selectivity", "yield"] + \
    [f"hits_{t}" for t in TS] + [f"precision_{t}" for t in TS]


def metric_from_sums(X: np.ndarray, cols: list[str]) -> dict:
    c = {n: X[:, i] for i, n in enumerate(cols)}
    with np.errstate(invalid="ignore", divide="ignore"):
        out = {"validity": c["n_valid"] / c["n_prop"], "distinct_valid": c["dv"],
               "selectivity": c["chem"] / c["dv"], "yield": c["yield_"]}
        for t in TS:
            out[f"hits_{t}"] = c[f"hits_{t}"]
            out[f"precision_{t}"] = c[f"hits_{t}"] / c["unseen"]
    return out


def within_run(cl: dict, n: int, rng: np.random.Generator, chunk: int = 200) -> np.ndarray:
    """n within-run cluster resamples; returns [n x ncols] sums."""
    M = cl["M"]
    mc, ns = M.shape[0], cl["n_singletons"]
    U = mc + ns
    out = np.empty((n, M.shape[1]))
    for s in range(0, n, chunk):
        m = min(chunk, n - s)
        k_s = rng.binomial(U, ns / U, size=m) if ns else np.zeros(m, dtype=np.int64)
        W = rng.multinomial(U - k_s, np.full(mc, 1.0 / mc))
        X = W @ M
        X[:, 0] += k_s                    # n_prop of singleton proposals (nothing valid)
        out[s:s + m] = X
    return out


def boot_arm(store: dict, arm: str, K: int) -> dict:
    """Bootstrap distribution (NB replicates) of the arm mean of every metric."""
    runs = sorted(r for (a, r) in store if a == arm)
    rng = np.random.default_rng(SEED + 1000 * K + zlib.crc32(arm.encode()) % 1000)
    pick = rng.integers(0, len(runs), size=(NB, len(runs)))
    cols = store[(arm, runs[0])]["cols"]
    per_slot = {m: np.empty((NB, len(runs))) for m in METRICS}
    for j, r in enumerate(runs):
        where = np.argwhere(pick == j)
        if len(where) == 0:
            continue
        X = within_run(store[(arm, r)], len(where), rng)
        met = metric_from_sums(X, cols)
        for m in METRICS:
            per_slot[m][where[:, 0], where[:, 1]] = met[m]
    with np.errstate(invalid="ignore"):
        return {m: np.nanmean(per_slot[m], axis=1) for m in METRICS}


def perm_p(x: np.ndarray, y: np.ndarray) -> tuple[float, int]:
    z = np.concatenate([x, y])
    n = len(x)
    obs = abs(x.mean() - y.mean())
    cnt = tot = 0
    for idx in combinations(range(len(z)), n):
        msk = np.zeros(len(z), bool); msk[list(idx)] = True
        d = abs(z[msk].mean() - z[~msk].mean())
        cnt += d >= obs - 1e-12
        tot += 1
    return cnt / tot, tot


def holm(p: np.ndarray) -> np.ndarray:
    p = np.asarray(p, float)
    o = np.argsort(p)
    m = len(p)
    adj = np.empty(m)
    run = 0.0
    for i, k in enumerate(o):
        run = max(run, (m - i) * p[k])
        adj[k] = min(1.0, run)
    return adj


def main():
    t0 = time.time()
    rt = pd.read_csv(S.RESULTS / "b6_run_table.csv")
    red = pd.read_csv(S.RESULTS / "b6_rediscovery.csv", keep_default_na=False)
    red = red[red["run"] != "pooled"].copy()
    red["run"] = red["run"].astype(int)
    for c in ("hits", "precision"):
        red[c] = pd.to_numeric(red[c], errors="coerce")
    wide = red.pivot_table(index=["arm", "top_cations", "run"], columns="target_set",
                           values=["hits", "precision"])
    wide.columns = [f"{a}_{b}" for a, b in wide.columns]
    rt = rt.merge(wide.reset_index(), on=["arm", "top_cations", "run"])
    ref = S.reference_arm()
    rows, armrows = [], []
    for K in S.SETTINGS:
        p = S.CACHE / f"clusters_top{K}.pkl"
        store = pickle.load(open(p, "rb"))
        arms = sorted({a for (a, _) in store}, key=lambda a: S.ARMS[a]["order"])
        boots = {}
        for a in arms:
            if S.ARMS[a]["kind"] == "seed_variance":
                continue
            boots[a] = boot_arm(store, a, K)
            obs = rt[(rt["arm"] == a) & (rt["top_cations"] == K)]
            for m in METRICS:
                b = boots[a][m]
                armrows.append(dict(arm=a, top_cations=K, metric=m, mean=obs[m].mean(),
                                    sd_runs=obs[m].std(), boot_lo=np.nanpercentile(b, 2.5),
                                    boot_hi=np.nanpercentile(b, 97.5)))
            S.log(f"top{K} bootstrap {a} ({time.time() - t0:.0f}s)")
        comps = []
        if ref in boots:
            comps += [("vs_learned", a, ref) for a in S.MAIN_BASELINES if a in boots]
            comps += [("variant_vs_learned", a, ref) for a in boots
                      if S.ARMS[a]["kind"] in ("learned", "learned_variant") and a != ref]
        else:
            S.log(f"top{K}: reference arm {ref} absent, no comparisons against the learned model")
        if "A" in boots:
            comps += [("vs_random", a, "A") for a in boots if a != "A"]
        for typ, a, b in comps:
            xa = rt[(rt["arm"] == a) & (rt["top_cations"] == K)].sort_values("run")
            xb = rt[(rt["arm"] == b) & (rt["top_cations"] == K)].sort_values("run")
            for m in METRICS:
                d = boots[a][m] - boots[b][m]
                pv, nperm = perm_p(xa[m].to_numpy(float), xb[m].to_numpy(float))
                rows.append(dict(comparison=typ, top_cations=K, metric=m, arm=a,
                                 reference_arm=b,
                                 reference_is_placeholder=(b == "Dshort" and typ != "vs_random"),
                                 arm_mean=xa[m].mean(), reference_mean=xb[m].mean(),
                                 difference=xa[m].mean() - xb[m].mean(),
                                 ci_lo=np.nanpercentile(d, 2.5), ci_hi=np.nanpercentile(d, 97.5),
                                 n_boot=NB, p_perm=pv, n_permutations=nperm))
    out = pd.DataFrame(rows)
    out["p_holm"] = np.nan
    out["holm_family_size"] = 0
    for _, h in out.groupby(["comparison", "top_cations", "metric"]):
        out.loc[h.index, "p_holm"] = holm(h["p_perm"].to_numpy())
        out.loc[h.index, "holm_family_size"] = len(h)
    S.write_csv(out, "b6_pairwise.csv")
    S.write_csv(pd.DataFrame(armrows), "b6_bootstrap_arm.csv")
    S.log(f"done {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
