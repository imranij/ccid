"""b2_arms_modelfree.py -- proposals of the model-free arms A, B, Bgap and R.

For each arm, filter setting K in {4 (primary), 3 (sensitivity)} and run 0-4:
20,000 vectors from b2_common.dirichlet_n_arm (n capped at K, separate draw per K),
decoded with a2_common.decode_batch(top_cations=K).

Outputs
  results/b2_draws_<ARM>_top<K>.csv      run, sample_id, key, valid, status, n_drawn, rng_seed
  results/b2_decoded_<ARM>_run<r>.npy    float32 vectors of the top-4 draws (77-element vocabulary)
  results/b2_vocab_<ARM>.json            the vocabulary
  results/b2_arm_weights.csv             cation weights and n-distributions of every arm and K
  results/b2_arm_R_null.json             closed-shell set and null expectations
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
import b2_common as W  # noqa: E402

import json, time  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

C = W.C
R = W.RESULTS


def weights_table() -> pd.DataFrame:
    rows = []
    d = W.dev_table()
    for arm in W.MODEL_FREE_ARMS:
        recs = d if arm == "B" else d[d["u_g"] >= 0.5] if arm == "Bgap" else None
        for K in (4, 3):
            sp = W.arm_spec(arm, K)
            raw = W.frequency_weights(recs, sp["pool"]) if recs is not None else None
            for i, e in enumerate(sp["pool"]):
                rows.append(dict(arm=arm, K=K, kind="cation_weight", item=e,
                                 value=float(sp["weights"][i]),
                                 count=int(raw[i]) if raw is not None else None,
                                 n_records=len(recs) if recs is not None else None))
            for n, p in sp["ndist"].items():
                cnt = int((recs["n_cations"] == n).sum()) if recs is not None else None
                rows.append(dict(arm=arm, K=K, kind="n_prob", item=str(n), value=float(p),
                                 count=cnt, n_records=len(recs) if recs is not None else None))
    return pd.DataFrame(rows)


def main():
    t0 = time.time()
    voc = list(W.vocab())
    for arm in W.MODEL_FREE_ARMS:
        (R / f"b2_vocab_{arm}.json").write_text(json.dumps(voc))
    wt = weights_table()
    wt.to_csv(R / "b2_arm_weights.csv", index=False)
    print("weights written", flush=True)

    for arm in W.MODEL_FREE_ARMS:
        for K in (4, 3):
            sp = W.arm_spec(arm, K)
            frames = []
            for run in W.RUNS:
                seed = W.rng_seed(arm, K, run)
                rng = np.random.default_rng(seed)
                vec, nd = W.dirichlet_n_arm(W.N, voc, rng, sp["pool"], sp["weights"], sp["ndist"])
                cand = C.decode_batch(vec, voc, top_cations=K)
                df = W.draws_frame(cand, run)
                df["n_drawn"] = nd
                df["rng_seed"] = seed
                frames.append(df)
                if K == 4:
                    np.save(R / f"b2_decoded_{arm}_run{run}.npy", vec.astype(np.float32))
                print(arm, K, run, round(df["valid"].mean(), 4),
                      df.loc[df["valid"], "key"].nunique(), f"{time.time()-t0:.0f}s", flush=True)
            pd.concat(frames, ignore_index=True).to_csv(R / f"b2_draws_{arm}_top{K}.csv",
                                                        index=False)

    # ---- arm R: closed-shell set and null expectations ----
    import a7_chem_sanity as CS
    from composition_cvae_common import OXIDATION_STATES as OX
    wl = W.whitelist_cations()
    open_ = [e for e in wl if CS._open_shell(e, max(OX[e]))]
    closed = W.closed_shell_cations()
    out = dict(whitelist_cations=len(wl), closed_shell_cations=closed,
               n_closed_shell=len(closed), open_shell_at_highest_state=open_,
               n_open_shell=len(open_), share_open_shell=len(open_) / len(wl))
    for K in (4, 3):
        d = pd.read_csv(R / f"b2_draws_A_top{K}.csv", keep_default_na=False)
        d["valid"] = d["valid"].astype(str) == "True"
        per = []
        for run, g in d.groupby("run"):
            uk = list(dict.fromkeys(g.loc[g["valid"], "key"]))
            ch = W.chem(uk)
            per.append(dict(run=int(run), distinct_valid=len(uk),
                            open_shell_share=float(ch["has_open_shell"].mean()),
                            chem_pass_share=float(ch["chem_pass"].mean())))
        uk = list(dict.fromkeys(d.loc[d["valid"], "key"]))
        ch = W.chem(uk)
        out[f"arm_A_top{K}"] = dict(
            per_run=per,
            open_shell_share_mean=float(np.mean([p["open_shell_share"] for p in per])),
            open_shell_share_sd=float(np.std([p["open_shell_share"] for p in per], ddof=1)),
            chem_pass_share_mean=float(np.mean([p["chem_pass_share"] for p in per])),
            chem_pass_share_sd=float(np.std([p["chem_pass_share"] for p in per], ddof=1)),
            pooled_distinct_valid=len(uk),
            pooled_open_shell_share=float(ch["has_open_shell"].mean()),
            pooled_chem_pass_share=float(ch["chem_pass"].mean()))
    W.save_json(out, R / "b2_arm_R_null.json")
    print(json.dumps({k: v for k, v in out.items() if not k.startswith("arm_A")}, indent=1))
    print(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
