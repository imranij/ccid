"""Invariants of the oxide table and its formula-level split.

Reads results/b0_T_ox.csv, results/b0_known_formulas.csv and results/b0_summary.json.
Writes nothing.
"""
from __future__ import annotations

import json

import pandas as pd

COLUMNS = ["key", "formula", "sources", "n_cations", "u_g", "e_hull_wolverton", "low_hull",
           "wide_gap", "family_key", "split", "split_family"]


def test_columns(t_ox):
    assert set(COLUMNS) <= set(t_ox.columns)


def test_size_and_unique_keys(t_ox):
    assert len(t_ox) == 3809
    assert t_ox["key"].is_unique


def test_split_sizes(t_ox):
    assert t_ox["split"].value_counts().to_dict() == {"train": 2666, "val": 380, "test": 763}
    assert t_ox["split_family"].value_counts().to_dict() == {"train": 2713, "val": 365, "test": 731}


def test_no_key_in_two_splits(t_ox, b0):
    tr, va, te = (set(t_ox.loc[t_ox["split"] == s, "key"]) for s in ("train", "val", "test"))
    assert not (tr & va) and not (tr & te) and not (va & te)
    assert b0.split_keys("development") == tr | va
    assert b0.split_keys("test") == te


def test_family_split_keeps_families_together(t_ox):
    per_family = t_ox.groupby("family_key")["split_family"].nunique()
    assert (per_family == 1).all()


def test_only_anion_is_oxygen(t_ox, b0):
    from composition_cvae_common import parse_formula
    for k in t_ox["key"]:
        els = set(parse_formula(k))
        assert "O" in els and not (els & b0.OTHER_ANIONS)


def test_cation_counts_and_targets(t_ox):
    assert t_ox["n_cations"].value_counts().sort_index().to_dict() == {1: 68, 2: 2525, 3: 197, 4: 1019}
    assert t_ox["u_g"].between(0, 1).all()
    test = t_ox[t_ox["split"] == "test"]
    wide = test["u_g"] >= 0.5
    assert int(wide.sum()) == 179 and (test["wide_gap"].astype(bool) == wide).all()
    assert int(test["low_hull"].astype(bool).sum()) == 90
    low = t_ox["low_hull"].astype(bool)
    assert (t_ox.loc[low, "e_hull_wolverton"] <= 0.05).all()


def test_oxide_formulas_are_known(t_ox, b0):
    assert set(t_ox["key"]) <= b0.known_keys()


def test_summary_matches_table(t_ox, results):
    s = json.loads((results / "b0_summary.json").read_text())
    assert s["T_ox_formulas"] == len(t_ox)
    assert s["T_ox_split"] == t_ox["split"].value_counts().to_dict()
    assert s["test_wide_gap"] == 179 and s["test_low_hull"] == 90
    k = pd.read_csv(results / "b0_known_formulas.csv", keep_default_na=False)
    assert s["T_full_distinct_formulas"] == len(k) == 12150
