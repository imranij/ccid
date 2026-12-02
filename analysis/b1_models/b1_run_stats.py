"""b1_run_stats.py -- per-run counts for every b1 draws file (validity, distinct valid,
distinct development-split / known / novel, selectivity, distinct novel chem-pass, memorisation
shares) and a summary of the conditioning sweep.

Arms: D, Dmasked, Dseed0 (long schedule, 1,130 epochs, primary), Dshort, Dshortmasked,
Dshortseed0 (150-epoch schedule, sensitivity), Dfull, Dfullmasked (CVAE-full).
Memorisation columns: share_valid_in_train / share_valid_in_dev are shares of all valid
proposal rows of the run (not distinct formulas) whose formula_key is in the train /
development split of T_ox; distinct_train is the number of distinct train formulas reproduced.
Outputs: results/b1_draws_run_stats.csv, results/b1_condsweep_<ARM>_summary.csv for the arms
given with --sweep-arms (default D only, so the Dshort summary is not rewritten).
Usage: python b1_run_stats.py [--sweep-arms D [Dshort]]
"""
from __future__ import annotations
import argparse
import numpy as np
import pandas as pd
import b1_common as M

ARMS = ["D", "Dmasked", "Dseed0", "Dshort", "Dshortmasked", "Dshortseed0", "Dfull", "Dfullmasked"]
SCHED = {"D": "long", "Dmasked": "long", "Dseed0": "long", "Dshort": "short",
         "Dshortmasked": "short", "Dshortseed0": "short", "Dfull": "full-table", "Dfullmasked": "full-table"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sweep-arms", nargs="*", default=["D"])
    a = ap.parse_args()
    TR, DEV, TE = M.B.split_keys("train"), M.B.split_keys("development"), M.B.split_keys("test")
    rows = []
    for arm in ARMS:
        for top in (4, 3):
            p = M.RESULTS / f"b1_draws_{arm}_top{top}.csv"
            if not p.exists():
                continue
            d = pd.read_csv(p, keep_default_na=False)
            d["valid"] = d["valid"].astype(str) == "True"
            for r, g in d.groupby("run"):
                s = M.run_stats(g)
                v = g.loc[g["valid"], "key"]
                ks = set(v)
                s.update(arm=arm, schedule=SCHED[arm], top_cations=top, run=int(r),
                         train_seed=int(g["train_seed"].iloc[0]),
                         gen_seed=int(g["gen_seed"].iloc[0]), n=len(g),
                         distinct_known=len(ks) - s["distinct_novel"],
                         distinct_dev=len(ks & DEV), distinct_train=len(ks & TR),
                         distinct_test=len(ks & TE),
                         share_valid_in_train=float(v.isin(TR).mean()) if len(v) else np.nan,
                         share_valid_in_dev=float(v.isin(DEV).mean()) if len(v) else np.nan,
                         share_distinct_in_train=len(ks & TR) / len(ks) if ks else np.nan)
                rows.append(s)
    cols = ["arm", "schedule", "top_cations", "run", "train_seed", "gen_seed", "n", "validity",
            "n_valid", "distinct_valid", "distinct_dev", "distinct_train", "distinct_test",
            "distinct_known", "distinct_novel", "distinct_chem_pass", "selectivity",
            "novel_chem_pass", "share_valid_in_train", "share_valid_in_dev",
            "share_distinct_in_train"]
    out = pd.DataFrame(rows)[cols]
    out.to_csv(M.RESULTS / "b1_draws_run_stats.csv", index=False)
    pd.set_option("display.width", 250)
    print(out.to_string())
    print(out.groupby(["arm", "top_cations"], sort=False)[
        ["validity", "distinct_valid", "selectivity", "novel_chem_pass", "share_valid_in_train"]
    ].agg(["mean", "std"]).to_string())

    t = M.B.load_T_ox()
    ug = dict(zip(t["key"], t["u_g"]))
    for arm in a.sweep_arms:
        p = M.RESULTS / f"b1_condsweep_{arm}_top4.csv"
        if not p.exists():
            continue
        d = pd.read_csv(p, keep_default_na=False)
        d["valid"] = d["valid"].astype(str) == "True"
        rows = []
        for (s, r), g in d.groupby(["train_seed", "req_u_g"]):
            st = M.run_stats(g)
            v = g[g["valid"]]
            known_ug = [ug[k] for k in v["key"] if k in ug]
            st.update(train_seed=s, req_u_g=r, n=len(g),
                      valid_in_T_ox=len(known_ug),
                      mean_u_g_of_valid_in_T_ox=float(np.mean(known_ug)) if known_ug else np.nan)
            rows.append(st)
        cs = pd.DataFrame(rows)
        cs.to_csv(M.RESULTS / f"b1_condsweep_{arm}_summary.csv", index=False)
        print(arm)
        print(cs.groupby("req_u_g")[["validity", "distinct_valid", "selectivity",
                                      "valid_in_T_ox", "mean_u_g_of_valid_in_T_ox"]].mean().to_string())


if __name__ == "__main__":
    main()
