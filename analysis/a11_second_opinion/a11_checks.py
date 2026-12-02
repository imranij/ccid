"""Independent second-opinion checks on the a10 re-audit conclusions."""
import os, pathlib as pl, sys
ROOT = str(pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, ROOT + "/analysis/a9_fourarm")
import a9_common as K  # noqa
import numpy as np, pandas as pd, torch
from pymatgen.core import Composition
import a2_common as C
import a8_common as A8
from generate_composition_candidates import composition_vector
R = pl.Path(ROOT) / "results"

# 1. KL clamp: per-batch KL versus the 16-nat floor
h = pd.read_csv(ROOT + "/dgx/outputs_dgx/composition_cvae_history.csv")
pb = h["train_kl"] * 128
print("1. per-batch KL (x128): min over epochs %.1f, final %.1f; epochs below 16: %d of %d"
      % (pb.min(), pb.iloc[-1], int((pb < 16).sum()), len(pb)))

# 2. Hf/Zr/Al share in training rows near the generation target
t = pd.read_csv(ROOT + "/dgx/outputs_dgx/composition_cvae_training_records.csv")
els = [{str(e) for e in Composition(f).elements} for f in t["formula"]]
t["hza"] = [bool({"Hf", "Zr", "Al"} & s) for s in els]
t["oxide"] = [("O" in s) and not (s & {"N", "F", "S", "Cl", "Se", "Te", "Br", "I", "P", "C", "H"}) for s in els]
print("2. Hf/Zr/Al share: all rows %.3f | gap_utility>0 %.3f (n=%d) | gap_u>=0.5 %.3f (n=%d) | gap_u>=0.5 & stab_u>=0.6 %.3f (n=%d)"
      % (t.hza.mean(), t[t.gap_utility > 0].hza.mean(), (t.gap_utility > 0).sum(),
         t[t.gap_utility >= 0.5].hza.mean(), (t.gap_utility >= 0.5).sum(),
         t[(t.gap_utility >= 0.5) & (t.stability_utility >= 0.6)].hza.mean(),
         ((t.gap_utility >= 0.5) & (t.stability_utility >= 0.6)).sum()))
print("   oxide share: all %.3f | gap_utility==0 %.3f | gap_utility>0 %.3f"
      % (t.oxide.mean(), t[t.gap_utility == 0].oxide.mean(), t[t.gap_utility > 0].oxide.mean()))

# 3. Saturation: distinct valid formulas per run versus pooled over five runs
for a in ("A_dirichlet", "B", "R_rules", "D", "D_masked", "C"):
    d = pd.read_csv(R / f"a10_draws_{a}.csv", low_memory=False)
    v = d[d["valid"] == True]
    per = v.groupby("seed")["canonical_formula"].nunique().mean()
    pooled = v["canonical_formula"].nunique()
    print("3. %-12s per run %7.0f | pooled over 5 runs %7d | growth x%.2f" % (a, per, pooled, pooled / per))

# 4. What does the corrected CVAE decode when a low gap is requested?
A8.use_checkpoint(K.ARM_D_CKPT)
model, meta = C.get_model(); vocab = C.element_vocab(); cd = int(meta["composition_dim"])
anions = [vocab.index(e) for e in ("N", "F", "S", "Cl", "Se", "Te", "Br", "I", "P") if e in vocab]
o = vocab.index("O")
for gp in (0.0, 0.5, 1.0):
    torch.manual_seed(3); z = torch.randn(4000, int(meta["latent_dim"]))
    cond = torch.tensor(np.tile([0.9, gp], (4000, 1)).astype(np.float32))
    with torch.no_grad():
        dec = model.decode(z, cond).numpy()[:, :cd]
    dec = dec / dec.sum(1, keepdims=True)
    print("4. requested gap %.1f: mean decoded O fraction %.3f, other-anion fraction %.3f, share of samples with other-anion > O: %.3f"
          % (gp, dec[:, o].mean(), dec[:, anions].sum(1).mean(), (dec[:, anions].sum(1) > dec[:, o]).mean()))

# 5. A criterion the rules baseline was not built from: distance to nearest known compound
T = torch.tensor(np.vstack([composition_vector(f, vocab) for f in t["formula"]]), dtype=torch.float32)
ann = pd.read_csv(R / "a10_annotation.csv")
for a in ("A_dirichlet", "R_rules", "D", "D_masked"):
    d = pd.read_csv(R / f"a10_draws_{a}.csv", low_memory=False)
    v = d[(d["valid"] == True) & (d["seed"] == 0)].drop_duplicates("canonical_formula").merge(ann, on="canonical_formula")
    v = v[v["novel"]]
    if len(v) > 3000: v = v.sample(3000, random_state=0)
    X = torch.tensor(np.vstack([composition_vector(f, vocab) for f in v["canonical_formula"]]), dtype=torch.float32)
    dist = torch.cdist(X, T).min(1).values.numpy()
    print("5. %-12s novel formulas: median distance to nearest training compound %.3f (IQR %.3f-%.3f)"
          % (a, np.median(dist), np.percentile(dist, 25), np.percentile(dist, 75)))
