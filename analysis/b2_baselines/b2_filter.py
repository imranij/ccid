"""b2_filter.py -- parametrised re-implementation of the project filter
(composition_cvae_common.decode_composition_vector) for sensitivity analysis.

At default parameters it is a line-by-line port of decode_composition_vector with
top_cations = 4 (the primary setting of the b-series); agreement with
a2_common.decode_batch is checked by b2_filter_verify.py.

Parameters
  top_cations      number of largest-fraction cations kept (default 4)
  max_count        maximum integer count per cation before GCD reduction (default 4)
  o_min, o_max     admissible oxygen counts, inclusive (default 1-12)
  whitelist        True: 41-element COMMON_CERAMIC_ELEMENTS whitelist and the high-risk
                   list (default); False: every element of the vocabulary allowed
  ox_table         "project": composition_cvae_common.OXIDATION_STATES (default);
                   "pymatgen": pymatgen Element.common_oxidation_states, positive states
                   only, restricted to the elements of the project table (O: -2)

Public functions
  decode_vector(vec, vocab, **params) -> dict          (same keys as the project filter)
  apply_filter(vectors, vocab, **params) -> DataFrame  (sample_id, formula,
               canonical_formula, key, status, valid, charge_balanced, n_cations)
  reachable_space(**params) -> dict                    size of the filter's output space

Reads no file (the oxidation tables come from composition_cvae_common and, for
ox_table='pymatgen', from pymatgen). Writes nothing.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
import b0_common as B  # noqa: E402

import math  # noqa: E402
from functools import lru_cache  # noqa: E402
from itertools import combinations, product  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from composition_cvae_common import (  # noqa: E402
    COMMON_CERAMIC_ELEMENTS, HIGH_RISK_ELEMENTS, NOBLE_GASES, OXIDATION_STATES,
    canonical_formula, formula_from_counts)

DEFAULTS = dict(top_cations=4, max_count=4, o_min=1, o_max=12, whitelist=True,
                ox_table="project")


@lru_cache(maxsize=None)
def oxidation_table(name: str) -> dict:
    if name == "project":
        return {e: tuple(v) for e, v in OXIDATION_STATES.items()}
    if name == "pymatgen":
        from pymatgen.core import Element
        out = {}
        for e in OXIDATION_STATES:
            if e == "O":
                out[e] = (-2,)
                continue
            st = tuple(s for s in Element(e).common_oxidation_states if s > 0)
            if st:
                out[e] = st
        return out
    raise ValueError(name)


@lru_cache(maxsize=None)
def _balance(items: tuple, ox_table: str) -> bool:
    """charge_balance_possible with a selectable oxidation table; items = ((el, n), ...)."""
    table = oxidation_table(ox_table)
    states = []
    for el, _ in items:
        if el not in table:
            return False
        states.append(table[el])
    for combo in product(*states):
        if sum(n * s for (_, n), s in zip(items, combo)) == 0:
            return True
    return False


def decode_vector(vector, element_vocab, top_cations=4, max_count=4, o_min=1, o_max=12,
                  whitelist=True, ox_table="project") -> dict:
    arr = np.asarray(vector, dtype=np.float64)
    arr = np.clip(arr, 0.0, None)
    if arr.sum() <= 0:
        return {"valid": False, "reason": "zero composition vector"}
    arr = arr / arr.sum()
    if "O" not in element_vocab:
        return {"valid": False, "reason": "oxygen not in vocabulary"}
    o_idx = element_vocab.index("O")
    cation_candidates = [(element, arr[idx]) for idx, element in enumerate(element_vocab)
                         if element != "O" and element not in NOBLE_GASES]
    cation_candidates.sort(key=lambda item: item[1], reverse=True)
    cations = [element for element, frac in cation_candidates[:top_cations] if frac > 0.01]
    if not cations:
        return {"valid": False, "reason": "no cation selected"}
    cation_fracs = np.array([arr[element_vocab.index(element)] for element in cations])
    cation_fracs = cation_fracs / max(cation_fracs.sum(), 1e-12)
    raw_counts = np.maximum(1, np.rint(cation_fracs * max_count).astype(int))
    g = int(raw_counts[0])
    for value in raw_counts[1:]:
        g = math.gcd(g, int(value))
    raw_counts = raw_counts // max(g, 1)
    cation_counts = {element: int(count) for element, count in zip(cations, raw_counts)}
    best_counts, best_distance = None, float("inf")
    decoded_o_frac = float(arr[o_idx])
    for oxygen_count in range(o_min, o_max + 1):
        counts = dict(cation_counts)
        counts["O"] = oxygen_count
        total = sum(counts.values())
        oxygen_frac = oxygen_count / total
        if _balance(tuple(counts.items()), ox_table):
            distance = abs(oxygen_frac - decoded_o_frac)
            if distance < best_distance:
                best_distance, best_counts = distance, counts
    if best_counts is None:
        counts = dict(cation_counts)
        counts["O"] = max(1, int(round(decoded_o_frac * (sum(cation_counts.values()) + 3))))
        return {"valid": False, "formula": formula_from_counts(counts),
                "canonical_formula": canonical_formula({k: float(v) for k, v in counts.items()}),
                "reason": "no charge-balanced oxygen count found",
                "elements": " ".join(counts), "oxygen_fraction": decoded_o_frac}
    elements = set(best_counts)
    if whitelist:
        bad = (elements & HIGH_RISK_ELEMENTS) | (elements - COMMON_CERAMIC_ELEMENTS)
    else:
        bad = set()
    return {"valid": not bad, "formula": formula_from_counts(best_counts),
            "canonical_formula": canonical_formula({k: float(v) for k, v in best_counts.items()}),
            "reason": "charge-balanced oxide candidate" if not bad else "risk elements present",
            "elements": " ".join(best_counts), "oxygen_fraction": decoded_o_frac,
            "charge_balanced": True}


def apply_filter(vectors, vocab, **params) -> pd.DataFrame:
    """Filter a batch of fraction vectors [n x |vocab|]; unspecified parameters take
    DEFAULTS (top_cations=4, max_count=4, oxygen 1-12, whitelist on, project table)."""
    p = dict(DEFAULTS)
    unknown = set(params) - set(p)
    if unknown:
        raise TypeError(f"unknown filter parameters {unknown}")
    p.update(params)
    vocab = list(vocab)
    rows = []
    for i in range(len(vectors)):
        r = decode_vector(vectors[i], vocab, **p)
        f = r.get("formula", "")
        rows.append(dict(sample_id=i, formula=f, canonical_formula=r.get("canonical_formula", ""),
                         key=B.formula_key(f) if f else "", status=r.get("reason", ""),
                         valid=bool(r.get("valid", False)),
                         charge_balanced=bool(r.get("charge_balanced", False))))
    df = pd.DataFrame(rows)
    df["n_cations"] = [len([e for e in B.parse_formula(k) if e != "O"]) if k else 0
                       for k in df["key"]]
    return df


# ---------------------------------------------------------------- reachable output space
@lru_cache(maxsize=None)
def _reachable_count_vectors(n: int, max_count: int) -> frozenset:
    """Integer cation-count vectors (ordered, after max(1, rint) and GCD reduction) that the
    rounding step can produce for n selected cations.  rint(max_count * f_i) = r_i is
    achievable with positive f_i summing to 1 iff the open intervals
    (max(0, r_i - 1/2), r_i + 1/2) admit a point with coordinate sum max_count.  Exact .5
    ties (a set of measure zero) are ignored."""
    out = set()
    for r in product(range(0, max_count + 1), repeat=n):
        lo = sum(max(0.0, x - 0.5) for x in r)
        hi = sum(x + 0.5 for x in r)
        if not (lo < max_count < hi):
            continue
        c = [max(1, x) for x in r]
        g = 0
        for x in c:
            g = math.gcd(g, x)
        out.add(tuple(x // g for x in c))
    return frozenset(out)


def is_reachable(key: str, top_cations=4, max_count=4, o_min=1, o_max=12, whitelist=True,
                 ox_table="project") -> bool:
    """Membership test for the space counted by reachable_space (used as a consistency
    check: every valid filter output must satisfy it)."""
    c = {e: int(round(v)) for e, v in B.parse_formula(key).items()}
    n_o = c.pop("O", 0)
    n = len(c)
    if n == 0 or n > top_cations or not (o_min <= n_o <= o_max):
        return False
    if whitelist and any(e not in COMMON_CERAMIC_ELEMENTS or e in HIGH_RISK_ELEMENTS for e in c):
        return False
    cvs = {tuple(sorted(v)) for v in _reachable_count_vectors(n, max_count)}
    if tuple(sorted(c.values())) not in cvs:
        return False
    return _balance(tuple(c.items()) + (("O", n_o),), ox_table)


def reachable_space(top_cations=4, max_count=4, o_min=1, o_max=12, whitelist=True,
                    ox_table="project", vocab=None) -> dict:
    """Number of distinct valid formulas the filter can output: every choice of n <=
    top_cations distinct allowed cations, every reachable count vector, every oxygen count
    in [o_min, o_max] that admits charge balance.  Every balanced oxygen count is
    reachable because the oxygen fraction of the input vector is free."""
    table = oxidation_table(ox_table)
    if whitelist:
        allowed = sorted((COMMON_CERAMIC_ELEMENTS - {"O"}) - HIGH_RISK_ELEMENTS)
    else:
        if vocab is None:
            import a2_common as C
            vocab = C.element_vocab()
        allowed = sorted(e for e in vocab if e != "O" and e not in NOBLE_GASES)
    allowed = [e for e in allowed if e in table]       # others can never balance
    mask = 0
    for k in range(o_min, o_max + 1):
        mask |= 1 << (2 * k)                            # cation charge Q = 2 * n_O
    by_n = {}
    for n in range(1, top_cations + 1):
        cvs = sorted(_reachable_count_vectors(n, max_count))
        tot = 0
        for els in combinations(allowed, n):
            sts = [table[e] for e in els]
            for cv in cvs:
                S = 1
                for c, st in zip(cv, sts):
                    T = 0
                    for q in st:
                        T |= S << (c * q)
                    S = T
                tot += bin(S & mask).count("1")
        by_n[n] = dict(n_count_vectors=len(cvs), n_formulas=tot)
    return dict(params=dict(top_cations=top_cations, max_count=max_count, o_min=o_min,
                            o_max=o_max, whitelist=whitelist, ox_table=ox_table),
                n_allowed_cations=len(allowed), by_n=by_n,
                total=sum(v["n_formulas"] for v in by_n.values()))
