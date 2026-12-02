"""The parametrised filter of analysis/b2_baselines/b2_filter.py, at its default parameters,
must return exactly what the project filter returns (a2_common.decode_batch, which calls
composition_cvae_common.decode_composition_vector).

Reads results/b2_vocab_A.json, results/b1_vocab_D.json and, when present, the first rows of
results/b2_decoded_C_run0.npy and results/b1_decoded_D_run0.npy. Writes nothing.
"""
from __future__ import annotations

import json

import numpy as np
import pytest

COLS = ["formula", "canonical_formula", "status", "valid", "charge_balanced"]


def _random_vectors(vocab, rng, n_dirichlet=150, n_sparse=100):
    """Proposal-like vectors over the whole vocabulary (so that non-whitelist elements and
    elements outside the oxidation table occur), sparse random vectors and edge cases."""
    V = len(vocab)
    o = vocab.index("O")
    others = [i for i in range(V) if i != o]
    out = []
    for _ in range(n_dirichlet):
        k = int(rng.integers(1, 7))
        idx = rng.choice(others, size=k, replace=False)
        x = np.zeros(V)
        of = rng.uniform(0, 1)
        x[idx] = rng.dirichlet(np.ones(k)) * (1 - of)
        x[o] = of
        out.append(x)
    for _ in range(n_sparse):
        x = rng.uniform(0, 1, V) * (rng.uniform(0, 1, V) < 0.08)
        x[o] += rng.uniform(0, 3)
        out.append(x - 0.02 * rng.uniform(0, 1, V))   # small negative entries are clipped
    edge = [np.zeros(V), np.eye(V)[o], np.eye(V)[o] + 0.005]
    tie = np.zeros(V)
    tie[others[:5]] = 0.1                              # five equal cation fractions
    tie[o] = 0.5
    edge.append(tie)
    return np.vstack(out + edge)


def _vocab(results, name):
    p = results / name
    if not p.exists():
        pytest.skip(f"{name} not present")
    return json.loads(p.read_text())


@pytest.mark.parametrize("vocab_file, decoded_file", [
    ("b2_vocab_A.json", "b2_decoded_C_run0.npy"),
    ("b1_vocab_D.json", "b1_decoded_D_run0.npy"),
])
@pytest.mark.parametrize("top", [4, 3])
def test_reimplementation_agrees_with_project_filter(results, vocab_file, decoded_file, top):
    import a2_common as C
    import b2_filter as F
    vocab = _vocab(results, vocab_file)
    rng = np.random.default_rng(20261126)
    X = _random_vectors(vocab, rng)
    if (results / decoded_file).exists():
        X = np.vstack([X, np.load(results / decoded_file)[:150].astype(np.float64)])
    ref = C.decode_batch(X, vocab, top_cations=top)
    new = F.apply_filter(X, vocab, top_cations=top)
    assert len(X) >= 400
    for c in COLS:
        assert list(ref[c]) == list(new[c]), c
    # the random set exercises every outcome of the filter
    assert set(ref["status"]) >= {"charge-balanced oxide candidate", "risk elements present",
                                   "no charge-balanced oxygen count found", "no cation selected",
                                   "zero composition vector"}


def test_default_parameters_are_the_primary_setting():
    import b2_filter as F
    assert F.DEFAULTS == dict(top_cations=4, max_count=4, o_min=1, o_max=12, whitelist=True,
                              ox_table="project")
