"""Does the Hf/Zr/Al share of the corrected CVAE's valid output follow the requested gap?"""
import pathlib as pl, sys
ROOT = str(pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, ROOT + "/analysis/a9_fourarm")
import a9_common as K  # noqa
import numpy as np, torch
from pymatgen.core import Composition
import a2_common as C
import a8_common as A8
A8.use_checkpoint(K.ARM_D_CKPT)
model, meta = C.get_model(); vocab = C.element_vocab(); cd = int(meta["composition_dim"])
for st in (0.5, 0.9):
    for gp in (0.2, 0.35, 0.5, 0.65, 0.8, 1.0):
        torch.manual_seed(5); z = torch.randn(6000, int(meta["latent_dim"]))
        cond = torch.tensor(np.tile([st, gp], (6000, 1)).astype(np.float32))
        with torch.no_grad():
            dec = model.decode(z, cond).numpy()[:, :cd]
        cand = C.decode_batch(dec, vocab)
        v = cand[cand["valid"]]
        hza_draw = np.mean([bool({"Hf", "Zr", "Al"} & {str(e) for e in Composition(f).elements}) for f in v["canonical_formula"]]) if len(v) else float("nan")
        u = v.drop_duplicates("canonical_formula")
        hza_u = np.mean([bool({"Hf", "Zr", "Al"} & {str(e) for e in Composition(f).elements}) for f in u["canonical_formula"]]) if len(u) else float("nan")
        print("stab %.1f gap %.2f: validity %.3f, unique valid %4d, Hf/Zr/Al share of unique %.3f (of draws %.3f)" % (st, gp, len(v) / 6000, len(u), hza_u, hza_draw))
