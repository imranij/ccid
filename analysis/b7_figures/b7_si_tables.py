"""b7_si_tables.py -- table bodies and the number sheet for the two Supplementary sections
on latent-collapse diagnostics and the exploratory energetic screen.

Reads only existing b3 and b4 result files (no training, no relaxation) and writes

  rev3/si/tab_si_collapse.tex               booktabs body, two-factor collapse table
  rev3/si/tab_si_energetics.tex             booktabs body, stratified decomposition energies
  rev3/si/tab_si_energetics_protocol.tex    booktabs body, sample and protocol facts
  results/b7_si_numbers.csv                 every number quoted in the two sections, with
                                            the source file and column it comes from

The rev3 folder defaults to <repo>/../../rev3 and can be set with REV3_ROOT.
"""
from __future__ import annotations

import os as _os, pathlib as _pl
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
import json
import os

for _v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd

ROOT = _pl.Path(_CCID_ROOT)
RES = ROOT / "results"
REV3 = _pl.Path(os.environ.get("REV3_ROOT") or (ROOT.parent / "rev3"))
SI = REV3 / "si"

NUMS: list[dict] = []


def note(name, value, src, col):
    NUMS.append({"name": name, "value": value, "file": src, "column": col})
    return value


# ---------------------------------------------------------------- collapse
cells = pd.read_csv(RES / "b3_collapse_cells.csv").set_index("cell")
per_model = pd.read_csv(RES / "b3_collapse_table.csv").set_index("tag")
clamp = json.loads((RES / "b3_clamp_summary.json").read_text())


def pm(c, col, fmt, scale=1.0):
    m = cells.loc[c, col + "_mean"] * scale
    s = cells.loc[c, col + "_sd"] * scale if col + "_sd" in cells.columns else np.nan
    if cells.loc[c, "n_seeds"] > 1 and np.isfinite(s):
        return f"${fmt.format(m)} \\pm {fmt.format(s)}$"
    return f"${fmt.format(m)}$"


def agg(c):
    m = cells.loc[c, "agg_post_kl_moment_mean"]
    if m < 0.0005:
        return "$<0.001$"
    return pm(c, "agg_post_kl_moment", "{:.3f}")


def au(c):
    a = cells.loc[c, "au_kl_0.01_mean"]; b = cells.loc[c, "au_kl_lambda+0.01_mean"]
    return f"{a:.0f} / {b:.0f}"


FLOOR_LABEL = {"none": "None", "batch_total": "Batch total, 16 nats", "per_dim": r"Per dimension, $\lambda = 0.5$"}
GROUPS = [
    (r"$\beta_{\max} = 0.1$, conditional", [("none|0.1|normal", "None"), ("batch_total|0.1|normal", "Batch total"),
                                           ("per_dim|0.1|normal", "Per dimension")]),
    (r"$\beta_{\max} = 0.01$, conditional", [("none|0.01|normal", "None"), ("batch_total|0.01|normal", "Batch total"),
                                            ("per_dim|0.01|normal", "Per dimension")]),
    (r"$\beta_{\max} = 0.1$, no floor, condition altered in training", [("none|0.1|zero", "Condition removed"),
                                                              ("none|0.1|noisy", "Noisy condition")]),
    (r"$\beta_{\max} = 0.1$, checkpoint trained on a GPU", [("deposited", "Batch total")]),
]
lines = [r"\toprule",
         r"KL floor & Seeds & KL & Active units & Responsive & Decoder s.d. & Aggregate & Distinct \\",
         r" & & (nats) & 0.01 / $\lambda$+0.01 & coordinates & ($10^{-3}$) & KL (nats) & valid \\",
         r"\midrule"]
