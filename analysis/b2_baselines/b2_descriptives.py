"""b2_descriptives.py -- per-arm, per-setting, per-run descriptive table for the
model-free arms (A, B, Bgap, R) and arm C (thresholds 1e-3, 1e-2, 1e-4).

Per run: proposals, valid count, validity, distinct valid, novel (key not in
b0_known_formulas), unseen (key not in the development split), families
(a9_common.family_id), chem-pass share and novel chem-pass count (a7 annotate),
open-shell share, cation-count distribution of distinct valid formulas (1/2/3/4),
share of distinct valid formulas that are binary oxides (one cation).
Also a consistency check of b2_filter.reachable_space: every distinct valid output of
every draws file must lie in the enumerated space of its setting, and the coverage of
the one- and two-cation part of the space by the pooled arm-A draws.

Outputs: results/b2_arm_descriptives.csv, results/b2_arm_descriptives_summary.csv,
results/b2_reachable_check.json
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
import b2_common as W  # noqa: E402
import b2_filter as F  # noqa: E402

import time  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

R = W.RESULTS
FILES = [(a, "", K) for a in ("A", "B", "Bgap", "R", "C") for K in (4, 3)] + \
        [("C", "_thr1e-2", 4), ("C", "_thr1e-4", 4)]
COLS = ["n_proposals", "valid_count", "validity", "distinct_valid", "novel_count",
        "unseen_count", "families", "chem_pass_share", "open_shell_share", "novel_chem_pass",
        "n_cat1", "n_cat2", "n_cat3", "n_cat4", "binary_share"]


def load(path):
    d = pd.read_csv(path, keep_default_na=False)
    d["valid"] = d["valid"].astype(str) == "True"
    return d


def main():
    t0 = time.time()
    rows, check = [], {}
    for arm, tag, K in FILES:
        d = load(R / f"b2_draws_{arm}{tag}_top{K}.csv")
        label = arm + tag.replace("_thr", "_thr")
        for run, g in d.groupby("run"):
            m = W.run_metrics(g)
            rows.append(dict(arm=label, top_cations=K, run=int(run), **m))
        uk = set(d.loc[d["valid"], "key"])
        bad = [k for k in uk if not F.is_reachable(k, top_cations=K)]
        check[f"{label}_top{K}"] = dict(pooled_distinct_valid=len(uk), n_outside_space=len(bad),
                                         examples_outside=sorted(bad)[:10])
        print(label, K, len(uk), len(bad), f"{time.time()-t0:.0f}s", flush=True)
    out = pd.DataFrame(rows)
    out.to_csv(R / "b2_arm_descriptives.csv", index=False)
    summ = out.groupby(["arm", "top_cations"])[COLS].agg(["mean", "std"])
    summ.columns = [f"{a}_{b}" for a, b in summ.columns]
    summ.reset_index().to_csv(R / "b2_arm_descriptives_summary.csv", index=False)

    # coverage of the 1- and 2-cation part of the primary space by pooled arm A (top-4)
    import itertools
    from composition_cvae_common import COMMON_CERAMIC_ELEMENTS
    wl = sorted(COMMON_CERAMIC_ELEMENTS - {"O"})
    space12 = set()
    for n in (1, 2):
        for els in itertools.combinations(wl, n):
            for cv in F._reachable_count_vectors(n, 4):
                for o in range(1, 13):
                    cnt = dict(zip(els, cv)); cnt["O"] = o
                    if F._balance(tuple(cnt.items()), "project"):
                        space12.add(W.B.formula_key("".join(f"{e}{v}" for e, v in cnt.items())))
    a = load(R / "b2_draws_A_top4.csv")
    seen12 = {k for k in set(a.loc[a["valid"], "key"]) if W.n_cations_key(k) <= 2}
    check["space_1_2_cations_primary"] = dict(
        enumerated=len(space12), observed_in_pooled_A_top4=len(seen12),
        observed_not_enumerated=len(seen12 - space12),
        enumerated_not_observed=len(space12 - seen12))
    # which T_ox formulas lie inside the filter's output space (upper bound on what any arm
    # can rediscover through this filter)
    t = W.B.load_T_ox()
    for K in (4, 3):
        t[f"reachable_top{K}"] = [F.is_reachable(k, top_cations=K) for k in t["key"]]
    # lower-bound check: the formula's own fraction vector decodes back to the formula
    from generate_composition_candidates import composition_vector
    voc = list(W.vocab())
    vec = np.vstack([composition_vector(f, voc) for f in t["formula"]])
    for K in (4, 3):
        o = F.apply_filter(vec, voc, top_cations=K)
        t[f"self_decodes_top{K}"] = (o["valid"].values & (o["key"].values == t["key"].values))
        assert not (t[f"self_decodes_top{K}"] & ~t[f"reachable_top{K}"]).any(), \
            "a self-decoding formula lies outside the enumerated space"
    tox = {}
    sets = {"development": t["split"].isin(["train", "val"]), "test": t["split"] == "test",
            "test_wide_gap": (t["split"] == "test") & (t["u_g"] >= 0.5),
            "test_low_hull": (t["split"] == "test") & (t["low_hull"].astype(str) == "True")}
    for name, msk in sets.items():
        g = t[msk]
        tox[name] = dict(n=int(len(g)), **{
            f"reachable_top{K}": int(g[f"reachable_top{K}"].sum()) for K in (4, 3)}, **{
            f"self_decodes_top{K}": int(g[f"self_decodes_top{K}"].sum()) for K in (4, 3)},
            by_n_cations={int(n): dict(n=int(len(h)), reachable_top4=int(h["reachable_top4"].sum()),
                                       reachable_top3=int(h["reachable_top3"].sum()))
                          for n, h in g.groupby("n_cations")})
    check["T_ox_in_reachable_space"] = tox
    W.save_json(check, R / "b2_reachable_check.json")
    print(tox)
    print(check["space_1_2_cations_primary"])
    print(summ[[c for c in summ.columns if c.endswith("_mean")]].round(3).to_string())
    print(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
