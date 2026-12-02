"""b1_common.py -- shared code for the b1 model analyses (CVAE-ox and CVAE-full).

Training re-uses the a8 recipe (dgx CompositionCVAE, AdamW lr 1e-3, cosine schedule over
the epochs, grad-norm clip 1.0, batch 128, linear beta warm-up over the first third of the
epochs, property weight 2.0) and the per-dimension free-bits loss a8_loss.cvae_loss_fixed
(through the warm-up wrapper cvae_loss_schedule). CVAE-ox has two schedules (SCHEDULES):
'long' (1,130 epochs, primary arm D) and 'short' (150 epochs, sensitivity). Proposals pass through the unchanged filter C.decode_batch.

Reads results/b0_T_ox.csv and results/b0_known_formulas.csv through b0_common. train() writes
analysis/b1_models/checkpoints/<tag>.pt and <tag>_history.csv; every result file is written by
the calling script.
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
_os.environ.setdefault("OMP_NUM_THREADS", "1")
_os.environ.setdefault("MKL_NUM_THREADS", "1")

import copy  # noqa: E402
import json  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import torch  # noqa: E402
from torch.utils.data import DataLoader  # noqa: E402

import b0_common as B  # noqa: E402  (puts dgx/code, a2, a7, a8 on sys.path)
import a2_common as C  # noqa: E402
import a7_chem_sanity as CS  # noqa: E402
from a8_loss import cvae_loss_fixed  # noqa: E402
from composition_cvae_common import (  # noqa: E402
    COMMON_CERAMIC_ELEMENTS, ArrayDataset, CompositionCVAE, parse_formula,
)

torch.set_num_threads(1)

ROOT = B.ROOT
RESULTS = B.RESULTS
CKPT = ROOT / "analysis" / "b1_models" / "checkpoints"
CKPT.mkdir(parents=True, exist_ok=True)

N_PROP = 20000
LATENT, HIDDEN = 32, 256
EPOCHS, BATCH, LR, PROP_W = 150, 128, 1e-3, 2.0
MIN_COUNT = 5

# Training schedules for CVAE-ox. 'long' is the primary arm D: 1,130 epochs x 21 steps per epoch
# (2,666 train formulas, batch 128) = 23,730 optimiser steps, matching the about 23,700 steps of
# the 150-epoch CVAE-full model. 'short' is the 150-epoch schedule (sensitivity result).
# Each schedule has its own checkpoint tags and result names so neither overwrites the other.
SCHEDULES = {
    "long": dict(epochs=1130, ckpt="oxL", fam_ckpt="oxLfam", arm="D", res="b1_",
                 selected="selected_oxL.json"),
    "short": dict(epochs=150, ckpt="ox", fam_ckpt="oxfam", arm="Dshort", res="b1_short_",
                  selected="selected.json"),
}


def schedule(name: str) -> dict:
    s = dict(SCHEDULES[name]); s["name"] = name
    return s


# ----------------------------------------------------------------------------- data
def ox_vocab(train: pd.DataFrame, min_count: int = MIN_COUNT) -> list[str]:
    """Project rule: elements present in at least min_count train formulas, O always."""
    cnt: dict[str, int] = {}
    for f in train["formula"]:
        for e in parse_formula(f):
            cnt[e] = cnt.get(e, 0) + 1
    v = sorted(e for e, n in cnt.items() if n >= min_count)
    if "O" not in v:
        v.append("O")
    return sorted(v)


def ox_featurize(t: pd.DataFrame, vocab: list[str]):
    idx = {e: i for i, e in enumerate(vocab)}
    comp = np.zeros((len(t), len(vocab)), dtype=np.float32)
    for r, f in enumerate(t["formula"]):
        c = parse_formula(f)
        tot = sum(c.values())
        for e, a in c.items():
            if e in idx:
                comp[r, idx[e]] = a / tot
    cond = t[["u_g"]].to_numpy(dtype=np.float32)
    return np.hstack([comp, cond]).astype(np.float32), cond


# ----------------------------------------------------------------------------- training
A8_WARMUP_CAP = 50   # a8_loss.cvae_loss_fixed: anneal_epochs = max(1, min(50, max_epochs // 2))


def warmup_epochs(max_epochs: int) -> int:
    """Linear beta warm-up over one third of training (50 of 150 epochs in the a8 recipe;
    377 of 1,130 epochs in the long schedule)."""
    return max(1, int(round(max_epochs / 3)))


def cvae_loss_schedule(recon, x, mu, logvar, cdim, epoch, max_epochs, **kw):
    """Thin wrapper around a8_loss.cvae_loss_fixed (unchanged) whose beta warm-up covers
    warmup_epochs(max_epochs) epochs instead of being capped at 50. The a8 function is called
    with max_epochs = 100 (so its anneal length is exactly 50) and the epoch rescaled by
    50 / warmup_epochs, so beta = beta_max * min(1, epoch / warmup_epochs). Every other term
    is computed by the a8 function itself. For max_epochs = 150 the rescaled epoch equals the
    epoch exactly and the loss is identical to the a8 call (checked in b1_check_wrapper.py)."""
    w = warmup_epochs(max_epochs)
    return cvae_loss_fixed(recon, x, mu, logvar, cdim, epoch * A8_WARMUP_CAP / w,
                           2 * A8_WARMUP_CAP, **kw)


def _loss(lam, beta_max):
    def f(recon, x, mu, logvar, cdim, epoch, max_epochs):
        return cvae_loss_schedule(recon, x, mu, logvar, cdim, epoch, max_epochs,
                                  property_weight=PROP_W, beta_max=beta_max, free_bits_per_dim=lam)
    return f


def _loss_a8(lam, beta_max):
    """The original b1 loss (direct a8 call), kept for the equivalence check."""
    def f(recon, x, mu, logvar, cdim, epoch, max_epochs):
        return cvae_loss_fixed(recon, x, mu, logvar, cdim, epoch, max_epochs,
                               property_weight=PROP_W, beta_max=beta_max, free_bits_per_dim=lam)
    return f


def evaluate(model, feats, conds, idx, cdim, f, epoch, max_epochs, seed=None):
    """a8_train.evaluate: per-sample sums of squared error, z sampled by reparameterisation.
    If seed is given the sampling noise is fixed (torch global RNG state is restored)."""
    if seed is not None:
        state = torch.get_rng_state(); torch.manual_seed(seed)
    model.eval()
    dl = DataLoader(ArrayDataset(feats, conds, idx), batch_size=BATCH, shuffle=False)
    t = {"loss": 0.0, "comp": 0.0, "prop": 0.0, "kl": 0.0, "n": 0.0}
    with torch.no_grad():
        for x, c in dl:
            recon, mu, logvar = model(x, c)
            loss, comp, prop, kl = f(recon, x, mu, logvar, cdim, epoch, max_epochs)
            t["loss"] += float(loss); t["comp"] += float(comp)
            t["prop"] += float(prop); t["kl"] += float(kl); t["n"] += x.shape[0]
    if seed is not None:
        torch.set_rng_state(state)
    d = max(1.0, t["n"])
    return {"loss": t["loss"] / d, "composition_mse": t["comp"] / d,
            "property_mse": t["prop"] / d, "kl": t["kl"] / d}


def latent_kl(model, feats, conds, idx) -> dict:
    """Per-dimension KL (nats per sample) of the encoder posterior, averaged over the rows."""
    x = torch.tensor(feats[idx]); c = torch.tensor(conds[idx])
    with torch.no_grad():
        mu, logvar = model.encode(x, c)
    kd = (-0.5 * (1 + logvar - mu.pow(2) - logvar.exp())).mean(0).numpy()
    return {"total_kl_nats": float(kd.sum()), "active_units_0.01": int((kd > 0.01).sum()),
            "active_units_muvar_0.01": int((mu.var(dim=0).numpy() > 0.01).sum()),
            "kl_per_dim_sorted": [float(v) for v in np.sort(kd)[::-1]]}


def train(feats, conds, idx_tr, idx_va, cdim, lam, beta_max, seed, select="val",
          epochs=EPOCHS, tag="", log_every=25, loss_factory=None):
    """Train one model. select='val': keep the epoch with the lowest validation loss
    evaluated at the final beta (beta_max), so the warm-up does not favour early epochs.
    select='final': keep the last epoch (a8_train behaviour)."""
    torch.manual_seed(seed); np.random.seed(seed)
    f = (loss_factory or _loss)(lam, beta_max)
    model = CompositionCVAE(input_dim=feats.shape[1], cond_dim=conds.shape[1],
                            latent_dim=LATENT, hidden_dim=HIDDEN)
    opt = torch.optim.AdamW(model.parameters(), lr=LR)
    sched = torch.optim.lr_scheduler.CosineAnnealingLR(opt, T_max=max(1, epochs))
    dl = DataLoader(ArrayDataset(feats, conds, idx_tr), batch_size=BATCH, shuffle=True)
    hist, best, best_state, best_ep = [], float("inf"), None, 0
    best_val_a8 = float("inf")
    t0 = time.time()
    for ep in range(1, epochs + 1):
        model.train()
        tr = {"loss": 0.0, "comp": 0.0, "kl": 0.0, "n": 0.0}
        for x, c in dl:
            opt.zero_grad(set_to_none=True)
            recon, mu, logvar = model(x, c)
            loss, comp, prop, kl = f(recon, x, mu, logvar, cdim, ep, epochs)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            tr["loss"] += float(loss); tr["comp"] += float(comp); tr["kl"] += float(kl)
            tr["n"] += x.shape[0]
        sched.step()
        va = evaluate(model, feats, conds, idx_va, cdim, f, ep, epochs)          # a8 definition
        va_sel = evaluate(model, feats, conds, idx_va, cdim, f, epochs, epochs, seed=777)
        best_val_a8 = min(best_val_a8, va["loss"])
        if va_sel["loss"] < best:
            best, best_ep = va_sel["loss"], ep
            if select == "val":
                best_state = copy.deepcopy(model.state_dict())
        hist.append({"epoch": ep, "train_loss": tr["loss"] / tr["n"],
                     "train_composition_mse": tr["comp"] / tr["n"], "train_kl": tr["kl"] / tr["n"],
                     "val_loss": va["loss"], "val_loss_at_beta_max": va_sel["loss"],
                     "val_composition_mse": va_sel["composition_mse"], "val_kl": va_sel["kl"]})
        if ep % log_every == 0 or ep == 1:
            print(f"[{tag}] ep {ep} train {tr['loss']/tr['n']:.5f} val@bmax {va_sel['loss']:.5f} "
                  f"val_comp {va_sel['composition_mse']:.5f} val_kl {va_sel['kl']:.3f}", flush=True)
    if select == "val":
        model.load_state_dict(best_state)
        sel_ep = best_ep
    else:
        sel_ep = epochs
    model.eval()
    info = {"selected_epoch": sel_ep, "best_val_loss_at_beta_max": best, "best_val_epoch": best_ep,
            "best_val_loss_a8": best_val_a8, "wall_clock_seconds": time.time() - t0,
            "lambda": lam, "beta_max": beta_max, "train_seed": seed, "epochs": epochs,
            "select": select}
    return model, info, pd.DataFrame(hist)


def save_model(model, info, hist, vocab, tag, cond_names):
    torch.save({"model": model.state_dict(), "info": info, "vocab": vocab,
                "input_dim": model.input_dim, "cond_dim": model.cond_dim,
                "cond_names": cond_names}, CKPT / f"{tag}.pt")
    hist.to_csv(CKPT / f"{tag}_history.csv", index=False)


def load_model(tag):
    ck = torch.load(CKPT / f"{tag}.pt", map_location="cpu", weights_only=False)
    m = CompositionCVAE(input_dim=ck["input_dim"], cond_dim=ck["cond_dim"],
                        latent_dim=LATENT, hidden_dim=HIDDEN)
    m.load_state_dict(ck["model"]); m.eval()
    return m, ck


# ----------------------------------------------------------------------------- generation
def decode(model, n, seed, cond_means, sd=0.30, cond_fixed=None, vocab_len=None):
    """z ~ N(0, I); each condition ~ N(mean, sd) clipped to [0, 1], drawn in column order
    from numpy default_rng(seed) as in a2_common.cvae_decode. Returns composition part."""
    rng = np.random.default_rng(seed)
    torch.manual_seed(seed)
    z = torch.randn(n, LATENT)
    if cond_fixed is not None:
        cond = np.tile(np.asarray(cond_fixed, dtype=np.float32), (n, 1))
    else:
        cond = np.column_stack([np.clip(rng.normal(m, sd, n), 0.0, 1.0) for m in cond_means])
    with torch.no_grad():
        out = model.decode(z, torch.tensor(cond, dtype=torch.float32)).numpy()
    return out[:, :vocab_len].astype(np.float32), cond


def mask_whitelist(dec, vocab):
    keep = np.array([e in COMMON_CERAMIC_ELEMENTS for e in vocab])
    m = dec.copy(); m[:, ~keep] = 0.0
    s = m.sum(1, keepdims=True)
    return np.where(s > 0, m / np.clip(s, 1e-12, None), 0.0).astype(np.float32)


def filt(dec, vocab, top):
    d = C.decode_batch(dec, vocab, top_cations=top)
    d["key"] = [B.formula_key(f) if f else "" for f in d["formula"].astype(str)]
    return d[["key", "valid", "status"]]


_CHEM: dict[str, bool] = {}


def chem_pass(keys) -> dict[str, bool]:
    """Chem-pass (Methods, chemical acceptability check): charge-balanced assignment exists, no open-shell d/f
    cation in it, no forced Ti3+/Sn2+ (a7_chem_sanity.annotate)."""
    new = sorted({k for k in keys if k and k not in _CHEM})
    if new:
        a = CS.annotate(pd.DataFrame({"canonical_formula": new}))
        for k, ok, red, op in zip(a["canonical_formula"], a["balance_assignable"],
                                  a["requires_Ti3_or_Sn2"], a["has_open_shell"]):
            _CHEM[k] = bool(ok) and (red is False or red == False) and not bool(op)  # noqa: E712
    return {k: _CHEM[k] for k in keys if k}


_KNOWN = None


def known():
    global _KNOWN
    if _KNOWN is None:
        _KNOWN = B.known_keys()
    return _KNOWN


def run_stats(d: pd.DataFrame) -> dict:
    v = d[d["valid"]]
    ks = set(v["key"])
    cp = chem_pass(ks)
    nov = {k for k in ks if k not in known()}
    return {"validity": float(d["valid"].mean()), "n_valid": int(len(v)),
            "distinct_valid": len(ks), "distinct_novel": len(nov),
            "distinct_chem_pass": int(sum(cp[k] for k in ks)),
            "selectivity": float(np.mean([cp[k] for k in ks])) if ks else float("nan"),
            "novel_chem_pass": int(sum(cp[k] for k in nov))}


def write_json(path, obj):
    _pl.Path(path).write_text(json.dumps(obj, indent=2))