for gi, (head, rows) in enumerate(GROUPS):
    if gi:
        lines.append(r"\addlinespace")
    lines.append(rf"\multicolumn{{8}}{{l}}{{\emph{{{head}}}}} \\")
    for c, lab in rows:
        n = int(cells.loc[c, "n_seeds"])
        dv = cells.loc[c, "distinct_valid_top4_mean"]; dvs = cells.loc[c, "distinct_valid_top4_sd"]
        dvt = f"${dv:,.0f} \\pm {dvs:,.0f}$".replace(",", "{,}") if n > 1 else f"${dv:,.0f}$".replace(",", "{,}")
        lines.append(" & ".join([
            lab, str(n), pm(c, "kl_total_train", "{:.3f}" if cells.loc[c, "kl_total_train_mean"] < 10 else "{:.2f}"), au(c),
            f"{cells.loc[c, 'decoder_dims_sd_gt_1e-4_mean']:.0f}",
            pm(c, "decoder_sd_over_z", "{:.2f}", 1e3),
            agg(c), dvt]) + r" \\")
lines.append(r"\bottomrule")
(SI / "tab_si_collapse.tex").write_text(
    "\\setlength{\\tabcolsep}{2.5pt}\n\\begin{tabular}{lrrcrrrr}\n" + "\n".join(lines) + "\n\\end{tabular}\n")

S = "results/b3_clamp_summary.json"
g = clamp["runs"]["batch_floor_b0.1_dgx"]; cpu = clamp["runs"]["batch_floor_b0.1_cpu"]; b001 = clamp["runs"]["batch_floor_b0.01_cpu"]
note("floor nats per batch", clamp["floor_nats_per_batch"], S, "floor_nats_per_batch")
note("batch size", clamp["batch_size"], S, "batch_size")
note("per-sample KL at which a full batch hits the floor", clamp["per_sample_kl_at_which_full_batch_hits_floor"], S, "per_sample_kl_at_which_full_batch_hits_floor")
note("training records", clamp["n_train"], S, "n_train")
note("full batches per epoch", clamp["n_full_batches_per_epoch"], S, "n_full_batches_per_epoch")
note("last batch size", clamp["last_batch_size"], S, "last_batch_size")
note("per-sample KL at which last batch hits floor", round(clamp["per_sample_kl_at_which_last_batch_hits_floor"], 3), S, "per_sample_kl_at_which_last_batch_hits_floor")
note("GPU run: min epoch-mean KL per full batch", round(g["min_train_kl_per_full_batch"], 1), S, "runs.batch_floor_b0.1_dgx.min_train_kl_per_full_batch")
note("GPU run: epoch of min", g["epoch_of_min"], S, "runs.batch_floor_b0.1_dgx.epoch_of_min")
note("GPU run: final KL per full batch", round(g["final_train_kl_per_full_batch"], 1), S, "runs.batch_floor_b0.1_dgx.final_train_kl_per_full_batch")
note("GPU run: epochs (of 150) with mean below floor", g["epochs_full_batch_mean_below_floor"], S, "runs.batch_floor_b0.1_dgx.epochs_full_batch_mean_below_floor")
note("CPU run: min epoch-mean KL per full batch", round(cpu["min_train_kl_per_full_batch"], 1), S, "runs.batch_floor_b0.1_cpu.min_train_kl_per_full_batch")
note("CPU run: epochs with mean below floor", cpu["epochs_full_batch_mean_below_floor"], S, "runs.batch_floor_b0.1_cpu.epochs_full_batch_mean_below_floor")
note("first epoch last-batch estimate below floor", g["first_epoch_last_batch_est_below_floor"], S, "runs.batch_floor_b0.1_dgx.first_epoch_last_batch_est_below_floor")
note("epochs last-batch estimate below floor", g["epochs_last_batch_est_below_floor"], S, "runs.batch_floor_b0.1_dgx.epochs_last_batch_est_below_floor")
note("GPU checkpoint: simulated full-batch share below floor (%)", round(100 * g["final_checkpoint_per_batch"]["full_batch_share_below_floor"], 2), S, "runs.batch_floor_b0.1_dgx.final_checkpoint_per_batch.full_batch_share_below_floor")
note("CPU checkpoint: simulated full-batch share below floor (%)", round(100 * cpu["final_checkpoint_per_batch"]["full_batch_share_below_floor"], 2), S, "runs.batch_floor_b0.1_cpu.final_checkpoint_per_batch.full_batch_share_below_floor")
note("simulated full batches", g["final_checkpoint_per_batch"]["n_full_batches_simulated"], S, "final_checkpoint_per_batch.n_full_batches_simulated")
note("beta_max 0.01 batch floor: min KL per full batch", round(b001["min_train_kl_per_full_batch"], 1), S, "runs.batch_floor_b0.01_cpu.min_train_kl_per_full_batch")
note("beta_max 0.01 batch floor: epochs last batch below", b001["epochs_last_batch_est_below_floor"], S, "runs.batch_floor_b0.01_cpu.epochs_last_batch_est_below_floor")

