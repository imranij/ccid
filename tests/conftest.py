"""Shared set-up for the test suite.

The repository root is taken from the environment variable CCID_ROOT when it is set,
otherwise from the location of this file. The analysis folders that the tests import from
are put on sys.path, and every numerical library is limited to one thread.

Run from the repository root with

    python -m pytest tests

The tests read files in results/ and, where stated, the source datasets. They write nothing
to the repository.
"""
from __future__ import annotations

import os
import pathlib
import sys

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

ROOT = pathlib.Path(os.environ.get("CCID_ROOT") or pathlib.Path(__file__).resolve().parents[1])
os.environ["CCID_ROOT"] = str(ROOT)
RESULTS = ROOT / "results"

for _p in ("analysis/b0_data", "analysis/b2_baselines", "analysis/b6_stats"):
    _q = str(ROOT / _p)
    if _q not in sys.path:
        sys.path.insert(0, _q)

import pytest  # noqa: E402


@pytest.fixture(scope="session")
def root() -> pathlib.Path:
    return ROOT


@pytest.fixture(scope="session")
def results() -> pathlib.Path:
    return RESULTS


@pytest.fixture(scope="session")
def b0():
    import b0_common
    return b0_common


@pytest.fixture(scope="session")
def t_ox(b0):
    return b0.load_T_ox()
