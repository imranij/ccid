"""The chemical acceptability check (chem-pass) on hand-checked formulas.

Chem-pass: a charge-balanced assignment exists under the project oxidation-state table, no
cation in that assignment is open-shell d or f, and no Ti3+ or Sn2+ is forced
(a7_chem_sanity.annotate). The helpers of b1_common, b2_common and b6_common must give the
same answer. Reads nothing from results/ and writes nothing.
"""
from __future__ import annotations

import pandas as pd
import pytest

CASES = {
    # formula: (chem-pass, reason)
    "CaZrO3": (True, "Ca2+ and Zr4+ are closed-shell"),
    "SrTiO3": (True, "Ti4+ is d0"),
    "MgAl2O4": (True, "s- and p-block cations only"),
    "BaSnO3": (True, "Sn4+ balances the charge"),
    "KNbO3": (True, "Nb5+ is d0"),
    "ZnO": (True, "Zn2+ is d10"),
    "CeO2": (True, "Ce4+ is f0"),
    "LaTiO3": (False, "La3+ forces Ti3+"),
    "Ti2O3": (False, "Ti3+ is forced"),
    "SnO": (False, "Sn2+ is forced"),
    "LaFeO3": (False, "Fe3+ is d5, open-shell"),
    "BiFeO3": (False, "Fe3+ is d5, open-shell"),
    "NiO": (False, "Ni2+ is d8, open-shell"),
    "GdAlO3": (False, "Gd3+ is f7, open-shell"),
    "Ce2O3": (False, "Ce3+ is f1, open-shell"),
    "NaO3": (False, "no charge-balanced assignment"),
}


def _chem_pass_a7(formulas):
    import b0_common  # noqa: F401  (puts the a7 folder on sys.path)
    import a7_chem_sanity as CS
    a = CS.annotate(pd.DataFrame({"canonical_formula": list(formulas)}))
    return {f: bool(ok) and r is False and not bool(op)
            for f, ok, r, op in zip(a["canonical_formula"], a["balance_assignable"],
                                    a["requires_Ti3_or_Sn2"], a["has_open_shell"])}


@pytest.mark.parametrize("formula", sorted(CASES))
def test_hand_checked_formula(formula):
    assert _chem_pass_a7([formula])[formula] is CASES[formula][0], CASES[formula][1]


def test_open_shell_and_forced_states_are_reported():
    import a7_chem_sanity as CS
    a = CS.annotate(pd.DataFrame({"canonical_formula": ["LaFeO3", "LaTiO3", "SnO"]})).set_index("canonical_formula")
    assert a.loc["LaFeO3", "open_shell_cations"] == "Fe3+"
    assert bool(a.loc["LaTiO3", "requires_Ti3_or_Sn2"]) and "Ti3+" in a.loc["LaTiO3", "balance_note"]
    assert bool(a.loc["SnO", "requires_Ti3_or_Sn2"]) and not bool(a.loc["SnO", "has_open_shell"])


def test_helpers_agree(monkeypatch, tmp_path):
    """b2_common.chem and b6_common.ann_frame use the same definition. The b6 annotation
    cache is redirected to a temporary file so that the test writes nothing."""
    import b2_common as W
    import b6_common as S
    ref = _chem_pass_a7(CASES)
    assert ref == {f: v[0] for f, v in CASES.items()}
    w = W.chem(list(CASES))["chem_pass"]
    assert {f: bool(w[f]) for f in CASES} == ref
    monkeypatch.setattr(S, "_ANN", {})
    monkeypatch.setattr(S, "_ANN_PATH", tmp_path / "key_annot.pkl")
    s = S.ann_frame(list(CASES))["chem_pass"]
    assert {f: bool(s[f]) for f in CASES} == ref
