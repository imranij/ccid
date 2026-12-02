"""b7_figS4_training.py -- Supplementary figure on training curves (fig:si-training).

CVAE-ox at the selected configuration (lambda = 1.0, beta_max = 0.01), five training seeds
under each schedule: 1,130 epochs (tags oxL_*) and 150 epochs (tags ox_*). Both schedules use
the 2,666 train formulas with batch 128, i.e. 21 optimiser steps per epoch, so the step
after epoch e is 21 e.
(a) validation composition error against step over the whole 1,130-epoch schedule;
(b) the same over the first 3,150 steps (the whole 150-epoch schedule);
(c) validation KL (nats, summed over the 32 latent dimensions) against step.
Both validation quantities are evaluated at beta_max (history columns val_composition_mse,
val_kl). Markers: selected checkpoint of each seed (lowest validation loss at beta_max).
Horizontal line in (a) and (b): error of the constant predictor (mean train composition)
on the validation split.

Inputs: analysis/b1_models/checkpoints/{oxL,ox}_fb1.0_b0.01_s{0..4}_history.csv,
        results/b1_ox_models.csv (selected_epoch, mean_predictor_val_mse),
        results/b1_short_ox_models.csv (selected_epoch).
Output: rev3/figs/figS4_training.pdf
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import math
import sys
sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))

import pandas as pd

import b7_data_common as C
import b7_style as S

C.setup()
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FuncFormatter, MultipleLocator

CK = C.ROOT / "analysis" / "b1_models" / "checkpoints"
N_TRAIN, BATCH = 2666, 128
SPE = math.ceil(N_TRAIN / BATCH)
assert SPE == 21

lm = C.read("b1_ox_models.csv")
lm = lm[(lm.arm == "D") & (lm.schedule == "long")]
sm = C.read("b1_short_ox_models.csv")
sm = sm[(sm.lam.astype(float) == 1.0) & (sm.beta_max.astype(float) == 0.01)]
assert len(lm) == 5 and len(sm) == 5
const_val = float(lm.mean_predictor_val_mse.astype(float).unique().item())
SEL = {"long": dict(zip(lm.train_seed.astype(int), lm.selected_epoch.astype(int))),
       "short": dict(zip(sm.train_seed.astype(int), sm.selected_epoch.astype(int)))}

SCHED = {
    "long": dict(prefix="oxL", epochs=1130, color=S.NAVY, lw=0.8, marker="^", mfc=S.NAVY, ms=4.6,
                 label="1,130 epochs (step-matched schedule)"),
    "short": dict(prefix="ox", epochs=150, color=S.GREY, lw=0.8, marker="s", mfc="white", ms=4.0,
                  label="150 epochs"),
}

hist = {}
for k, sc in SCHED.items():
    for s in range(5):
        h = pd.read_csv(CK / f"{sc['prefix']}_fb1.0_b0.01_s{s}_history.csv")
        assert len(h) == sc["epochs"]
        h["step"] = h.epoch * SPE
        hist[(k, s)] = h

fig, axes = plt.subplots(1, 3, figsize=(S.WIDTH_IN, 70 * S.MM))
fig.subplots_adjust(left=0.075, right=0.99, top=0.91, bottom=0.31, wspace=0.36)
thousands = FuncFormatter(lambda v, _p: f"{v:,.0f}")


def draw(ax, col, xmax):
    for k in ("short", "long"):  # long on top
        sc = SCHED[k]
        for s in range(5):
            h = hist[(k, s)]
            h = h[h.step <= xmax]
            ax.plot(h.step, h[col], color=sc["color"], lw=sc["lw"], alpha=0.9, zorder=3 if k == "long" else 2)
            e = SEL[k][s]
            if e * SPE <= xmax:
                r = hist[(k, s)].loc[hist[(k, s)].epoch == e].iloc[0]
                ax.plot([r.step], [r[col]], ls="none", marker=sc["marker"], ms=sc["ms"], mfc=sc["mfc"],
                        mec=sc["color"], mew=0.8, zorder=5)


for ax, xmax in zip(axes[:2], (1130 * SPE, 150 * SPE)):
    ax.axhline(const_val, color=S.SLATE, lw=0.9, ls=(0, (4, 2)), zorder=1)
    draw(ax, "val_composition_mse", xmax)
    ax.set_ylim(0, 0.10)
    ax.yaxis.set_major_locator(MultipleLocator(0.02))
    ax.set_ylabel("Validation composition error")
    ax.set_xlim(0, xmax)
axes[0].text(1130 * SPE * 0.98, const_val + 0.002, f"constant predictor, {const_val:.4f}",
             ha="right", va="bottom", fontsize=8, color=S.SLATE)
axes[0].xaxis.set_major_locator(MultipleLocator(5000))
axes[1].xaxis.set_major_locator(MultipleLocator(1000))

ax = axes[2]
draw(ax, "val_kl", 1130 * SPE)
ax.set_xlim(0, 1130 * SPE)
ax.set_ylim(0, 60)
ax.yaxis.set_major_locator(MultipleLocator(10))
ax.xaxis.set_major_locator(MultipleLocator(5000))
ax.set_ylabel("Validation KL (nats)")

for ax, ch in zip(axes, "abc"):
    ax.xaxis.set_major_formatter(thousands)
    ax.set_xlabel("Optimiser step")
    C.letter(fig, ax, ch, dx_mm=13)

lines = [Line2D([], [], color=SCHED[k]["color"], lw=1.0, label=SCHED[k]["label"]) for k in ("long", "short")]
marks = [Line2D([], [], ls="none", marker=SCHED[k]["marker"], ms=SCHED[k]["ms"], mfc=SCHED[k]["mfc"],
                mec=SCHED[k]["color"], mew=0.8, label=f"selected checkpoint, {SCHED[k]['label'].split(' (')[0]}")
         for k in ("long", "short")]
const = Line2D([], [], color=S.SLATE, lw=0.9, ls=(0, (4, 2)), label="constant predictor (validation split)")
# column-major order with ncol=3: (line long, line short), (mark long, mark short), (const)
fig.legend(handles=[lines[0], lines[1], marks[0], marks[1], const], loc="lower center", ncol=3,
           bbox_to_anchor=(0.5, 0.0), fontsize=8.5, columnspacing=1.4, handlelength=2.2)

print("[b7] constant predictor (validation):", const_val)
print("[b7] selected epochs:", SEL)
C.save(fig, "figS4_training.pdf")
