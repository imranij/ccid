"""b1_check_wrapper.py -- checks of the beta warm-up wrapper b1_common.cvae_loss_schedule.

1. Loss-level check: for max_epochs = 150 and every epoch 1..150 (and the evaluation call at
   epoch = max_epochs), the wrapper returns tensors identical to a direct call of
   a8_loss.cvae_loss_fixed on the same random inputs (torch.equal on loss and its terms).
2. Warm-up length: beta / beta_max at selected epochs for max_epochs = 150 and 1,130.
3. Training-level check: training seed 0 of the selected 150-epoch configuration
   (lambda 1.0, beta_max 0.01) is retrained with the wrapper and with the direct a8 loss
   (nothing saved) and compared with the stored checkpoint ox_fb1.0_b0.01_s0.pt
   (selected epoch, best validation loss, parameters).
Output: results/b1_wrapper_check.json
"""
from __future__ import annotations
import torch
import b1_common as M
from b1_ox_grid import ox_data


def main():
    out = {}
    g = torch.Generator().manual_seed(0)
    B_, V = 128, 74
    x = torch.rand(B_, V, generator=g); recon = torch.rand(B_, V, generator=g)
    mu = torch.randn(B_, 32, generator=g); logvar = torch.randn(B_, 32, generator=g) * 0.3
    mism = []
    for lam, bmax in [(1.0, 0.01), (0.1, 0.1), (0.25, 0.1)]:
        fa, fw = M._loss_a8(lam, bmax), M._loss(lam, bmax)
        for ep in range(1, 151):
            a = fa(recon, x, mu, logvar, 73, ep, 150); w = fw(recon, x, mu, logvar, 73, ep, 150)
            if not all(torch.equal(u, v) for u, v in zip(a, w)):
                mism.append([lam, bmax, ep])
    out["loss_identical_epochs_1_150_three_configs"] = len(mism) == 0
    out["loss_mismatches"] = mism

    # beta implied by the wrapper: loss difference between beta and beta=0 relative to beta_max
    def beta_ratio(ep, E):
        f1 = M._loss(1.0, 0.01); f0 = M._loss(1.0, 0.0)
        l1 = f1(recon, x, mu, logvar, 73, ep, E)[0]; l0 = f0(recon, x, mu, logvar, 73, ep, E)[0]
        kt = B_ * torch.clamp((-0.5 * (1 + logvar - mu.pow(2) - logvar.exp())).mean(0), min=1.0).sum()
        return float((l1 - l0) / (0.01 * kt))
    out["warmup_epochs"] = {"150": M.warmup_epochs(150), "1130": M.warmup_epochs(1130)}
    out["beta_over_beta_max"] = {
        "150": {str(e): round(beta_ratio(e, 150), 6) for e in (1, 25, 49, 50, 51, 150)},
        "1130": {str(e): round(beta_ratio(e, 1130), 6) for e in (1, 50, 188, 376, 377, 378, 1130)},
    }

    # training-level check
    t, vocab, feats, conds, idx = ox_data()
    V = len(vocab)
    ref, ck = M.load_model("ox_fb1.0_b0.01_s0")
    res = {"stored": {"selected_epoch": ck["info"]["selected_epoch"],
                      "best_val_loss_at_beta_max": ck["info"]["best_val_loss_at_beta_max"]}}
    for name, lf in (("wrapper", M._loss), ("a8_direct", M._loss_a8)):
        m, info, _ = M.train(feats, conds, idx["train"], idx["val"], V, 1.0, 0.01, 0, select="val",
                             epochs=150, tag=f"check_{name}", log_every=1000, loss_factory=lf)
        same = all(torch.equal(m.state_dict()[k], ref.state_dict()[k]) for k in ref.state_dict())
        res[name] = {"selected_epoch": info["selected_epoch"],
                     "best_val_loss_at_beta_max": info["best_val_loss_at_beta_max"],
                     "parameters_identical_to_stored_checkpoint": bool(same)}
    out["training_check_seed0_lambda1_beta0.01_150_epochs"] = res
    M.write_json(M.RESULTS / "b1_wrapper_check.json", out)
    import json
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