C3 = "results/b3_collapse_cells.csv"
for c in ["none|0.1|normal", "batch_total|0.1|normal", "per_dim|0.1|normal", "none|0.01|normal",
          "batch_total|0.01|normal", "per_dim|0.01|normal", "none|0.1|zero", "none|0.1|noisy", "deposited"]:
    for col in ["kl_total_train", "au_kl_0.01", "au_kl_lambda+0.01", "decoder_dims_sd_gt_1e-4", "decoder_sd_over_z",
                "agg_post_kl_moment", "distinct_valid_top4", "test_composition_mse"]:
        note(f"{c} {col} mean", float(cells.loc[c, col + "_mean"]), C3, f"{col}_mean (row {c})")
    note(f"{c} n_seeds", int(cells.loc[c, "n_seeds"]), C3, f"n_seeds (row {c})")
note("per_dim|0.01 distinct_valid_top4 sd", float(cells.loc["per_dim|0.01|normal", "distinct_valid_top4_sd"]), C3, "distinct_valid_top4_sd")
note("none|0.1 KL sd", float(cells.loc["none|0.1|normal", "kl_total_train_sd"]), C3, "kl_total_train_sd")

T3 = "results/b3_collapse_table.csv"
pd_tags = ["fb0.5_b0.1", "fb0.5_b0.01", "b3_fb0.5_b0.01_s1", "b3_fb0.5_b0.01_s2"]
kd = np.concatenate([json.loads(per_model.loc[t, "kl_per_dim_sorted"]) for t in pd_tags])
note("per-dim floor models: min KL per dimension", round(float(kd.min()), 2), T3, "kl_per_dim_sorted (4 per-dimension models)")
note("per-dim floor models: max KL per dimension", round(float(kd.max()), 2), T3, "kl_per_dim_sorted (4 per-dimension models)")
for t in pd_tags + ["fb0.0_b0.1", "fb0.0_b0.01"]:
    note(f"{t} distinct_valid_top4", int(per_model.loc[t, "distinct_valid_top4"]), T3, "distinct_valid_top4")
ratio = cells.loc["per_dim|0.01|normal", "decoder_sd_over_z_mean"] / cells.loc["none|0.1|normal", "decoder_sd_over_z_mean"]
note("decoder s.d. over z, per-dim beta 0.01 / none beta 0.1", round(float(ratio), 1), C3, "decoder_sd_over_z_mean ratio")
coll = ["deposited", "buggy_b0.1", "fb0.0_b0.1", "b3_fb0.0_b0.1_s1", "b3_fb0.0_b0.1_s2", "fb0.0_b0.01",
        "b3_buggy_b0.01_s42", "b3_fb0.0_b0.01_s1", "b3_fb0.0_b0.01_s2"]
note("collapsed conditional models: min decoder s.d. over condition", round(float(per_model.loc[coll, "decoder_sd_over_cond"].min()), 3), T3, "decoder_sd_over_cond")
note("collapsed conditional models: max decoder s.d. over condition", round(float(per_model.loc[coll, "decoder_sd_over_cond"].max()), 3), T3, "decoder_sd_over_cond")
note("collapsed models: max moment aggregate KL", float(per_model.loc[coll, "agg_post_kl_moment"].max()), T3, "agg_post_kl_moment")
note("unconditional control distinct decoded", int(per_model.loc["b3_uncond_fb0.0_b0.1_s42", "distinct_decoded_top4"]), T3, "distinct_decoded_top4")
coll01 = ["deposited", "buggy_b0.1", "fb0.0_b0.1", "b3_fb0.0_b0.1_s1", "b3_fb0.0_b0.1_s2"]
v = per_model.loc[coll01, "validity_top4"]
note("collapsed beta 0.1 models validity min", float(v.min()), T3, "validity_top4"); note("collapsed beta 0.1 models validity max", float(v.max()), T3, "validity_top4")
kls = cells.loc[["none|0.1|normal", "none|0.01|normal", "per_dim|0.01|normal"], "kl_total_train_sd"]
note("largest KL s.d. among replicated cells", round(float(kls.max()), 3), C3, "kl_total_train_sd")

