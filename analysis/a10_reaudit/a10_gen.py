"""a10_gen.py -- regenerate per-seed valid draws for every arm, plus new baselines,
so that statistics can be computed at the seed level (re-audit of the a9 comparison).
Arms: A, B, A_dirichlet (as in a9), C (ion substitution), D (corrected CVAE),
D_masked (corrected CVAE with non-whitelist outputs zeroed before the filter),
R_rules (Dirichlet fractions over closed-shell whitelist cations only),
R_rules_freq (same, cations weighted by training-set frequency).
Output: results/a10_draws_<arm>.parquet-like CSV with seed, canonical_formula, valid, status."""
from __future__ import annotations
import os as _os, pathlib as _pl, sys, time
_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, _ROOT + "/analysis/a9_fourarm")
import a9_common as K  # noqa
import numpy as np, pandas as pd
import a2_common as C
import a2_exp2_random_baseline as E2
import a8_common as A8
import a9_counts as CNT
import a7_chem_sanity as CS
from composition_cvae_common import OXIDATION_STATES as OX

SEEDS = [0, 1, 2, 3, 4]
OUT = _pl.Path(_ROOT) / "results"

def closed_shell_whitelist(vocab):
    keep = []
    for i, e in enumerate(vocab):
        if e == "O" or e not in C.COMMON_CERAMIC_ELEMENTS:
            continue
        mx = max(OX[e]) if e in OX else None
        if mx is None:
            continue
        if not CS._open_shell(e, mx):
            keep.append(i)
    return np.array(keep)

def dirichlet_pool(n, vocab, rng, pool_idx, probs=None):
    o_idx = vocab.index("O")
    out = np.zeros((n, len(vocab)), dtype=np.float32)
    for s in range(n):
        top = rng.choice(pool_idx, size=3, replace=False, p=probs)
        f = rng.dirichlet(np.ones(3)); o = rng.uniform(0.0, 1.0)
        out[s, top] = f * (1.0 - o); out[s, o_idx] = o
    return out

def save(arm, frames):
    rows = []
    for seed, cand in frames.items():
        d = cand[["canonical_formula", "valid", "status"]].copy()
        d["seed"] = seed
        if "parent" in cand.columns:
            d["parent"] = cand["parent"].values
        rows.append(d)
    pd.concat(rows, ignore_index=True).to_csv(OUT / f"a10_draws_{arm}.csv", index=False)

def main():
    t0 = time.time()
    vocab = C.element_vocab()
    wl = np.array([i for i, e in enumerate(vocab) if e in C.COMMON_CERAMIC_ELEMENTS and e != "O"])
    cs = closed_shell_whitelist(vocab)
    print("whitelist cations", len(wl), "closed-shell subset", len(cs), [vocab[i] for i in cs], flush=True)
    w = E2.training_element_weights(vocab)
    ab = CNT.arms_ab(vocab, SEEDS)
    for arm in ("A", "B", "A_dirichlet"):
        save(arm, {s: ab[s][arm] for s in SEEDS})
    print("A/B/A' done", round(time.time() - t0), flush=True)
    rr, rf = {}, {}
    for s in SEEDS:
        rng = np.random.default_rng(20_000 + s)
        rr[s] = C.decode_batch(dirichlet_pool(K.N, vocab, rng, cs), vocab)
        p = w[cs] / w[cs].sum()
        rf[s] = C.decode_batch(dirichlet_pool(K.N, vocab, rng, cs, p), vocab)
    save("R_rules", rr); save("R_rules_freq", rf)
    print("rules done", round(time.time() - t0), flush=True)
    A8.use_checkpoint(K.ARM_D_CKPT)
    dd, dm = {}, {}
    mask = np.zeros(len(vocab), bool); mask[wl] = True; mask[vocab.index("O")] = True
    for s in SEEDS:
        dec, _, _ = C.cvae_decode(K.N, s, jitter=K.JITTER)
        dd[s] = C.decode_batch(dec, vocab)
        m = dec.copy(); m[:, ~mask] = 0.0
        m = m / np.clip(m.sum(1, keepdims=True), 1e-12, None)
        dm[s] = C.decode_batch(m, vocab)
    save("D", dd); save("D_masked", dm)
    print("D done", round(time.time() - t0), flush=True)
    cc, _ = CNT.arm_c(vocab, SEEDS)
    save("C", cc)
    print("C done", round(time.time() - t0), flush=True)

if __name__ == "__main__":
    main()
