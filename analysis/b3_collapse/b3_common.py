"""b3_common.py -- shared paths and model registry for the latent-collapse diagnostics.

All models here are Composition-CVAEs trained on the full table T_full (25,148 records,
seed-42 80/10/10 row split, 77-element vocabulary, two conditions) with the a8 training
code. Existing checkpoints come from analysis/a8_retrain/checkpoints; new ones are written
by b3_train.py to analysis/b3_collapse/checkpoints.
Model tags that contain 'buggy' denote the batch-total KL floor (the --loss value of
a8_train.py); the tags are kept because the checkpoint file names are built from them.
Reads nothing and writes nothing itself.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys

_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
ROOT = _pl.Path(_CCID_ROOT)
RESULTS = ROOT / "results"
B3_DIR = ROOT / "analysis" / "b3_collapse"
B3_CKPT = B3_DIR / "checkpoints"
A8_CKPT = ROOT / "analysis" / "a8_retrain" / "checkpoints"
DEPOSITED_CKPT = ROOT / "dgx" / "outputs_dgx" / "composition_cvae_checkpoint.pt"
DEPOSITED_HIST = ROOT / "dgx" / "outputs_dgx" / "composition_cvae_history.csv"

for _p in ("analysis/b0_data", "dgx/code", "analysis/a2_generative", "analysis/a8_retrain",
           "analysis/b3_collapse"):
    _q = str(ROOT / _p)
    if _q not in sys.path:
        sys.path.insert(0, _q)

BATCH_SIZE = 128
FREE_BITS_TOTAL = 16.0          # 0.5 * latent_dim in composition_cvae_common.cvae_loss
FIXED_COND = (0.9, 0.8)         # (stability utility, gap utility)

# Model registry: tag -> (floor type, floor value, beta_max, init seed, condition mode, ckpt dir)
# floor: "none" (per-dimension floor 0), "batch_total" (16-nat clamp on the batch sum),
#        "per_dim" (per-dimension free bits lambda).
MODELS = [
    # existing single-seed runs (init seed 42 = split seed in a8_train.py)
    dict(tag="buggy_b0.1",  floor="batch_total", lam=float("nan"), beta=0.1,  seed=42, cond="normal", src="a8"),
    dict(tag="fb0.0_b0.1",  floor="none",        lam=0.0,          beta=0.1,  seed=42, cond="normal", src="a8"),
    dict(tag="fb0.0_b0.01", floor="none",        lam=0.0,          beta=0.01, seed=42, cond="normal", src="a8"),
    dict(tag="fb0.5_b0.1",  floor="per_dim",     lam=0.5,          beta=0.1,  seed=42, cond="normal", src="a8"),
    dict(tag="fb0.5_b0.01", floor="per_dim",     lam=0.5,          beta=0.01, seed=42, cond="normal", src="a8"),
    # new runs (b3_train.py, split seed fixed at 42, init seed varied)
    dict(tag="b3_buggy_b0.01_s42",  floor="batch_total", lam=float("nan"), beta=0.01, seed=42, cond="normal", src="b3"),
    dict(tag="b3_fb0.0_b0.1_s1",    floor="none",    lam=0.0, beta=0.1,  seed=1, cond="normal", src="b3"),
    dict(tag="b3_fb0.0_b0.1_s2",    floor="none",    lam=0.0, beta=0.1,  seed=2, cond="normal", src="b3"),
    dict(tag="b3_fb0.0_b0.01_s1",   floor="none",    lam=0.0, beta=0.01, seed=1, cond="normal", src="b3"),
    dict(tag="b3_fb0.0_b0.01_s2",   floor="none",    lam=0.0, beta=0.01, seed=2, cond="normal", src="b3"),
    dict(tag="b3_fb0.5_b0.01_s1",   floor="per_dim", lam=0.5, beta=0.01, seed=1, cond="normal", src="b3"),
    dict(tag="b3_fb0.5_b0.01_s2",   floor="per_dim", lam=0.5, beta=0.01, seed=2, cond="normal", src="b3"),
    dict(tag="b3_uncond_fb0.0_b0.1_s42", floor="none", lam=0.0, beta=0.1, seed=42, cond="zero",  src="b3"),
    dict(tag="b3_noisy_fb0.0_b0.1_s42",  floor="none", lam=0.0, beta=0.1, seed=42, cond="noisy", src="b3"),
]


def ckpt_path(m: dict) -> _pl.Path:
    d = A8_CKPT if m["src"] == "a8" else B3_CKPT
    return d / f"{m['tag']}_checkpoint.pt"


def history_path(m: dict) -> _pl.Path:
    d = A8_CKPT if m["src"] == "a8" else B3_CKPT
    return d / f"{m['tag']}_history.csv"


def test_metrics_path(m: dict) -> _pl.Path:
    d = A8_CKPT if m["src"] == "a8" else B3_CKPT
    return d / f"{m['tag']}_test_metrics.json"