# ---------------------------------------------------------------- energetics
POP = {"A": "Uniform relabelling", "B": "Frequency relabelling", "C": "Ion substitution",
       "D": "CVAE-full", "CVAE_dep": "Batch floor"}
ARMS = ["A", "B", "C", "D", "CVAE_dep"]
st = pd.read_csv(RES / "b4_stratified.csv")


def med(r):
    f = lambda x: f"{x:.3f}".replace("-", "$-$")
    return f"{f(r['median'])} [{f(r['q25'])}, {f(r['q75'])}]"


def share(r):
    return f"{100 * r['share_le0']:.0f} ({100 * r['wilson_lo']:.0f}--{100 * r['wilson_hi']:.0f})"


STRATA = [("all", "all", "All"), ("best_structure_source", "prototype", "Prototype best"),
          ("best_structure_source", "random", "Random best"), ("known_in_T_full", "known", "Known"),
          ("known_in_T_full", "novel", "Novel")]
lines = [r"\toprule",
         r" & & \multicolumn{2}{c}{CHGNet} & \multicolumn{2}{c}{MACE-MP-0} \\",
         r"\cmidrule(lr){3-4}\cmidrule(lr){5-6}",
         r"Stratum & $n$ & Median [IQR] & \% $\le 0$ (95\% CI) & Median [IQR] & \% $\le 0$ (95\% CI) \\",
         r"\midrule"]
for ai, a in enumerate(ARMS):
    if ai:
        lines.append(r"\addlinespace")
    strata = list(STRATA)
    if a == "C":
        strata += [("n_cations", "1", "1 cation"), ("n_cations", "2", "2 cations"), ("n_cations", "3", "3 cations")]
    for si, (s, lev, lab) in enumerate(strata):
        rc = st[(st.arm == a) & (st.stratum == s) & (st.level.astype(str) == lev) & (st.potential == "chgnet")].iloc[0]
        rm = st[(st.arm == a) & (st.stratum == s) & (st.level.astype(str) == lev) & (st.potential == "mace")].iloc[0]
        assert rc["n"] == rm["n"]
        if si == 0:
            lines.append(rf"\multicolumn{{6}}{{l}}{{\emph{{{POP[a]}}}}} \\")
        lines.append(" & ".join([lab, str(int(rc["n"])), med(rc), share(rc), med(rm), share(rm)]) + r" \\")
        for pot, r in (("chgnet", rc), ("mace", rm)):
            for col in ("n", "median", "k_le0", "share_le0", "wilson_lo", "wilson_hi"):
                note(f"{a} {s}={lev} {pot} {col}", float(r[col]), "results/b4_stratified.csv", f"{col} (arm {a}, {s}={lev}, {pot})")
lines.append(r"\bottomrule")
(SI / "tab_si_energetics.tex").write_text(
    "\\setlength{\\tabcolsep}{4pt}\n\\begin{tabular}{lrlrlr}\n" + "\n".join(lines) + "\n\\end{tabular}\n")

comp = pd.read_csv(RES / "b4_sample_composition.csv")
cv = lambda a, q: float(comp[(comp.arm == a) & (comp.quantity == q)]["value"].iloc[0])
proto = pd.read_csv(RES / "b4_protocol_counts.csv").set_index("arm")
search = pd.read_csv(RES / "b4_search_uncertainty.csv").set_index("arm")
RUNS = {"A": "1", "B": "1", "C": "5, pooled", "D": "5, pooled", "CVAE_dep": "1"}
lines = [r"\toprule",
         r"Sample & Runs & Pool & Eligible & $n$ & Known & Prototype & Best converged \\",
         r" & & & (\% of pool) & & & available & CHGNet / MACE \\",
         r"\midrule"]
