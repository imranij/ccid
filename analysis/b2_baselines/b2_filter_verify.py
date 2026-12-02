"""b2_filter_verify.py -- agreement of b2_filter.apply_filter (default parameters) with the
project filter a2_common.decode_batch.

Vector sets: arm A run 0 (results/b2_decoded_A_run0.npy, 20,000 vectors) and 20,000
decoder outputs of the learned-arm checkpoint used by a10_gen.py
(analysis/a8_retrain/checkpoints/fb0.5_b0.01_checkpoint.pt, a2_common.cvae_decode with
seed 0 and jitter 0.30).  Also arms R and C run 0.  Compared at top_cations 4 (the b2
default) and 3: formula, canonical_formula, status, valid, charge_balanced.

Output: results/b2_filter_verification.csv
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
import b2_common as W  # noqa: E402
import b2_filter as F  # noqa: E402

import time  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402

torch.set_num_threads(1)
C = W.C
R = W.RESULTS
COLS = ["formula", "canonical_formula", "status", "valid", "charge_balanced"]


def main():
    t0 = time.time()
    voc = list(W.vocab())
    sets = {"A_run0": np.load(R / "b2_decoded_A_run0.npy"),
            "R_run0": np.load(R / "b2_decoded_R_run0.npy"),
            "C_run0": np.load(R / "b2_decoded_C_run0.npy")}
    import a8_common as A8
    import a9_common as K9
    A8.use_checkpoint(K9.ARM_D_CKPT)
    assert list(C._CACHE["metadata"]["element_vocab"]) == voc
    dec, _, _ = C.cvae_decode(20000, 0, jitter=K9.JITTER)
    sets["CVAE_a8_fb0.5_b0.01_seed0"] = dec.astype(np.float32)
    rows = []
    for name, vec in sets.items():
        for K in (4, 3):
            ref = C.decode_batch(vec, voc, top_cations=K)
            new = F.apply_filter(vec, voc, top_cations=K)
            eq = np.ones(len(vec), bool)
            per = {}
            for c in COLS:
                a = ref[c].fillna("").astype(str).values
                b = new[c].fillna("").astype(str).values
                per[f"agree_{c}"] = int((a == b).sum())
                eq &= a == b
            rows.append(dict(vector_set=name, top_cations=K, n_vectors=len(vec),
                             n_agree_all_fields=int(eq.sum()), n_mismatch=int((~eq).sum()),
                             n_valid_ref=int(ref["valid"].sum()),
                             n_valid_b2=int(new["valid"].sum()), **per))
            print(rows[-1], f"{time.time()-t0:.0f}s", flush=True)
    pd.DataFrame(rows).to_csv(R / "b2_filter_verification.csv", index=False)


if __name__ == "__main__":
    main()
