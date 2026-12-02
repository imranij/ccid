"""The statistics outputs of analysis/b6_stats.

1. results/b6_arm_summary.csv is reproduced from results/b6_run_table.csv by the same
   aggregation as b6_runtable.py (mean, s.d. with ddof 1, minimum and maximum over runs).
2. The invariants in analysis/b6_stats/test_b6.py (which can also be run on its own with
   `python analysis/b6_stats/test_b6.py`) all hold.
Reads results/b6_*.csv and results/b6_*.json; writes nothing.
"""
from __future__ import annotations

import importlib.util

import numpy as np
import pandas as pd
import pytest

KEYS = ["arm", "label", "kind", "top_cations"]


def test_arm_summary_reproduces_from_run_table(results):
    rt = pd.read_csv(results / "b6_run_table.csv")
    summ = pd.read_csv(results / "b6_arm_summary.csv")
    num = [c for c in rt.columns if c not in KEYS + ["run"]]
    g = rt.groupby(KEYS, sort=False)[num]
    new = pd.concat({s: g.agg(s) for s in ("mean", "std", "min", "max")}, axis=1)
    new.columns = [f"{c}_{s}" for s, c in new.columns]
    new = new.reset_index()
    new.insert(4, "n_runs", g.size().values)
    assert list(new.columns) == list(summ.columns)
    assert len(new) == len(summ)
    for c in KEYS:
        assert list(new[c].astype(str)) == list(summ[c].astype(str)), c
    assert (summ["n_runs"] == 5).all()
    for c in new.columns[4:]:
        a, b = new[c].to_numpy(float), summ[c].to_numpy(float)
        assert np.allclose(a, b, rtol=1e-12, atol=1e-12, equal_nan=True), c


def test_b6_invariants(root):
    path = root / "analysis" / "b6_stats" / "test_b6.py"
    if not path.exists():
        pytest.skip("test_b6.py not present")
    spec = importlib.util.spec_from_file_location("test_b6_module", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.main()
    assert mod.n_checks > 700