for a in ARMS:
    pool = int(cv(a, "n_unique_valid_pool")); el = int(cv(a, "n_eligible_14_cation")); sh = cv(a, "share_pool_eligible_14_cation")
    n = int(cv(a, "n_candidates")); kn = int(cv(a, "k_known_T_full"))
    pa = float(search.loc[a, "share_with_prototype"]); k_pa = int(round(pa * n))
    bc = int(proto.loc[a, "best_converged_k_chgnet"]); bm = int(proto.loc[a, "best_converged_k_mace"])
    elig = f"{el:,} ({100 * sh:.1f})".replace(",", "{,}")
    lines.append(" & ".join([POP[a], RUNS[a], f"{pool:,}".replace(",", "{,}"), elig, str(n), str(kn), str(k_pa),
                             f"{bc} / {bm}"]) + r" \\")
    B4C = "results/b4_sample_composition.csv"
    note(f"{a} pool distinct valid", pool, B4C, "value (quantity n_unique_valid_pool)")
    note(f"{a} eligible", el, B4C, "value (quantity n_eligible_14_cation)")
    note(f"{a} eligible share %", round(100 * sh, 1), B4C, "value (quantity share_pool_eligible_14_cation)")
    note(f"{a} n analysed", n, B4C, "value (quantity n_candidates)")
    note(f"{a} known", kn, B4C, "value (quantity k_known_T_full)")
    note(f"{a} with prototype hypothesis", k_pa, "results/b4_search_uncertainty.csv", "share_with_prototype x n")
    note(f"{a} best converged CHGNet", bc, "results/b4_protocol_counts.csv", "best_converged_k_chgnet")
    note(f"{a} best converged MACE", bm, "results/b4_protocol_counts.csv", "best_converged_k_mace")
    for q in ("k_n_cations_1", "k_n_cations_2", "n_distinct_families"):
        note(f"{a} {q}", cv(a, q), B4C, f"value (quantity {q})")
lines.append(r"\bottomrule")
(SI / "tab_si_energetics_protocol.tex").write_text(
    "\\setlength{\\tabcolsep}{3.5pt}\n\\begin{tabular}{llrrrrrr}\n" + "\n".join(lines) + "\n\\end{tabular}\n")

P = "results/b4_protocol_counts.csv"
for col in ("chgnet_relaxations_as_run", "chgnet_relaxations_rebuilt_spinel", "mace_relaxations_as_run",
            "mace_relaxations_rebuilt_spinel", "reference_relaxations_chgnet", "reference_relaxations_mace",
            "mace_seedstart_discarded", "n_misbuilt_hypotheses"):
    note(f"TOTAL {col}", float(proto.loc["TOTAL", col]), P, col)
for a in ARMS:
    for col in ("chgnet_hyp_converged_share_all", "chgnet_hyp_at_step_cap_share", "n_candidates_relaxed"):
        note(f"{a} {col}", float(proto.loc[a, col]), P, col)
ca = proto.loc[ARMS, "chgnet_hyp_converged_share_all"]
note("CHGNet hypotheses converged, min over populations", round(float(ca.min()), 2), P, "chgnet_hyp_converged_share_all")
note("CHGNet hypotheses converged, max over populations", round(float(ca.max()), 2), P, "chgnet_hyp_converged_share_all")

U = "results/b4_search_uncertainty.csv"
for a in ARMS:
    for col in ("n_hyp_min", "n_hyp_median", "n_hyp_max", "spread_median", "spread_max", "k_gap_lt_0p02_distinct",
                "k_best_is_prototype", "k_best_not_converged", "share_best_not_converged",
                "share_best_not_converged_lo", "share_best_not_converged_hi"):
        note(f"{a} {col}", float(search.loc[a, col]), U, col)
note("spread median, min over populations", round(float(search.loc[ARMS, "spread_median"].min()), 2), U, "spread_median")
note("spread median, max over populations", round(float(search.loc[ARMS, "spread_median"].max()), 2), U, "spread_median")
note("spread max, max over populations", round(float(search.loc[ARMS, "spread_max"].max()), 2), U, "spread_max")
note("best and second best within 0.02 (distinct), min", int(search.loc[ARMS, "k_gap_lt_0p02_distinct"].min()), U, "k_gap_lt_0p02_distinct")
note("best and second best within 0.02 (distinct), max", int(search.loc[ARMS, "k_gap_lt_0p02_distinct"].max()), U, "k_gap_lt_0p02_distinct")

