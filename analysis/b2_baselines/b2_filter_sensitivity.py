"""b2_filter_sensitivity.py -- one-factor-at-a-time sensitivity of the count metrics to
the filter's own parameters, arms A, R and C, run 0 (20,000 proposals each).

Reference setting: top_cations 4, max count 4, oxygen 1-12, whitelist on, project
oxidation table.  One factor is changed at a time:
  top_cations {2, 3, 4};  max count {3, 4, 6};  oxygen range {1-8, 1-12, 1-16};
  whitelist {on, off};  oxidation table {project, pymatgen}.
Input vectors: results/b2_decoded_<ARM>_run0.npy (the top-4 draws; for arms A and R the
top_cations 2 and 3 rows therefore re-filter the same four-cation-capable proposals,
unlike the separate top-3 draws of b2_draws_<ARM>_top3.csv).  Arm C proposals whose
substituted formula has an element outside the vocabulary stay invalid under every
setting, as in b2_arm_c.py.
Chem-pass and novelty use their fixed definitions (a7_chem_sanity.annotate with the
project oxidation table; novel = key not in results/b0_known_formulas.csv) under every
filter setting.
The size of the reachable output space of every setting is computed by
b2_filter.reachable_space.

Outputs: results/b2_filter_sensitivity.csv, results/b2_filter_reachable_space.json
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
REF = dict(F.DEFAULTS)


def settings():
    out = [("reference", "reference", dict(REF))]
    for v in (2, 3):
        out.append(("top_cations", str(v), dict(REF, top_cations=v)))
    for v in (3, 6):
        out.append(("max_count", str(v), dict(REF, max_count=v)))
    for hi in (8, 16):
        out.append(("oxygen_range", f"1-{hi}", dict(REF, o_max=hi)))
    out.append(("whitelist", "off", dict(REF, whitelist=False)))
    out.append(("ox_table", "pymatgen", dict(REF, ox_table="pymatgen")))
    return out


def main():
    t0 = time.time()
    voc = list(W.vocab())
    vecs = {a: np.load(R / f"b2_decoded_{a}_run0.npy") for a in ("A", "R", "C")}
    dc = pd.read_csv(R / "b2_draws_C_top4.csv", keep_default_na=False)
    dc = dc[dc["run"] == 0].sort_values("sample_id")
    nonv_C = (dc["status"] == "element outside 77-element vocabulary").values
    rows = []
    reach = {}
    for factor, label, p in settings():
        for arm, vec in vecs.items():
            df = F.apply_filter(vec, voc, **p)
            if arm == "C":
                df.loc[nonv_C, "valid"] = False
                df.loc[nonv_C, "status"] = "element outside 77-element vocabulary"
            m = W.run_metrics(df)
            rows.append(dict(arm=arm, run=0, factor=factor, setting=label,
                             is_reference=factor == "reference", **p, **m))
            print(factor, label, arm, round(m["validity"], 4), m["distinct_valid"],
                  m["novel_count"], round(m["chem_pass_share"], 3), m["novel_chem_pass"],
                  f"{time.time()-t0:.0f}s", flush=True)
        t1 = time.time()
        rs = F.reachable_space(vocab=voc, **p)
        rs["seconds"] = round(time.time() - t1, 1)
        reach[f"{factor}={label}"] = rs
        print("reachable", factor, label, rs["total"], rs["by_n"], rs["seconds"], "s", flush=True)
    out = pd.DataFrame(rows)
    out["reachable_space_total"] = [reach[f"{f}={s}"]["total"] for f, s in
                                    zip(out["factor"], out["setting"])]
    out.to_csv(R / "b2_filter_sensitivity.csv", index=False)
    W.save_json(reach, R / "b2_filter_reachable_space.json")
    print(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
