"""b9_si_model_tables.py -- table bodies for the Supplementary section on the learned model.

Writes (booktabs tabular bodies, numbers read from result files, never typed):
  <si-dir>/tab_si_grid.tex      selection grid of CVAE-ox for the 1,130-epoch and 150-epoch
                                schedules (results/b1_selection_grid.csv,
                                results/b1_short_selection_grid.csv)
  <si-dir>/tab_si_schedule.tex  schedule comparison (results/b1_schedule_comparison.csv,
                                b1_family_split.json, b1_short_family_split.json,
                                b6_variance_split.csv, b9_memorisation_pooled.csv)
Usage:  python analysis/b9_writing/b9_si_model_tables.py [--si-dir ../rev3/si]
"""
from __future__ import annotations
import os as _os, pathlib as _pl, sys, json, argparse
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
import b0_common as B  # noqa: E402
import pandas as pd  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--si-dir", default=str(B.ROOT.parent / "rev3" / "si"))
SI = _pl.Path(ap.parse_args().si_dir)
R = B.RESULTS


def thou(x: float) -> str:
    return f"{int(round(x))}"


# ---------------------------------------------------------------- selection grid
def grid_rows(df: pd.DataFrame) -> list[str]:
    out = []
    for _, r in df.sort_values(["lam", "beta_max"]).iterrows():
        mark = "$^{\\ast}$" if bool(r["selected"]) else ""
        out.append(
            f"{r['lam']:.2f}{mark} & {r['beta_max']:.2f} & {r['validity']:.3f} & "
            f"{thou(r['distinct_valid'])} & {thou(r['novel_chem_pass'])} $\\pm$ "
            f"{r['novel_chem_pass_sd']:.0f} & {r['selectivity']:.3f} & "
            f"{r['total_kl_nats_val']:.2f} & {r['val_composition_mse']:.4f} \\\\")
    return out


long_g = pd.read_csv(R / "b1_selection_grid.csv")
short_g = pd.read_csv(R / "b1_short_selection_grid.csv")
lines = [
    r"\begin{tabular}{@{}rrrrrrrr@{}}",
    r"\toprule",
    r"$\lambda$ & $\beta_{\max}$ & Validity & \begin{tabular}[b]{@{}c@{}}Distinct \\ valid\end{tabular}"
    r" & Yield & Selectivity & \begin{tabular}[b]{@{}c@{}}KL \\ (nats)\end{tabular}"
    r" & \begin{tabular}[b]{@{}c@{}}Validation \\ MSE\end{tabular} \\",
    r"\midrule",
    r"\multicolumn{8}{@{}l}{\textit{1,130 epochs}} \\",
    *grid_rows(long_g),
    r"\midrule",
    r"\multicolumn{8}{@{}l}{\textit{150 epochs}} \\",
    *grid_rows(short_g),
    r"\bottomrule",
    r"\end{tabular}",
]
(SI / "tab_si_grid.tex").write_text("\n".join(lines) + "\n")

# ---------------------------------------------------------------- schedule comparison
sc = pd.read_csv(R / "b1_schedule_comparison.csv", keep_default_na=False)


def sc_val(block, metric, arm_long="D", top=""):
    q = sc[(sc.block == block) & (sc.metric == metric)]
    if block == "generation":
        q = q[(q.long_arm == arm_long) & (q.top_cations.astype(str) == str(top))]
    r = q.iloc[0]
    return r


def pm(m, s, fmt):
    return f"{fmt(m)} $\\pm$ {fmt(s)}"


f4 = lambda x: f"{x:.4f}"  # noqa: E731
f3 = lambda x: f"{x:.3f}"  # noqa: E731
f2 = lambda x: f"{x:.2f}"  # noqa: E731
f1 = lambda x: f"{x:.1f}"  # noqa: E731
f0 = lambda x: thou(x)     # noqa: E731

rows = []