X = "results/b4_cross_potential.csv"
cp = pd.read_csv(RES / "b4_cross_potential.csv")
ca = cp[cp.stratum == "all"].set_index("arm")
for a in ARMS:
    for col in ("n", "mean_diff", "MAD", "max_abs", "sign_agreement", "k_le0_both", "spearman"):
        note(f"{a} cross {col}", float(ca.loc[a, col]), X, f"{col} (stratum all)")
for k, f in (("MAD", "MAD"), ("sign_agreement", "sign agreement"), ("spearman", "Spearman"), ("mean_diff", "mean diff")):
    note(f"cross {f} min", round(float(ca.loc[ARMS, k].min()), 3), X, f"{k} (stratum all)")
    note(f"cross {f} max", round(float(ca.loc[ARMS, k].max()), 3), X, f"{k} (stratum all)")
for s in ("prototype", "random"):
    m = cp[cp.stratum == s]["MAD"]
    note(f"cross MAD {s} min", round(float(m.min()), 3), X, f"MAD (stratum {s})")
    note(f"cross MAD {s} max", round(float(m.max()), 3), X, f"MAD (stratum {s})")

R = "results/b4_repeat_formulas.csv"
rep = pd.read_csv(RES / "b4_repeat_formulas.csv")
note("formulas relaxed in two samples", len(rep), R, "rows")
both_py = rep[rep.best_tags.str.split(";").apply(lambda t: all(x.startswith("pyxtal") for x in t))]
note("pairs where a random structure won both times", len(both_py), R, "best_tags")
note("their median CHGNet difference", round(float(both_py.dE_chgnet_range.median()), 3), R, "dE_chgnet_range")
note("their max CHGNet difference", round(float(both_py.dE_chgnet_range.max()), 3), R, "dE_chgnet_range")
vals = rep.dE_chgnet_values.str.split(";").apply(lambda t: [float(x) for x in t])
flip = vals.apply(lambda t: (min(t) <= 0) != (max(t) <= 0))
note("formulas changing sign", int(flip.sum()), R, "dE_chgnet_values")
proto_both = rep[rep.best_tags.str.split(";").apply(lambda t: not any(x.startswith("pyxtal") for x in t))]
note("pairs where a prototype won both times", len(proto_both), R, "best_tags")
note("max CHGNet difference when a prototype won both times", float(proto_both.dE_chgnet_range.max()), R, "dE_chgnet_range")

W = "results/b4_power.csv"
pw = pd.read_csv(RES / "b4_power.csv")
for _, r in pw.iterrows():
    note(f"power {r['method']} {r['direction']} n={r['n_per_arm']}", f"{r['detectable_rate']:.3f} (diff {r['min_detectable_difference']:.3f})", W, "detectable_rate, min_detectable_difference")

fd = pd.read_csv(RES / "b4_figure_data.csv")
note("candidates in figure", len(fd), "results/b4_figure_data.csv", "rows")
c5 = fd[fd.arm == "C"].nsmallest(5, "dE_chgnet")
note("C: known among five lowest CHGNet", int(c5.known_T_full.sum()), "results/b4_figure_data.csv", "known_T_full, dE_chgnet")
for e in ("Ga",):
    for a in ARMS:
        note(f"{a} elem_share_{e}", cv(a, f"elem_share_{e}"), "results/b4_sample_composition.csv", f"value (quantity elem_share_{e})")
for a in ARMS:
    note(f"{a} Ti2O3 reference used", cv(a, "k_reduced_reference_Ti2O3"), "results/b4_sample_composition.csv", "k_reduced_reference_Ti2O3")
    note(f"{a} SnO reference used", cv(a, "k_reduced_reference_SnO"), "results/b4_sample_composition.csv", "k_reduced_reference_SnO")

out = pd.DataFrame(NUMS)
out.to_csv(RES / "b7_si_numbers.csv", index=False)
print(f"wrote {len(out)} numbers and three table bodies")
