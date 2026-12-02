"""b9_memorisation_pooled.py -- training formulas reproduced by the learned models, pooled
over the five runs (the per-run values are in results/b1_draws_run_stats.csv).

Writes results/b9_memorisation_pooled.csv with columns
  arm, top_cations, pooled_distinct_valid, pooled_distinct_train, pooled_distinct_dev,
  pooled_distinct_test, n_train_formulas
Run single-threaded:  OMP_NUM_THREADS=1 python analysis/b9_writing/b9_memorisation_pooled.py
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
import b0_common as B  # noqa: E402
import pandas as pd  # noqa: E402

tox = B.load_T_ox()
split = dict(zip(tox["key"], tox["split"]))
rows = []
for arm in ("D", "Dshort", "Dmasked", "Dshortmasked"):
    for k in (4, 3):
        d = pd.read_csv(B.RESULTS / f"b1_draws_{arm}_top{k}.csv", keep_default_na=False)
        keys = set(d.loc[d.valid.astype(str).str.lower().eq("true"), "key"])
        s = [split.get(x) for x in keys]
        rows.append(dict(arm=arm, top_cations=k, pooled_distinct_valid=len(keys),
                         pooled_distinct_train=s.count("train"),
                         pooled_distinct_dev=s.count("train") + s.count("val"),
                         pooled_distinct_test=s.count("test"),
                         n_train_formulas=int((tox["split"] == "train").sum())))
out = pd.DataFrame(rows)
out.to_csv(B.RESULTS / "b9_memorisation_pooled.csv", index=False)
print(out.to_string())
