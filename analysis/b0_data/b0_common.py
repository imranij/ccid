"""b0_common.py -- shared definitions for the b-series analyses.

Provides the repository root, the reduced formula key used to match formulas across
tables and generated candidates, and loaders for the oxide table T_ox and the known set.

Reads results/b0_T_ox.csv and results/b0_known_formulas.csv (written by b0_build_tables.py)
when the loaders are called. Writes nothing.
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys
from functools import reduce
from math import gcd

_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
ROOT = _pl.Path(_CCID_ROOT)
RESULTS = ROOT / "results"
for _p in ("dgx/code", "analysis/a2_generative", "analysis/a3_novelty", "analysis/a7_quality",
           "analysis/a8_retrain", "analysis/a9_fourarm", "analysis/b0_data"):
    _q = str(ROOT / _p)
    if _q not in sys.path:
        sys.path.insert(0, _q)

import pandas as pd  # noqa: E402
from composition_cvae_common import parse_formula, canonical_formula  # noqa: E402

OTHER_ANIONS = {"N", "F", "S", "Cl", "Br", "I", "Se", "Te", "H"}
N_PROPOSALS = 20000
RUN_SEEDS = [0, 1, 2, 3, 4]


def formula_key(formula: str) -> str:
    """Canonical formula of the GCD-reduced integer composition (alphabetical elements).
    Generated candidates are already reduced by the filter; table formulas are reduced here
    so that, for example, Ba2Ti2O6 and BaTiO3 share one key."""
    counts = parse_formula(str(formula))
    ints = {e: int(round(v)) for e, v in counts.items()}
    if any(abs(v - ints[e]) > 1e-8 for e, v in counts.items()) or not ints:
        return canonical_formula(counts)
    g = reduce(gcd, ints.values())
    return canonical_formula({e: v // g for e, v in ints.items()})


def load_T_ox() -> pd.DataFrame:
    return pd.read_csv(RESULTS / "b0_T_ox.csv")


def known_keys() -> set[str]:
    """Reduced keys of every formula in the full table (novelty reference)."""
    return set(pd.read_csv(RESULTS / "b0_known_formulas.csv")["key"].astype(str))


def split_keys(split: str) -> set[str]:
    t = load_T_ox()
    if split == "development":
        return set(t.loc[t["split"].isin(["train", "val"]), "key"])
    return set(t.loc[t["split"] == split, "key"])
