"""Schema of every proposal file results/b<k>_draws_<ARM>_top<K>.csv that is present.

Every file has 5 runs of 20,000 proposals, the columns run, key, valid and status, a boolean
valid column, and keys that are either empty or a reduced formula key (formula_key(key) ==
key). Valid rows carry a key and the filter's acceptance status. Ion-substitution files also
carry the parent; learned-model files also carry the training and generation seeds.
Reads the draws files; writes nothing.
"""
from __future__ import annotations

import pathlib
import re

import pandas as pd
import pytest

from conftest import RESULTS

FILES = sorted(p for p in RESULTS.glob("b[0-9]_draws_*_top[34].csv"))
VALID_STATUS = "charge-balanced oxide candidate"
STATUSES = {VALID_STATUS, "risk elements present", "no charge-balanced oxygen count found",
            "no cation selected", "zero composition vector"}


def _arm(p: pathlib.Path) -> str:
    return re.match(r"b\d_draws_(.+)_top[34]\.csv", p.name).group(1)


def test_files_present():
    arms = {_arm(p) for p in FILES}
    assert {"A", "B", "Bgap", "R", "C", "D"} <= arms


@pytest.mark.parametrize("path", FILES, ids=lambda p: p.name)
def test_draws_schema(path, b0):
    d = pd.read_csv(path, keep_default_na=False, dtype={"key": str, "valid": str})
    assert {"run", "key", "valid", "status"} <= set(d.columns)
    arm = _arm(path)
    if arm.startswith("C"):
        assert "parent" in d.columns
    if arm.startswith("D"):
        assert {"train_seed", "gen_seed"} <= set(d.columns)
    assert d["run"].value_counts().sort_index().to_dict() == {r: 20000 for r in range(5)}
    assert set(d["valid"]) <= {"True", "False"}
    valid = d["valid"] == "True"
    assert set(d["status"]) <= STATUSES
    assert (d.loc[valid, "status"] == VALID_STATUS).all()
    assert (d.loc[~valid, "status"] != VALID_STATUS).all()
    assert (d.loc[valid, "key"] != "").all()
    keys = set(d["key"]) - {""}
    bad = [k for k in keys if b0.formula_key(k) != k]
    assert not bad, bad[:5]
