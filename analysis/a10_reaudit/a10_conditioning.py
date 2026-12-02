"""a10_conditioning.py -- does the corrected CVAE respond to the requested condition?
For a grid of fixed (stability_utility, gap_utility) targets, decode 4,000 samples each,
filter, and score the valid formulas by the utilities of their nearest training neighbour
(77-dim fraction space). Also records the decoder's own property head output."""
from __future__ import annotations
import os as _os, pathlib as _pl, sys, json
_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, _ROOT + "/analysis/a9_fourarm")
import a9_common as K  # noqa
import numpy as np, pandas as pd, torch
from scipy.stats import spearmanr
import a2_common as C
import a8_common as A8
from generate_composition_candidates import composition_vector

R = _pl.Path(_ROOT) / "results"
def main():
    A8.use_checkpoint(K.ARM_D_CKPT)
    model, meta = C.get_model()
    vocab = C.element_vocab(); cd = int(meta["composition_dim"])
    tr = pd.read_csv(_pl.Path(_ROOT) / "dgx/outputs_dgx/composition_cvae_training_records.csv")
    T = torch.tensor(np.vstack([composition_vector(f, vocab) for f in tr["formula"]]), dtype=torch.float32)
    gu = tr["gap_utility"].values; su = tr["stability_utility"].values
    rows, samp = [], []
    for st in (0.1, 0.3, 0.5, 0.7, 0.9):
        for gp in (0.0, 0.25, 0.5, 0.75, 1.0):
            n = 4000
            cond = np.tile([st, gp], (n, 1)).astype(np.float32)
            torch.manual_seed(11); z = torch.randn(n, int(meta["latent_dim"]))
            with torch.no_grad():
                out = model.decode(z, torch.tensor(cond)).numpy()
            dec, prop = out[:, :cd], out[:, cd:]
            cand = C.decode_batch(dec, vocab)
            v = cand[cand["valid"]].drop_duplicates("canonical_formula")
            if len(v):
                X = torch.tensor(np.vstack([composition_vector(f, vocab) for f in v["canonical_formula"]]), dtype=torch.float32)
                nn = torch.cdist(X, T).argmin(1).numpy()
                g, s = gu[nn], su[nn]
            else:
                g = s = np.array([np.nan])
            rows.append(dict(req_stab=st, req_gap=gp, validity=float(cand["valid"].mean()), n_unique_valid=len(v),
                             nn_gap_util_mean=float(np.nanmean(g)), nn_stab_util_mean=float(np.nanmean(s)),
                             frac_nn_gap_pos=float(np.nanmean(g > 0)),
                             prop_head_mean=[float(x) for x in prop.mean(0)] if prop.size else None))
            for gg, ss in zip(g, s):
                samp.append((st, gp, gg, ss))
    D = pd.DataFrame(rows); D.to_csv(R / "a10_conditioning_grid.csv", index=False)
    S = pd.DataFrame(samp, columns=["req_stab", "req_gap", "nn_gap", "nn_stab"])
    out = dict(
        cell_spearman_gap=spearmanr(D["req_gap"], D["nn_gap_util_mean"]).correlation,
        cell_spearman_stab=spearmanr(D["req_stab"], D["nn_stab_util_mean"]).correlation,
        formula_spearman_gap=spearmanr(S["req_gap"], S["nn_gap"]).correlation,
        formula_spearman_stab=spearmanr(S["req_stab"], S["nn_stab"]).correlation,
        n_formulas=len(S))
    json.dump(out, open(R / "a10_conditioning_summary.json", "w"), indent=1, default=float)
    print(D.drop(columns=["prop_head_mean"]).round(3).to_string()); print(out)
    print("prop head examples", D[["req_stab", "req_gap", "prop_head_mean"]].head(8).to_string())

if __name__ == "__main__":
    main()
