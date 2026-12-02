"""b6_common.py -- shared definitions for the unified statistics (b6).

Arm registry: every arm is described by its draws files (top-4 primary, top-3 sensitivity),
its decoded fraction vectors and vocabulary (when saved), a display name (the short label
used in the tables and figures of the paper) and a kind. Arms whose files are absent are skipped with a log line,
so the same code includes the primary learned arm D as soon as its files exist.

Per-formula annotations (chem-pass, open-shell, family, number of cations, Hf/Zr/Al) are
cached per formula key in analysis/b6_stats/cache/key_annot.pkl.
Reads the b0, b1 and b2 result files named in ARMS; writes the annotation cache and, through
write_csv and save_json, the result files of the calling b6 scripts.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
_os.environ.setdefault("OMP_NUM_THREADS", "1")
_os.environ.setdefault("MKL_NUM_THREADS", "1")

import json  # noqa: E402
import pickle  # noqa: E402
from functools import lru_cache  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

import b0_common as B  # noqa: E402  (puts dgx/code, a2, a7, a8, a9 on sys.path)

ROOT = B.ROOT
RESULTS = B.RESULTS
HERE = ROOT / "analysis" / "b6_stats"
CACHE = HERE / "cache"
CACHE.mkdir(parents=True, exist_ok=True)
REV = _pl.Path(_os.environ.get("B6_REV_DIR", str(ROOT.parent / "rev3")))
N_PROP = B.N_PROPOSALS
RUNS = B.RUN_SEEDS
SETTINGS = (4, 3)
HFZRAL = {"Hf", "Zr", "Al"}


def log(*a):
    print("[b6]", *a, flush=True)


# ----------------------------------------------------------------------------- registry
# kind: model_free | substitution | learned | learned_variant | seed_variance | threshold
def _reg():
    R = RESULTS
    arms = {}

    def add(arm, label, kind, draws, decoded=None, vocab=None, mask_of=None, order=0,
            cond=None):
        arms[arm] = dict(arm=arm, label=label, kind=kind, draws=draws, decoded=decoded,
                         vocab=vocab, mask_of=mask_of, order=order, condsweep=cond,
                         # CVAE-full is trained on the full table with its own row split, so
                         # the oxide-table test formulas are not withheld from it
                         heldout=not arm.startswith("Dfull"))

    for i, (a, lab, kind) in enumerate([("A", "Random", "model_free"),
                                         ("B", "Frequency", "model_free"),
                                         ("Bgap", "Gap frequency", "model_free"),
                                         ("R", "Closed-shell rule", "model_free"),
                                         ("C", "Ion substitution", "substitution")]):
        add(a, lab, kind, {K: R / f"b2_draws_{a}_top{K}.csv" for K in SETTINGS},
            decoded=str(R / f"b2_decoded_{a}_run{{run}}.npy"), vocab=R / f"b2_vocab_{a}.json",
            order=i)
    add("C_thr1e-2", "Ion substitution ($10^{-2}$)", "threshold",
        {4: R / "b2_draws_C_thr1e-2_top4.csv"}, order=20)
    add("C_thr1e-4", "Ion substitution ($10^{-4}$)", "threshold",
        {4: R / "b2_draws_C_thr1e-4_top4.csv"}, order=21)
    add("D", "CVAE-ox", "learned", {K: R / f"b1_draws_D_top{K}.csv" for K in SETTINGS},
        decoded=str(R / "b1_decoded_D_run{run}.npy"), vocab=R / "b1_vocab_D.json", order=10,
        cond=dict(sweep=R / "b1_condsweep_D_top4.csv",
                  elementmeans=R / "b1_condsweep_D_elementmeans.csv"))
    add("Dmasked", "CVAE-ox (masked)", "learned_variant",
        {K: R / f"b1_draws_Dmasked_top{K}.csv" for K in SETTINGS},
        vocab=R / "b1_vocab_D.json", mask_of="D", order=11)
    add("Dshort", "CVAE-ox (150 epochs)", "learned_variant",
        {K: R / f"b1_draws_Dshort_top{K}.csv" for K in SETTINGS},
        decoded=str(R / "b1_decoded_Dshort_run{run}.npy"), vocab=R / "b1_vocab_Dshort.json",
        order=12, cond=dict(sweep=R / "b1_condsweep_Dshort_top4.csv",
                            elementmeans=R / "b1_condsweep_Dshort_elementmeans.csv"))
    add("Dshortmasked", "CVAE-ox (150 epochs, masked)", "learned_variant",
        {K: R / f"b1_draws_Dshortmasked_top{K}.csv" for K in SETTINGS},
        vocab=R / "b1_vocab_Dshort.json", mask_of="Dshort", order=13)
    add("Dfull", "CVAE-full", "learned_variant",
        {K: R / f"b1_draws_Dfull_top{K}.csv" for K in SETTINGS},
        decoded=str(R / "b1_decoded_Dfull_run{run}.npy"), vocab=R / "b1_vocab_Dfull.json",
        order=14)
    add("Dfullmasked", "CVAE-full (masked)", "learned_variant",
        {K: R / f"b1_draws_Dfullmasked_top{K}.csv" for K in SETTINGS},
        vocab=R / "b1_vocab_Dfull.json", mask_of="Dfull", order=15)
    add("Dseed0", "CVAE-ox, training seed 0", "seed_variance",
        {4: R / "b1_draws_Dseed0_top4.csv"}, order=30)
    add("Dshortseed0", "CVAE-ox (150 epochs), training seed 0", "seed_variance",
        {4: R / "b1_draws_Dshortseed0_top4.csv"}, order=31)
    return arms


ARMS = _reg()
MAIN_BASELINES = ["A", "B", "Bgap", "R", "C"]


def available(arm: str, K: int) -> bool:
    p = ARMS[arm]["draws"].get(K)
    return p is not None and _pl.Path(p).exists()


def available_arms(K: int, kinds=None) -> list[str]:
    out = []
    for a, s in sorted(ARMS.items(), key=lambda kv: kv[1]["order"]):
        if kinds is not None and s["kind"] not in kinds:
            continue
        if available(a, K):
            out.append(a)
        else:
            log(f"skip arm {a} top{K}: file absent ({ARMS[a]['draws'].get(K)})")
    return out


def reference_arm() -> str:
    """Learned model used for 'against the learned model' comparisons: D when its draws
    exist, otherwise Dshort as a labelled placeholder."""
    if available("D", 4):
        return "D"
    log("arm D absent: Dshort is used as placeholder reference arm")
    return "Dshort"


def conditioning_arm():
    for a in ("D", "Dshort"):
        c = ARMS[a]["condsweep"]
        if c and _pl.Path(c["sweep"]).exists() and _pl.Path(c["elementmeans"]).exists():
            return a
        log(f"conditioning sweep of {a} absent")
    return None


def label(arm: str) -> str:
    return ARMS[arm]["label"]


def load_draws(arm: str, K: int) -> pd.DataFrame:
    d = pd.read_csv(ARMS[arm]["draws"][K], keep_default_na=False, low_memory=False)
    d["valid"] = d["valid"].astype(str) == "True"
    d["run"] = d["run"].astype(int)
    d["key"] = d["key"].astype(str)
    return d


def load_vocab(arm: str) -> list[str]:
    return list(json.loads(_pl.Path(ARMS[arm]["vocab"]).read_text()))


def load_decoded(arm: str, run: int):
    """Decoded fraction vectors of a run (None if not saved). Masked variants are the
    deterministic mask of their base arm (b1_common.mask_whitelist)."""
    s = ARMS[arm]
    if s["mask_of"]:
        base = load_decoded(s["mask_of"], run)
        if base is None:
            return None
        from composition_cvae_common import COMMON_CERAMIC_ELEMENTS
        voc = load_vocab(arm)
        keep = np.array([e in COMMON_CERAMIC_ELEMENTS for e in voc])
        m = base.copy(); m[:, ~keep] = 0.0
        ssum = m.sum(1, keepdims=True)
        return np.where(ssum > 0, m / np.clip(ssum, 1e-12, None), 0.0).astype(np.float32)
    if not s["decoded"]:
        return None
    p = _pl.Path(s["decoded"].format(run=run))
    return np.load(p) if p.exists() else None


# ----------------------------------------------------------------------------- reference sets
@lru_cache(maxsize=1)
def tox() -> pd.DataFrame:
    return B.load_T_ox()


@lru_cache(maxsize=1)
def known() -> frozenset:
    return frozenset(B.known_keys())


@lru_cache(maxsize=1)
def dev_keys() -> frozenset:
    t = tox()
    return frozenset(t.loc[t["split"].isin(["train", "val"]), "key"])


@lru_cache(maxsize=1)
def targets() -> dict:
    """Held-out target sets (test split only)."""
    t = tox()
    te = t[t["split"] == "test"]
    return {"test_all": frozenset(te["key"]),
            "test_wide_gap": frozenset(te.loc[te["u_g"] >= 0.5, "key"]),
            "test_low_hull": frozenset(te.loc[te["low_hull"].astype(str) == "True", "key"])}


TARGET_SETS = ("test_all", "test_wide_gap", "test_low_hull")


@lru_cache(maxsize=None)
def reachable_targets(K: int, **params) -> dict:
    import b2_filter as F
    p = dict(top_cations=K); p.update(params)
    return {ts: frozenset(k for k in keys if F.is_reachable(k, **p))
            for ts, keys in targets().items()}


# ----------------------------------------------------------------------------- annotations
_ANN: dict = {}
_ANN_PATH = CACHE / "key_annot.pkl"
_ANN_DIRTY = False


def _load_ann():
    global _ANN
    if not _ANN and _ANN_PATH.exists():
        with open(_ANN_PATH, "rb") as fh:
            _ANN = pickle.load(fh)


def save_ann():
    global _ANN_DIRTY
    if _ANN_DIRTY:
        tmp = _ANN_PATH.with_suffix(".tmp")
        with open(tmp, "wb") as fh:
            pickle.dump(_ANN, fh)
        tmp.replace(_ANN_PATH)
        _ANN_DIRTY = False


def annotate(keys) -> None:
    """Fill the cache for every key: chem_pass, open_shell, family, n_cat, hfzral.
    chem_pass = a7 balance_assignable and no open-shell cation and no forced Ti3+/Sn2+
    (same expression as b1_common.chem_pass and b2_common.chem)."""
    global _ANN_DIRTY
    _load_ann()
    new = sorted({k for k in keys if k and k not in _ANN})
    if not new:
        return
    import a7_chem_sanity as CS
    import a9_common as K9
    log(f"annotating {len(new)} new formula keys")
    for i in range(0, len(new), 5000):
        chunk = new[i:i + 5000]
        a = CS.annotate(pd.DataFrame({"canonical_formula": chunk}))
        for r in a.itertuples(index=False):
            k = r.canonical_formula
            ok = (r.balance_assignable == True) and (not bool(r.has_open_shell)) \
                and (r.requires_reduced_cation != True)  # noqa: E712
            els = [e for e in B.parse_formula(k) if e != "O"]
            _ANN[k] = (bool(ok), bool(r.has_open_shell), K9.family_id(k), len(els),
                       bool(set(els) & HFZRAL))
    _ANN_DIRTY = True
    save_ann()


def ann(key: str):
    return _ANN[key]


def ann_frame(keys) -> pd.DataFrame:
    annotate(keys)
    ks = list(dict.fromkeys(keys))
    return pd.DataFrame([(k,) + _ANN[k] for k in ks],
                        columns=["key", "chem_pass", "open_shell", "family", "n_cat",
                                 "hfzral"]).set_index("key")


# ----------------------------------------------------------------------------- output helpers
def write_csv(df: pd.DataFrame, name: str):
    p = RESULTS / name
    df.to_csv(p, index=False)
    log(f"wrote {p} ({len(df)} rows)")


def save_json(obj, path):
    _pl.Path(path).write_text(json.dumps(obj, indent=2, default=_jdef))


def _jdef(o):
    if isinstance(o, (np.integer,)):
        return int(o)
    if isinstance(o, (np.floating,)):
        return float(o)
    if isinstance(o, (np.bool_,)):
        return bool(o)
    if isinstance(o, (set, frozenset)):
        return sorted(o)
    return str(o)