def add(label, block, metric, fmt, top=""):
    r = sc_val(block, metric, top=top)
    rows.append(f"{label} & {pm(float(r.long_mean), float(r.long_sd), fmt)} & "
                f"{pm(float(r.short_mean), float(r.short_sd), fmt)} \\\\")


rows.append(r"\multicolumn{3}{@{}l}{\textit{Fit, five training seeds}} \\")
add("Selected epoch", "fit", "selected_epoch", f0)
add("Training composition MSE", "fit", "train_composition_mse", f4)
add("Validation composition MSE", "fit", "val_composition_mse", f4)
add("Test composition MSE", "fit", "test_composition_mse", f4)
add("Test MSE over constant predictor", "fit", "test_mse_over_mean_predictor", f3)
add("Total KL, test split (nats)", "fit", "total_kl_nats_test", f2)
add("Training time (s)", "fit", "wall_clock_seconds", f0)
fl = json.load(open(R / "b1_family_split.json"))
fs = json.load(open(R / "b1_short_family_split.json"))
rows.append(r"\multicolumn{3}{@{}l}{\textit{Family-grouped split, training seed 0}} \\")
rows.append(f"Test composition MSE & {f4(fl['family_split']['test_composition_mse'])} & "
            f"{f4(fs['family_split']['test_composition_mse'])} \\\\")
rows.append(f"Ratio to formula split & {f3(fl['ratio_family_over_formula_composition_mse'])} & "
            f"{f3(fs['ratio_family_over_formula_composition_mse'])} \\\\")
rows.append(f"Selected epoch & {thou(fl['family_split']['selected_epoch'])} & "
            f"{thou(fs['family_split']['selected_epoch'])} \\\\")
rows.append(r"\multicolumn{3}{@{}l}{\textit{Generation at top-4, per run}} \\")
add("Validity", "generation", "validity", f3, top=4)
add("Distinct valid", "generation", "distinct_valid", f0, top=4)
add("Yield", "generation", "novel_chem_pass", f0, top=4)
add("Selectivity", "generation", "selectivity", f3, top=4)
add("Valid rows that are training formulas", "generation", "share_valid_in_train", f3, top=4)
add("Distinct training formulas", "generation", "distinct_train", f1, top=4)
add("Distinct test formulas", "generation", "distinct_test", f1, top=4)
mp = pd.read_csv(R / "b9_memorisation_pooled.csv")
pl = mp[(mp.arm == "D") & (mp.top_cations == 4)].iloc[0]
ps = mp[(mp.arm == "Dshort") & (mp.top_cations == 4)].iloc[0]
rows.append(f"Distinct training formulas, 5 runs & {thou(pl.pooled_distinct_train)} & "
            f"{thou(ps.pooled_distinct_train)} \\\\")
vs = pd.read_csv(R / "b6_variance_split.csv")
vl = vs[(vs.arm == "D") & (vs.metric == "yield")].iloc[0]
vh = vs[(vs.arm == "Dshort") & (vs.metric == "yield")].iloc[0]
rows.append(r"\multicolumn{3}{@{}l}{\textit{Spread of yield}} \\")
rows.append(f"S.d.\\ over training seeds & {f1(vl.sd_training_and_sampling_seeds)} & "
            f"{f1(vh.sd_training_and_sampling_seeds)} \\\\")
rows.append(f"S.d.\\ within one model & {f1(vl.sd_sampling_seed_only)} & "
            f"{f1(vh.sd_sampling_seed_only)} \\\\")
rows.append(f"Variance ratio & {f1(vl.variance_ratio)} & {f1(vh.variance_ratio)} \\\\")

lines = [r"\begin{tabular}{@{}lrr@{}}", r"\toprule",
         r"Quantity & 1,130 epochs & 150 epochs \\", r"\midrule", *rows,
         r"\bottomrule", r"\end{tabular}"]
(SI / "tab_si_schedule.tex").write_text("\n".join(lines) + "\n")
print("wrote", SI / "tab_si_grid.tex", "and", SI / "tab_si_schedule.tex")
