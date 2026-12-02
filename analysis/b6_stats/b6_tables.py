"""b6_tables.py -- writer-facing outputs of the unified statistics.

Reads the b6 result files and writes
  results/b6_numbers.md, results/b6_numbers.json  headline values, each with file and column
  <rev3>/ms/tab_counts.tex, tab_pairwise.tex, tab_rediscovery.tex, tab_conditioning.tex
  <rev3>/si/tab_counts_top3.tex, tab_filter_sensitivity.tex, tab_variants.tex,
           tab_overlap.tex, tab_csub_threshold.tex
Table files hold only the tabular environment (booktabs), to be input inside a table
float. Each is test-compiled inside a table float with pdflatex.
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402

import shutil  # noqa: E402
import subprocess  # noqa: E402
import tempfile  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

R = S.RESULTS
MS = S.REV / "ms"
SI = S.REV / "si"
REF = S.reference_arm()
REF_PH = REF != "D"
LEARNED_SHOW = REF                      # learned arm shown in main-text tables
METRIC_NAME = {"validity": "Validity", "distinct_valid": "Distinct valid",
               "selectivity": "Selectivity", "yield": "Yield",
               "hits_test_all": "All-test hits", "hits_test_wide_gap": "Wide-gap hits",
               "hits_test_low_hull": "Low-hull hits",
               "precision_test_all": "Precision (all test)",
               "precision_test_wide_gap": "Precision (wide gap)",
               "precision_test_low_hull": "Precision (low hull)"}
PROP = {"validity", "selectivity", "hfzral_share", "share_4_cations", "open_shell_share",
        "precision_test_all", "precision_test_wide_gap", "precision_test_low_hull"}


def tex_label(arm):
    return S.label(arm)


def fp(x, d=3):
    return "--" if pd.isna(x) else f"{x:.{d}f}"


def fc(x):
    return "--" if pd.isna(x) else f"{int(round(x))}"


def ms_(m, s, prop, dec=None):
    if pd.isna(m):
        return "--"
    if prop:
        return f"{m:.3f} $\\pm$ {s:.3f}"
    if dec:
        return f"{m:.{dec}f} $\\pm$ {s:.{dec}f}"
    return f"{int(round(m))} $\\pm$ {int(round(s))}"


def hcell(h: str) -> str:
    """Header cell; '|' marks a line break (nested tabular, no extra package)."""
    if "|" not in h:
        return h
    return "\\begin{tabular}[b]{@{}c@{}}" + " \\\\ ".join(h.split("|")) + "\\end{tabular}"


def neg(txt: str) -> str:
    """Typeset a leading minus sign as a math minus."""
    return "$-$" + txt[1:] if txt.startswith("-") else txt


def stack_label(arm: str) -> str:
    lab = S.label(arm)
    for a, b in (("Closed-shell rule", "Closed-shell|rule"), ("Ion substitution", "Ion|substitution"),
                 ("Gap frequency", "Gap|frequency"), (" (", "|(")):
        if a in lab:
            return lab.replace(a, b, 1)
    return lab


def tabular(colspec, header, body_rows, panels=None, sep=8):
    colspec = colspec[0] + "".join(f"@{{\\hspace{{{sep}pt}}}}" + c for c in colspec[1:])
    lines = [f"\\begin{{tabular}}{{{colspec}}}", "\\toprule", " & ".join(hcell(h) for h in header) + " \\\\",
             "\\midrule"]
    for r in body_rows:
        if r == "MIDRULE":
            lines.append("\\midrule")
        elif isinstance(r, tuple) and r[0] == "RAW_HEADER":
            lines.insert(2, r[1])
        elif isinstance(r, str):
            lines.append(r)
        else:
            lines.append(" & ".join(r) + " \\\\")
    lines += ["\\bottomrule", "\\end{tabular}", ""]
    return "\n".join(lines)


def write(path: _pl.Path, txt: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(txt)
    S.log(f"wrote {path}")


# ----------------------------------------------------------------------------- tables
def tab_counts(summ, K):
    arms = [a for a in S.MAIN_BASELINES + [LEARNED_SHOW]
            if not summ[(summ["arm"] == a) & (summ["top_cations"] == K)].empty]
    rows = []
    for a in arms:
        r = summ[(summ["arm"] == a) & (summ["top_cations"] == K)].iloc[0]
        rows.append([tex_label(a)] + [ms_(r[f"{m}_mean"], r[f"{m}_std"], m in PROP)
                                      for m in ("validity", "distinct_valid", "selectivity",
                                                "yield", "families")])
    return tabular("lrrrrr", ["Method", "Validity", "Distinct|valid", "Selectivity", "Yield",
                              "Families"], rows)


def tab_pairwise(pw):
    q = pw[(pw["comparison"] == "vs_learned") & (pw["top_cations"] == 4)]
    ref = q["reference_arm"].iloc[0]
    rows = []
    for m in ("validity", "distinct_valid", "selectivity", "yield", "hits_test_all",
              "hits_test_wide_gap", "hits_test_low_hull"):
        h = q[q["metric"] == m]
        if rows:
            rows.append("MIDRULE")
        for i, r in enumerate(h.itertuples()):
            prop = m in PROP
            dd = 3 if prop else (1 if m.startswith("hits") else 0)
            f = (lambda x: f"{x:.{dd}f}") if dd else (lambda x: f"{int(round(x))}")
            rows.append([METRIC_NAME[m] if i == 0 else "", tex_label(r.arm), neg(f(r.difference)),
                         f"[{neg(f(r.ci_lo))}, {neg(f(r.ci_hi))}]", f"{r.p_perm:.4f}", f"{r.p_holm:.4f}"])
    return tabular("llrrrr", ["Metric", "Method", "Difference to|" + stack_label(ref),
                              "95\\% interval", "$p$", "$p_{\\mathrm{Holm}}$"], rows)


def tab_rediscovery(red, K=4):
    """Per target set: hits per run (mean +- s.d.) and hits pooled over the 5 runs; the
    group header gives the number of targets and of targets the filter can reach."""
    per = red[(red["run"] != "pooled") & (red["top_cations"] == K)].copy()
    pool = red[(red["run"] == "pooled") & (red["top_cations"] == K)]
    for c in ("hits", "precision"):
        per[c] = pd.to_numeric(per[c])
    arms = [a for a in S.MAIN_BASELINES + [LEARNED_SHOW] if a in set(per["arm"])]
    first = pool[pool["arm"] == arms[0]].set_index("target_set")
    names = {"test_all": "All test", "test_wide_gap": "Wide gap", "test_low_hull": "Low hull"}
    grp = " & ".join("\\multicolumn{2}{c}{" + hcell(f"{names[t]}|{fc(first.loc[t, 'n_targets'])} targets, "
                     f"{fc(first.loc[t, 'reachable_targets'])} reachable") + "}" for t in S.TARGET_SETS)
    grp = " & " + grp + " \\\\\n\\cmidrule(lr){2-3}\\cmidrule(lr){4-5}\\cmidrule(lr){6-7}"
    rows = [("RAW_HEADER", grp)]
    for a in arms:
        h = per[per["arm"] == a]
        pp = pool[pool["arm"] == a].set_index("target_set")
        cells = []
        for t in S.TARGET_SETS:
            x = h[h["target_set"] == t]["hits"]
            cells += [f"{x.mean():.1f} $\\pm$ {x.std():.1f}", fc(pp.loc[t, "hits"])]
        rows.append([tex_label(a)] + cells)
    return tabular("lrrrrrr", ["Method"] + ["Per run", "5 runs"] * 3, rows)


def tab_conditioning(cm, mt=None):
    arm = [a for a in cm["arm"].unique() if a not in ("Bgap", "B")][0]
    sw = cm[cm["arm"] == arm]
    rows = []
    cols = ["validity", "distinct_valid", "hfzral_share", "selectivity", "mean_u_g_dev_rows",
            "mean_u_g_test_rows", "widegap_hits"]

    def cells(h):
        out = []
        for c in cols:
            m, s = h[c].mean(), h[c].std()
            if c in ("distinct_valid",):
                out.append(f"{int(round(m))} $\\pm$ {int(round(s))}")
            elif c == "widegap_hits":
                out.append(f"{m:.1f} $\\pm$ {s:.1f}")
            else:
                out.append(fp(m))
        return out
    cos = {}
    if mt is not None:
        q = mt[mt["profile"] == "cations"].set_index("req_u_g")
        cos = q["cosine_matching"].to_dict()
    for r, h in sw.groupby("req_u_g"):
        c = cells(h)
        c[3] = fp(cos.get(r, np.nan))
        rows.append([f"{r:.1f}"] + c)
    rows.append("MIDRULE")
    for comp in ("Bgap", "B"):
        h = cm[cm["arm"] == comp]
        if len(h):
            c = cells(h)
            c[3] = "--"
            rows.append([tex_label(comp)] + c)
    return tabular("lrrrrrrr", ["Requested|$u_g$", "Validity", "Distinct|valid", "Hf/Zr/Al|share",
                                "Profile|cosine", "Data $u_g$|(dev.)", "Data $u_g$|(test)",
                                "Wide-gap|hits"], rows)


def tab_filter_sensitivity(fs):
    learned = [a for a in ("D", "Dshort") if a in set(fs["arm"])][:1] + \
        (["Dfull"] if "Dfull" in set(fs["arm"]) else [])
    arms = [a for a in S.MAIN_BASELINES if a in set(fs["arm"])] + learned
    names = {("reference", "reference"): "Reference", ("top_cations", "2"): "top-2",
             ("top_cations", "3"): "top-3", ("max_count", "3"): "Largest count 3",
             ("max_count", "6"): "Largest count 6", ("oxygen_range", "1-8"): "Oxygen 1--8",
             ("oxygen_range", "1-16"): "Oxygen 1--16", ("whitelist", "off"): "Whitelist off",
             ("ox_table", "pymatgen"): "pymatgen states"}
    fs = fs.copy(); fs["setting"] = fs["setting"].astype(str)
    rows = []
    for m in ("validity", "distinct_valid", "selectivity", "yield"):
        if rows:
            rows.append("MIDRULE")
        rows.append(f"\\multicolumn{{{len(arms) + 1}}}{{l}}{{\\textit{{{METRIC_NAME[m]}}}}} \\\\")
        for (fac, st), nm in names.items():
            h = fs[(fs["factor"] == fac) & (fs["setting"] == st)].set_index("arm")
            if h.empty:
                continue
            rows.append([nm] + [(fp(h.loc[a, f"{m}_mean"]) if m in PROP else fc(h.loc[a, f"{m}_mean"]))
                                if a in h.index else "--" for a in arms])
    return tabular("l" + "r" * len(arms), ["Setting"] + [stack_label(a) for a in arms], rows, sep=6)


def tab_variants(summ):
    arms = [a for a in ("D", "Dmasked", "Dshort", "Dshortmasked", "Dfull", "Dfullmasked")
            if a in set(summ["arm"])]
    rows = []
    for K in (4, 3):
        if rows:
            rows.append("MIDRULE")
        rows.append(f"\\multicolumn{{6}}{{l}}{{\\textit{{top-{K}}}}} \\\\")
        for a in arms:
            h = summ[(summ["arm"] == a) & (summ["top_cations"] == K)]
            if h.empty:
                continue
            r = h.iloc[0]
            lab = stack_label(a) if len(tex_label(a)) > 20 else tex_label(a)
            lab = lab.replace("|", " ") if "|" not in lab else \
                "\\begin{tabular}[t]{@{}l@{}}" + " \\\\ ".join(lab.split("|")) + "\\end{tabular}"
            rows.append([lab] + [ms_(r[f"{m}_mean"], r[f"{m}_std"], m in PROP)
                                 for m in ("validity", "distinct_valid", "selectivity",
                                           "yield", "families")])
    return tabular("lrrrrr", ["Method", "Validity", "Distinct|valid", "Selectivity", "Yield",
                              "Families"], rows)


def tab_overlap(ov, K=4):
    arms = [a for a in S.MAIN_BASELINES + [LEARNED_SHOW]]
    o = ov[ov["top_cations"] == K]
    arms = [a for a in arms if a in set(o["arm_1"]) | set(o["arm_2"])]

    def jac(a, b, st):
        h = o[(o["set"] == st) & (((o["arm_1"] == a) & (o["arm_2"] == b)) |
                                  ((o["arm_1"] == b) & (o["arm_2"] == a)))]
        return fp(h["jaccard"].iloc[0]) if len(h) else "--"
    rows = []
    for i, a in enumerate(arms):
        r = [tex_label(a)]
        for j, b in enumerate(arms):
            if i == j:
                r.append("--")
            elif i > j:
                r.append(jac(a, b, "distinct_valid"))
            else:
                r.append(jac(a, b, "yield"))
        rows.append(r)
    return tabular("l" + "r" * len(arms), ["Method"] + [stack_label(a) for a in arms], rows)


def tab_csub(summ, red):
    pool = red[(red["run"] == "pooled") & (red["top_cations"] == 4)]
    rows = []
    for a, thr in (("C_thr1e-2", "$10^{-2}$"), ("C", "$10^{-3}$"), ("C_thr1e-4", "$10^{-4}$")):
        h = summ[(summ["arm"] == a) & (summ["top_cations"] == 4)]
        if h.empty:
            continue
        r = h.iloc[0]
        pp = pool[pool["arm"] == a].set_index("target_set")
        rows.append([thr] + [ms_(r[f"{m}_mean"], r[f"{m}_std"], m in PROP)
                             for m in ("validity", "distinct_valid", "selectivity", "yield")]
                    + [fc(pp.loc["test_all", "hits"]),
                                                       fc(pp.loc["test_wide_gap", "hits"])])
    return tabular("lrrrrrr", ["Threshold", "Validity", "Distinct|valid", "Selectivity", "Yield",
                               "All-test|hits|(5 runs)", "Wide-gap|hits|(5 runs)"],
                   rows)


def compile_test(paths):
    if shutil.which("pdflatex") is None:
        S.log("pdflatex not found; compile test skipped")
        return {str(p): "skipped" for p in paths}
    res = {}
    with tempfile.TemporaryDirectory() as td:
        for p, size in [(p, z) for p in paths for z in ("normalsize", "small")]:
            doc = ("\\documentclass[12pt]{article}\n\\usepackage[a4paper,margin=2.5cm]{geometry}\n"
                   "\\usepackage[T1]{fontenc}\n\\usepackage{mathptmx}\n"
                   "\\usepackage{booktabs,amsmath,graphicx,float}\n\\begin{document}\n"
                   f"\\begin{{table}}[ht]\\centering\\{size}\n\\caption{{Test}}\n"
                   f"\\input{{{p}}}\n\\end{{table}}\n\\end{{document}}\n")
            f = _pl.Path(td) / "t.tex"
            f.write_text(doc)
            r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "t.tex"],
                               cwd=td, capture_output=True, text=True)
            log = (_pl.Path(td) / "t.log").read_text(errors="ignore")
            over = [ln for ln in log.splitlines() if "Overfull \\hbox" in ln]
            k = f"{_pl.Path(p).parent.name}/{_pl.Path(p).name} [{size}]"
            res[k] = "ok" if r.returncode == 0 else "FAILED"
            if over:
                res[k] += f" (overfull hbox: {over[0].strip()})"
            S.log(f"compile {p.name} [{size}]: {res[k]}")
    return res


# ----------------------------------------------------------------------------- numbers
def numbers(summ, pw, red, cmt, sat, vs, ov, cm, fso):
    N = {}

    def put(key, value, file, column, where):
        if isinstance(value, (np.floating, float)):
            value = None if pd.isna(value) else float(value)
        elif isinstance(value, (np.integer,)):
            value = int(value)
        N[key] = dict(value=value, file=f"results/{file}", column=column, row=where)

    for K in (4, 3):
        for _, r in summ[summ["top_cations"] == K].iterrows():
            for m in ("validity", "distinct_valid", "selectivity", "yield", "families",
                      "novel", "hfzral_share", "share_4_cations", "open_shell_share"):
                for s in ("mean", "std"):
                    put(f"top{K}.{r['arm']}.{m}.{s}", r[f"{m}_{s}"], "b6_arm_summary.csv",
                        f"{m}_{s}", f"arm={r['arm']}, top_cations={K}")
    for _, r in pw.iterrows():
        if r["comparison"] == "vs_random" and r["metric"] not in ("yield", "selectivity", "distinct_valid"):
            continue
        k = f"top{r['top_cations']}.{r['comparison']}.{r['arm']}-{r['reference_arm']}.{r['metric']}"
        w = (f"comparison={r['comparison']}, top_cations={r['top_cations']}, metric={r['metric']}, "
             f"arm={r['arm']}, reference_arm={r['reference_arm']}")
        for c in ("difference", "ci_lo", "ci_hi", "p_perm", "p_holm"):
            put(f"{k}.{c}", r[c], "b6_pairwise.csv", c, w)
    pool = red[red["run"] == "pooled"]
    per = red[red["run"] != "pooled"].copy()
    per["hits"] = pd.to_numeric(per["hits"])
    for _, r in pool.iterrows():
        k = f"top{r['top_cations']}.rediscovery.{r['arm']}.{r['target_set']}"
        w = f"arm={r['arm']}, top_cations={r['top_cations']}, target_set={r['target_set']}, run=pooled"
        for c in ("hits", "reachable_targets", "recall", "recall_reachable", "precision", "enrichment"):
            put(f"{k}.pooled_{c}", r[c], "b6_rediscovery.csv", c, w)
        h = per[(per["arm"] == r["arm"]) & (per["top_cations"] == r["top_cations"]) &
                (per["target_set"] == r["target_set"])]
        put(f"{k}.per_run_hits_mean", h["hits"].mean(), "b6_rediscovery.csv", "hits (mean over runs 0-4)",
            w.replace("run=pooled", "run=0..4"))
    for _, r in cmt.iterrows():
        k = f"conditioning.{r['arm']}.{r['response']}"
        w = f"arm={r['arm']}, response={r['response']}"
        for c in ("spearman_seed_level", "ci_lo", "ci_hi", "spearman_request_means",
                  "value_at_req_0", "value_at_req_1", "Bgap_mean", "B_mean"):
            if c in r:
                put(f"{k}.{c}", r[c], "b6_conditioning_tests.csv", c, w)
    for _, r in sat.iterrows():
        k = f"top{r['top_cations']}.saturation.{r['arm']}.{r['metric']}"
        w = f"arm={r['arm']}, top_cations={r['top_cations']}, metric={r['metric']}"
        for c in ("cum_after_runs0_4", "new_in_run4", "share_of_run4_new", "growth_1_to_5_runs"):
            put(f"{k}.{c}", r[c], "b6_saturation.csv", c, w)
    for _, r in vs.iterrows():
        k = f"variance_split.{r['arm']}.{r['metric']}"
        w = f"arm={r['arm']}, metric={r['metric']}"
        for c in ("sd_training_and_sampling_seeds", "sd_sampling_seed_only", "variance_ratio"):
            put(f"{k}.{c}", r[c], "b6_variance_split.csv", c, w)
    for _, r in ov[ov["top_cations"] == 4].iterrows():
        if REF in (r["arm_1"], r["arm_2"]) or (r["arm_1"] in S.MAIN_BASELINES and r["arm_2"] in S.MAIN_BASELINES):
            put(f"top4.overlap.{r['arm_1']}-{r['arm_2']}.{r['set']}", r["jaccard"], "b6_overlap.csv",
                "jaccard", f"top_cations=4, arm_1={r['arm_1']}, arm_2={r['arm_2']}, set={r['set']}")
    mp = R / "b6_conditioning_profile_matched.csv"
    if mp.exists():
        mt = pd.read_csv(mp)
        for _, r in mt.iterrows():
            k = f"conditioning.profile_matched.{r['arm']}.{r['profile']}.req{r['req_u_g']:.1f}"
            w = f"arm={r['arm']}, profile={r['profile']}, req_u_g={r['req_u_g']:.1f}"
            for c in ("matching_bin", "cosine_matching", "rank_of_matching_bin", "best_bin",
                      "Bgap_cosine_matching", "B_cosine_matching"):
                if c in r:
                    put(f"{k}.{c}", r[c], "b6_conditioning_profile_matched.csv", c, w)
    if fso is not None:
        n_changed = int((~fso["same_as_reference"]).sum())
        put("filter_sensitivity.order_changes", n_changed, "b6_filter_sensitivity_order.csv",
            "same_as_reference (count of False)", "all rows")
    return N


def numbers_md(N, extra_lines):
    L = ["# b6 headline numbers", "",
         f"Reference learned arm for comparisons: **{REF}** ({S.label(REF)})"
         + (" -- PLACEHOLDER: arm D files were absent when this sheet was written." if REF_PH else "."),
         "", "Per-run values are mean and s.d. over 5 runs of 20,000 proposals. Differences are "
         "arm minus reference arm; intervals are 95% hierarchical-bootstrap percentile intervals "
         "(2,000 replicates); p is the exact run-level permutation p (252 splits, smallest 0.0079); "
         "p_holm is Holm-adjusted within the comparison family.", ""]
    L += extra_lines
    L += ["", "## All values (key | value | file | column | row)", "",
          "| key | value | file | column | row |", "|---|---|---|---|---|"]
    for k, v in N.items():
        val = v["value"]
        val = f"{val:.4g}" if isinstance(val, float) else str(val)
        L.append(f"| `{k}` | {val} | {v['file']} | {v['column']} | {v['row']} |")
    return "\n".join(L) + "\n"


def headline_lines(summ, pw, red, cmt, sat, vs):
    L = ["## Headline values", ""]
    for K in (4, 3):
        L.append(f"### Counts, top-{K} (b6_arm_summary.csv, columns <metric>_mean, <metric>_std)")
        L.append("")
        L.append("| Method | Validity | Distinct valid | Selectivity | Yield | Families |")
        L.append("|---|---|---|---|---|---|")
        for _, r in summ[summ["top_cations"] == K].iterrows():
            if r["kind"] in ("seed_variance",):
                continue
            L.append(f"| {r['label']} ({r['arm']}) | {r['validity_mean']:.3f} ± {r['validity_std']:.3f} | "
                     f"{r['distinct_valid_mean']:.1f} ± {r['distinct_valid_std']:.1f} | "
                     f"{r['selectivity_mean']:.3f} ± {r['selectivity_std']:.3f} | "
                     f"{r['yield_mean']:.1f} ± {r['yield_std']:.1f} | "
                     f"{r['families_mean']:.1f} ± {r['families_std']:.1f} |")
        L.append("")
    L.append(f"### Differences against the learned model ({REF}), top-4 (b6_pairwise.csv, comparison=vs_learned)")
    L.append("")
    L.append("| Metric | Method | Difference | 95% interval | p | p_holm |")
    L.append("|---|---|---|---|---|---|")
    q = pw[(pw["comparison"] == "vs_learned") & (pw["top_cations"] == 4)]
    for _, r in q.iterrows():
        L.append(f"| {r['metric']} | {r['arm']} | {r['difference']:.4g} | [{r['ci_lo']:.4g}, {r['ci_hi']:.4g}] | "
                 f"{r['p_perm']:.4f} | {r['p_holm']:.4f} |")
    L.append("")
    L.append("### Held-out rediscovery, top-4, pooled over 5 runs (b6_rediscovery.csv, run=pooled)")
    L.append("")
    L.append("| Method | Target set | Hits | Targets | Reachable | Precision | Enrichment vs Random |")
    L.append("|---|---|---|---|---|---|---|")
    for _, r in red[(red["run"] == "pooled") & (red["top_cations"] == 4)].iterrows():
        L.append(f"| {r['arm']} | {r['target_set']} | {r['hits']} | {r['n_targets']} | {r['reachable_targets']} | "
                 f"{float(r['precision']):.4f} | {float(r['enrichment']):.2f} |")
    L.append("")
    L.append("### Conditioning (b6_conditioning_tests.csv)")
    L.append("")
    L.append("| Arm | Response | Spearman (seed level) | 95% interval over seeds | Spearman (request means) | at request 0 | at request 1 | Gap frequency |")
    L.append("|---|---|---|---|---|---|---|---|")
    for _, r in cmt.iterrows():
        L.append(f"| {r['arm']} | {r['response']} | {r['spearman_seed_level']:.3f} | [{r['ci_lo']:.3f}, {r['ci_hi']:.3f}] | "
                 f"{r['spearman_request_means']:.3f} | {r['value_at_req_0']:.4g} | {r['value_at_req_1']:.4g} | "
                 f"{r.get('Bgap_mean', np.nan):.4g} |")
    L.append("")
    L.append("### Saturation of yield (b6_saturation.csv, metric=yield, top-4)")
    L.append("")
    L.append("| Method | Yield after run 0 | after runs 0-3 | after runs 0-4 | Run-4 yield | New in run 4 | Share of run-4 yield that is new |")
    L.append("|---|---|---|---|---|---|---|")
    for _, r in sat[(sat["metric"] == "yield") & (sat["top_cations"] == 4)].iterrows():
        L.append(f"| {r['arm']} | {r['cum_after_run0']} | {r['cum_after_runs0_3']} | {r['cum_after_runs0_4']} | "
                 f"{r['run4_value']} | {r['new_in_run4']} | {r['share_of_run4_new']:.3f} |")
    L.append("")
    if len(vs):
        L.append("### Training-seed versus sampling-seed variance (b6_variance_split.csv)")
        L.append("")
        L.append("| Arm | Metric | s.d. (training+sampling seeds) | s.d. (sampling seed only) | variance ratio |")
        L.append("|---|---|---|---|---|")
        for _, r in vs.iterrows():
            L.append(f"| {r['arm']} | {r['metric']} | {r['sd_training_and_sampling_seeds']:.4g} | "
                     f"{r['sd_sampling_seed_only']:.4g} | {r['variance_ratio']:.1f} |")
    return L


def main():
    summ = pd.read_csv(R / "b6_arm_summary.csv")
    pw = pd.read_csv(R / "b6_pairwise.csv")
    red = pd.read_csv(R / "b6_rediscovery.csv", keep_default_na=False)
    for c in ("hits", "n_targets", "reachable_targets"):
        red[c] = pd.to_numeric(red[c])
    for c in ("recall", "recall_reachable", "precision", "enrichment"):
        red[c] = pd.to_numeric(red[c], errors="coerce")
    cm = pd.read_csv(R / "b6_conditioning.csv")
    cmt = pd.read_csv(R / "b6_conditioning_tests.csv")
    sat = pd.read_csv(R / "b6_saturation.csv")
    vs = pd.read_csv(R / "b6_variance_split.csv")
    ov = pd.read_csv(R / "b6_overlap.csv")
    fs_p = R / "b6_filter_sensitivity.csv"
    fs = pd.read_csv(fs_p) if fs_p.exists() else None
    fso = pd.read_csv(R / "b6_filter_sensitivity_order.csv") if fs is not None else None

    out = {MS / "tab_counts.tex": tab_counts(summ, 4),
           MS / "tab_pairwise.tex": tab_pairwise(pw),
           MS / "tab_rediscovery.tex": tab_rediscovery(red),
           MS / "tab_conditioning.tex": tab_conditioning(cm, pd.read_csv(R / "b6_conditioning_profile_matched.csv")),
           SI / "tab_counts_top3.tex": tab_counts(summ, 3),
           SI / "tab_variants.tex": tab_variants(summ),
           SI / "tab_overlap.tex": tab_overlap(ov),
           SI / "tab_csub_threshold.tex": tab_csub(summ, red)}
    if fs is not None:
        out[SI / "tab_filter_sensitivity.tex"] = tab_filter_sensitivity(fs)
    else:
        S.log("b6_filter_sensitivity.csv absent: si/tab_filter_sensitivity.tex not written")
    for p, txt in out.items():
        write(p, txt)
    comp = compile_test(list(out))
    S.save_json(comp, R / "b6_tables_compile.json")

    N = numbers(summ, pw, red, cmt, sat, vs, ov, cm, fso)
    N["meta.reference_arm"] = dict(value=REF, file="results/b6_pairwise.csv", column="reference_arm",
                                   row="comparison=vs_learned")
    N["meta.reference_is_placeholder"] = dict(value=REF_PH, file="results/b6_pairwise.csv",
                                              column="reference_is_placeholder", row="comparison=vs_learned")
    S.save_json(N, R / "b6_numbers.json")
    (R / "b6_numbers.md").write_text(numbers_md(N, headline_lines(summ, pw, red, cmt, sat, vs)))
    S.log(f"wrote b6_numbers.md / .json ({len(N)} values)")


if __name__ == "__main__":
    main()
