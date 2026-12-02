"""b9_anion_mismatch.py -- how much of the full-table model's output is spent on anions
other than oxygen, which the oxide-only filter cannot accept.

Reads the CVAE-full (Dfull) and CVAE-ox (D) top-4 draws and decoded vectors of b1 and writes
results/b9_anion_mismatch.csv (one row per arm and run, plus a 'mean' row per arm).

Columns
  arm, run, proposals
  anion_mass_mean          mean decoded fraction on N, F, S, Cl, Br, I, Se, Te, H after the
                           filter's first step (clip at 0, normalise each row to sum 1)
  share_output_with_anion  share of proposals whose filter output formula (valid or not)
                           contains one of these elements, i.e. an anion was kept as a cation
  share_invalid            share of proposals rejected by the filter
  share_invalid_with_anion share of rejected proposals whose output formula contains an anion
Run single-threaded:  OMP_NUM_THREADS=1 python analysis/b9_writing/b9_anion_mismatch.py
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys, json, re
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
import b0_common as B  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

RES = B.RESULTS
ANIONS = sorted(B.OTHER_ANIONS)
TOKEN = re.compile(r"([A-Z][a-z]?)")


def has_anion(key: str) -> bool:
    return any(t in B.OTHER_ANIONS for t in TOKEN.findall(key or ""))


rows = []
for arm in ("Dfull", "D"):
    vocab = json.load(open(RES / f"b1_vocab_{arm}.json"))
    idx = [vocab.index(e) for e in ANIONS if e in vocab]
    draws = pd.read_csv(RES / f"b1_draws_{arm}_top4.csv", keep_default_na=False)
    for r in range(5):
        x = np.load(RES / f"b1_decoded_{arm}_run{r}.npy").astype(np.float64)
        x = np.clip(x, 0, None)
        s = x.sum(axis=1, keepdims=True)
        s[s == 0] = 1.0
        x = x / s
        mass = x[:, idx].sum(axis=1).mean() if idx else 0.0
        d = draws[draws.run == r]
        valid = d.valid.astype(str).str.lower().eq("true")
        anion = d.key.map(has_anion)
        rows.append(dict(arm=arm, run=r, proposals=len(d), anion_mass_mean=mass,
                         share_output_with_anion=anion.mean(),
                         share_invalid=1 - valid.mean(),
                         share_invalid_with_anion=(anion & ~valid).sum() / max(1, (~valid).sum())))
df = pd.DataFrame(rows)
means = df.groupby("arm", sort=False).mean(numeric_only=True).reset_index()
means["run"] = "mean"
out = pd.concat([df, means], ignore_index=True)
out.to_csv(RES / "b9_anion_mismatch.csv", index=False)
print(out.to_string())
