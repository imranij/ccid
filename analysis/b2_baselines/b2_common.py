"""b2_common.py -- shared definitions for the b2 baseline arms.

Model-free arms (A, B, Bgap, R): n distinct cations (n <= 4), flat Dirichlet fractions
over the n cations scaled by (1 - o), oxygen fraction o ~ U(0, 1).  This is
a2_exp2_random_baseline.dirichlet_arm generalised from 3 to n cations.  Every vector
is passed to the project filter through a2_common.decode_batch (decode_composition_vector).

RNG seed of a model-free arm run:  2_000_000 + 10_000 * ARM_INDEX[arm] + 100 * K + run,
where K is the top_cations setting (4 primary, 3 sensitivity) and run is 0-4.

Reads results/b0_T_ox.csv and results/b0_known_formulas.csv through b0_common. Writes nothing;
the calling scripts write the result files.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
import b0_common as B  # noqa: E402  (puts dgx/code, a2, a7, a8, a9 on sys.path)

import json  # noqa: E402
from functools import lru_cache  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import a2_common as C  # noqa: E402
from composition_cvae_common import OXIDATION_STATES as OX  # noqa: E402

ROOT = B.ROOT
RESULTS = B.RESULTS
N = B.N_PROPOSALS                       # 20,000 proposals per run
RUNS = B.RUN_SEEDS                      # 0-4
ARM_INDEX = {"A": 1, "B": 2, "Bgap": 3, "R": 4}
MODEL_FREE_ARMS = ("A", "B", "Bgap", "R")


def rng_seed(arm: str, K: int, run: int) -> int:
    return 2_000_000 + 10_000 * ARM_INDEX[arm] + 100 * K + run


@lru_cache(maxsize=1)
def vocab() -> tuple:
    v = tuple(C.element_vocab())
    wl = C.COMMON_CERAMIC_ELEMENTS
    assert len(v) == 77, len(v)
    assert "O" in v and all(e in v for e in wl), "whitelist not contained in vocabulary"
    assert len(wl - {"O"}) == 40
    return v


def whitelist_cations() -> list[str]:
    return sorted(C.COMMON_CERAMIC_ELEMENTS - {"O"})


def closed_shell_cations() -> list[str]:
    """Whitelist cations that are closed-shell (d0/d10/f0/f14 or s/p block) at their
    highest tabulated oxidation state (a10_gen.closed_shell_whitelist, same rule)."""
    import a7_chem_sanity as CS
    return [e for e in whitelist_cations() if not CS._open_shell(e, max(OX[e]))]


def dev_table() -> pd.DataFrame:
    t = B.load_T_ox()
    return t[t["split"].isin(["train", "val"])].reset_index(drop=True)


def frequency_weights(records: pd.DataFrame, cations: list[str]) -> np.ndarray:
    """Number of records containing each cation (each record counted once per element)."""
    cnt = {e: 0 for e in cations}
    for f in records["formula"].astype(str):
        for e in set(C.parse_formula(f)):
            if e in cnt:
                cnt[e] += 1
    return np.array([cnt[e] for e in cations], dtype=float)


def n_distribution(records: pd.DataFrame) -> dict[int, float]:
    vc = records["n_cations"].value_counts()
    tot = float(vc.sum())
    return {n: float(vc.get(n, 0)) / tot for n in (1, 2, 3, 4)}


def cap_n(ndist: dict[int, float], K: int) -> dict[int, float]:
    """Cap n at K: the probability of every n > K is moved onto n = K."""
    out = {n: 0.0 for n in range(1, K + 1)}
    for n, p in ndist.items():
        out[min(n, K)] += p
    return out


def arm_spec(arm: str, K: int) -> dict:
    """Cation pool, cation weights and n-distribution of a model-free arm at setting K."""
    wl = whitelist_cations()
    if arm == "A":
        pool, w = wl, np.ones(len(wl))
        nd = {n: 0.25 for n in (1, 2, 3, 4)}
    elif arm == "R":
        pool = closed_shell_cations()
        w = np.ones(len(pool))
        nd = {n: 0.25 for n in (1, 2, 3, 4)}
    elif arm in ("B", "Bgap"):
        d = dev_table()
        if arm == "Bgap":
            d = d[d["u_g"] >= 0.5]
        pool = wl
        w = frequency_weights(d, wl)
        nd = n_distribution(d)
    else:
        raise ValueError(arm)
    nd = cap_n(nd, K)
    return dict(pool=list(pool), weights=w / w.sum(), ndist=nd)


def dirichlet_n_arm(nprop: int, voc, rng: np.random.Generator, pool: list[str],
                    weights: np.ndarray, ndist: dict[int, float]):
    """Generalisation of a2_exp2_random_baseline.dirichlet_arm to n cations.
    Returns (vectors float32 [nprop x |vocab|], n drawn per proposal)."""
    voc = list(voc)
    o_idx = voc.index("O")
    pool_idx = np.array([voc.index(e) for e in pool])
    ns = np.array(sorted(ndist))
    pn = np.array([ndist[n] for n in ns])
    uniform = bool(np.allclose(weights, weights[0]))
    out = np.zeros((nprop, len(voc)), dtype=np.float32)
    nd = np.zeros(nprop, dtype=int)
    for s in range(nprop):
        n = int(rng.choice(ns, p=pn))
        top = rng.choice(pool_idx, size=n, replace=False, p=None if uniform else weights)
        f = rng.dirichlet(np.ones(n))
        o = rng.uniform(0.0, 1.0)
        out[s, top] = f * (1.0 - o)
        out[s, o_idx] = o
        nd[s] = n
    return out, nd


def draws_frame(cand: pd.DataFrame, run: int) -> pd.DataFrame:
    """Draws-file columns (run, sample_id, key, valid, status) from a decode_batch frame."""
    keys = [B.formula_key(f) if isinstance(f, str) and f else "" for f in cand["formula"]]
    return pd.DataFrame({"run": run, "sample_id": cand["sample_id"].values, "key": keys,
                         "valid": cand["valid"].astype(bool).values,
                         "status": cand["status"].values})


# ---------- annotation helpers (cached per key) ----------
_FAM: dict = {}
_CHEM: dict = {}


def family(key: str) -> str:
    if key not in _FAM:
        import a9_common as K9
        _FAM[key] = K9.family_id(key)
    return _FAM[key]


def chem(keys) -> pd.DataFrame:
    """a7_chem_sanity.annotate on distinct keys; returns frame indexed by key with
    has_open_shell, chem_pass."""
    import a7_chem_sanity as CS
    new = [k for k in dict.fromkeys(keys) if k and k not in _CHEM]
    if new:
        a = CS.annotate(pd.DataFrame({"canonical_formula": new}))
        for r in a.itertuples(index=False):
            # same expression as a10_stats: assignable, no open shell, no forced Ti3+/Sn2+
            ok = (r.balance_assignable == True) and (not bool(r.has_open_shell)) \
                and (r.requires_reduced_cation != True)  # noqa: E712
            _CHEM[r.canonical_formula] = (bool(r.has_open_shell), ok, bool(r.balance_assignable))
    ks = list(dict.fromkeys(k for k in keys if k))
    return pd.DataFrame([(k,) + _CHEM[k] for k in ks],
                        columns=["key", "has_open_shell", "chem_pass", "balance_assignable"]
                        ).set_index("key")


@lru_cache(maxsize=1)
def known() -> frozenset:
    return frozenset(B.known_keys())


@lru_cache(maxsize=1)
def dev_keys() -> frozenset:
    return frozenset(B.split_keys("development"))


def n_cations_key(key: str) -> int:
    return len([e for e in C.parse_formula(key) if e != "O"])


def run_metrics(d: pd.DataFrame) -> dict:
    """Count metrics of one run (frame with key, valid)."""
    n = len(d)
    v = d[d["valid"]]
    uk = list(dict.fromkeys(v["key"]))
    ch = chem(uk) if uk else pd.DataFrame(columns=["has_open_shell", "chem_pass"])
    kn = known()
    novel = [k for k in uk if k not in kn]
    ncat = pd.Series([n_cations_key(k) for k in uk], dtype=int)
    m = dict(n_proposals=n, valid_count=int(len(v)), validity=len(v) / max(1, n),
             distinct_valid=len(uk), novel_count=len(novel),
             unseen_count=int(sum(k not in dev_keys() for k in uk)),
             families=len({family(k) for k in uk}),
             chem_pass_share=float(ch["chem_pass"].mean()) if uk else float("nan"),
             open_shell_share=float(ch["has_open_shell"].mean()) if uk else float("nan"),
             novel_chem_pass=int(sum(bool(ch.loc[k, "chem_pass"]) for k in novel)))
    for c in (1, 2, 3, 4):
        m[f"n_cat{c}"] = int((ncat == c).sum())
    m["n_cat_gt4"] = int((ncat > 4).sum())
    m["binary_share"] = float((ncat == 1).mean()) if uk else float("nan")
    return m


def save_json(obj, path):
    _pl.Path(path).write_text(json.dumps(obj, indent=2, default=str))
