"""Tests of b0_common.formula_key, the reduced key used to match formulas everywhere.

Reads results/b0_T_ox.csv and results/b0_known_formulas.csv; when the three source datasets
are present under shared_datasets/matminer/, also the full table built by
composition_cvae_common.load_material_table.
"""
from __future__ import annotations

import pytest


@pytest.mark.parametrize("formula, key", [
    ("BaTiO3", "BaO3Ti"),
    ("Ba2Ti2O6", "BaO3Ti"),        # common factor 2 removed
    ("Sr4Ti4O12", "O3SrTi"),       # common factor 4 removed
    ("La4Ti4O14", "La2O7Ti2"),     # factor 2 removed, the remaining counts kept
    ("Ca2Nb2O7", "Ca2Nb2O7"),      # already reduced
    ("La2O3", "La2O3"),
    ("RuRuO3", "O3Ru2"),           # a repeated element is summed before reduction
])
def test_gcd_reduction(b0, formula, key):
    assert b0.formula_key(formula) == key


def test_element_order_does_not_matter(b0):
    variants = ["SrTiO3", "TiSrO3", "O3TiSr", "Sr2Ti2O6", "O6Ti2Sr2"]
    assert {b0.formula_key(v) for v in variants} == {"O3SrTi"}


def test_elements_are_alphabetical(b0):
    import re
    for f in ["ZrCaO3", "YAlO3", "KNbO3", "LaLiScTaO6", "MgAl2O4"]:
        els = re.findall(r"[A-Z][a-z]?", b0.formula_key(f))
        assert els == sorted(els)


def test_key_is_idempotent(b0, t_ox):
    for k in t_ox["key"].head(500):
        assert b0.formula_key(k) == k


def test_oxide_table_keys_match_formulas(b0, t_ox):
    keys = t_ox["formula"].map(b0.formula_key)
    assert (keys == t_ox["key"]).all()


def test_known_formulas_are_keys(b0, results):
    import pandas as pd
    k = pd.read_csv(results / "b0_known_formulas.csv", keep_default_na=False)["key"]
    assert k.is_unique
    sample = k.sample(2000, random_state=0) if len(k) > 2000 else k
    assert all(b0.formula_key(x) == x for x in sample)


def test_full_table_formulas_map_to_known_keys(b0, root):
    """Every formula of the full table maps to a key in results/b0_known_formulas.csv, and
    formulas written with a repeated element symbol (for example BiBiON2) collapse to the key
    of the summed composition. No full-table formula carries a common factor, so the GCD step
    of formula_key matters only for formulas from other sources."""
    shared = root / "shared_datasets" / "matminer"
    need = ["castelli_perovskites.json.gz", "wolverton_oxides.json.gz", "double_perovskites_gap.json.gz"]
    if not all((shared / n).exists() for n in need):
        pytest.skip("source datasets not present")
    import re
    from math import gcd
    from functools import reduce
    from composition_cvae_common import load_material_table, parse_formula, canonical_formula
    t = load_material_table(root, include_double=True)
    assert len(t) == 25148
    keys = t["formula"].map(b0.formula_key)
    assert set(keys) == b0.known_keys()
    n_repeated = 0
    for f, k in zip(t["formula"], keys):
        c = parse_formula(f)
        if len(c) < len(re.findall(r"[A-Z][a-z]?", f)):
            n_repeated += 1
        assert k == canonical_formula(c)
        assert reduce(gcd, [int(round(v)) for v in c.values()]) == 1
    assert n_repeated > 0
