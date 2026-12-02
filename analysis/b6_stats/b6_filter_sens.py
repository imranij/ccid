"""b6_filter_sens.py -- filter sensitivity for every arm with saved decoded vectors.

Applies the one-factor-at-a-time grid of results/b2_filter_sensitivity.csv (reference,
top_cations 2/3, max_count 3/6, oxygen 1-8/1-16, whitelist off, pymatgen oxidation
table) through b2_filter.apply_filter to the decoded vectors of all five runs of A, B,
Bgap, R, C (b2_decoded_*), and of the learned arms D (when present), Dshort and Dfull
(b1_decoded_*). As in b2, the top_cations 2 and 3 rows re-filter the top-4 proposals.
Chem-pass and novelty keep their fixed definitions under every setting.
The reference setting is checked against the arm's top-4 draws file (key and valid).

Outputs: results/b6_filter_sensitivity_runs.csv (per arm x variant x run),
results/b6_filter_sensitivity.csv (mean and s.d. over runs),
results/b6_filter_sensitivity_order.csv (ordering of arms per variant and metric).
Per-run results are cached in cache/fsens_<arm>_run<r>.pkl, keyed by the size and
modification time of the decoded file; b6_run_all.sh clears the cache unless
B6_KEEP_CACHE=1.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402

import pickle  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import b2_filter as F  # noqa: E402

ARMS = ["A", "B", "Bgap", "R", "C", "D", "Dshort", "Dfull"]
METRICS = ["validity", "distinct_valid", "selectivity", "yield"]


def grid() -> pd.DataFrame:
    g = pd.read_csv(S.RESULTS / "b2_filter_sensitivity.csv")
    g = g[["factor", "setting", "is_reference", "top_cations", "max_count", "o_min", "o_max",
           "whitelist", "ox_table", "reachable_space_total"]].drop_duplicates(["factor", "setting"])
    return g.reset_index(drop=True)


def metrics(df: pd.DataFrame) -> dict:
    v = df[df["valid"]]
    uk = list(dict.fromkeys(v["key"]))
    a = S.ann_frame(uk) if uk else None
    kn = S.known()
    return dict(n_proposals=len(df), validity=float(df["valid"].mean()), distinct_valid=len(uk),
                novel=int(sum(k not in kn for k in uk)),
                selectivity=float(a["chem_pass"].mean()) if uk else np.nan,
                **{"yield": int(sum(a.loc[k, "chem_pass"] and k not in kn for k in uk)) if uk else 0})


def run_arm(arm: str, run: int, G: pd.DataFrame, voc: list[str], draws: pd.DataFrame | None):
    src = S.ARMS[arm]["decoded"].format(run=run)
    st = _pl.Path(src).stat()
    tag = (st.st_size, st.st_mtime)
    cp = S.CACHE / f"fsens_{arm}_run{run}.pkl"
    if cp.exists():
        c = pickle.load(open(cp, "rb"))
        if c["tag"] == tag:
            return c["rows"], c["check"]
    X = S.load_decoded(arm, run)
    rows, check = [], None
    for _, p in G.iterrows():
        params = dict(top_cations=int(p["top_cations"]), max_count=int(p["max_count"]),
                      o_min=int(p["o_min"]), o_max=int(p["o_max"]),
                      whitelist=bool(p["whitelist"]), ox_table=str(p["ox_table"]))
        out = F.apply_filter(X, voc, **params)
        m = metrics(out)
        rows.append(dict(arm=arm, run=run, factor=p["factor"], setting=str(p["setting"]),
                         **params, reachable_space_total=int(p["reachable_space_total"]), **m))
        if bool(p["is_reference"]) and draws is not None:
            g = draws[draws["run"] == run].reset_index(drop=True)
            check = dict(arm=arm, run=run, n=len(g),
                         key_mismatch=int((g["key"].values != out["key"].values).sum()),
                         valid_mismatch=int((g["valid"].values != out["valid"].values).sum()))
    pickle.dump(dict(tag=tag, rows=rows, check=check), open(cp, "wb"))
    # b2_filter._balance is an unbounded lru_cache; across 9 settings x 40 runs it grew to
    # several GB (out-of-memory kill), so it is emptied after every run
    F._balance.cache_clear()
    del X
    import gc
    gc.collect()
    return rows, check


def main():
    t0 = time.time()
    G = grid()
    rows, checks = [], []
    for arm in ARMS:
        if not S.available(arm, 4):
            S.log(f"filter sensitivity: skip {arm} (draws absent)")
            continue
        if not _pl.Path(S.ARMS[arm]["decoded"].format(run=0)).exists():
            S.log(f"filter sensitivity: skip {arm} (decoded vectors absent)")
            continue
        voc = S.load_vocab(arm)
        draws = S.load_draws(arm, 4)
        for run in S.RUNS:
            r, c = run_arm(arm, run, G, voc, draws)
            rows += r
            if c:
                checks.append(c)
            S.save_ann()
            S.log(f"filter sensitivity {arm} run {run} ({time.time() - t0:.0f}s)")
    runs = pd.DataFrame(rows)
    runs.insert(1, "label", runs["arm"].map(S.label))
    S.write_csv(runs, "b6_filter_sensitivity_runs.csv")
    keys = ["arm", "label", "factor", "setting", "top_cations", "max_count", "o_min", "o_max",
            "whitelist", "ox_table", "reachable_space_total"]
    g = runs.groupby(keys, sort=False)[METRICS + ["novel"]]
    summ = g.mean().add_suffix("_mean").join(g.std().add_suffix("_sd"))
    summ["n_runs"] = g.size()
    summ = summ.reset_index()
    S.write_csv(summ, "b6_filter_sensitivity.csv")
    chk = pd.DataFrame(checks)
    S.write_csv(chk, "b6_filter_sensitivity_check.csv")
    order = []
    ref = summ[summ["factor"] == "reference"]
    for (fac, sett), h in summ.groupby(["factor", "setting"], sort=False):
        for m in METRICS:
            o = h.sort_values(f"{m}_mean", ascending=False)["arm"].tolist()
            ro = ref.sort_values(f"{m}_mean", ascending=False)["arm"].tolist()
            ro = [a for a in ro if a in o]
            changed = [f"{a}>{b}" for i, a in enumerate(o) for b in o[i + 1:]
                       if ro.index(a) > ro.index(b)]
            order.append(dict(factor=fac, setting=sett, metric=m, order=" > ".join(o),
                              reference_order=" > ".join(ro), same_as_reference=o == ro,
                              swapped_pairs=";".join(changed)))
    S.write_csv(pd.DataFrame(order), "b6_filter_sensitivity_order.csv")
    S.log(f"done {time.time() - t0:.0f}s")


if __name__ == "__main__":
    main()
