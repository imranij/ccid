"""b9_novel_binaries.py -- composition of the yield sets and of the valid outputs per method.

Three small descriptive analyses at the primary filter setting (top_cations = 4), all read
from existing draws files through the b6 registry (no new proposals are made):

1. results/b9_novel_binaries.csv
   For each arm, the yield formulas (distinct, novel, chem-pass) pooled over runs 0-4 and the
   number and share of them that are single-cation binary oxides (one cation plus O), with a
   list of those formulas. "Novel" is relative to the full table, so simple binaries such as
   ZrO2 or MgO count as novel. Columns: arm, label, pooled_yield, single_cation_yield,
   single_cation_share, single_cation_formulas, per_run_single_cation_mean.

2. results/b9_cation_counts.csv and <rev3>/si/tab_si_cation_counts.tex
   For each arm and run, the share of distinct valid formulas with 1, 2, 3 and 4 cations and
   the mean number of cations; the CSV holds per-run rows plus mean and s.d. rows. The mean
   number of cations and the four-cation share are checked against results/b6_run_table.csv.

3. results/b9_hfzral_records.json
   Share of oxide-table development records (train + validation) that contain Hf, Zr or Al,
   for all development records and for those with u_g >= 0.5.

Run single-threaded from the repository root:
  OMP_NUM_THREADS=1 python analysis/b9_writing/b9_novel_binaries.py [--si-dir ../rev3/si]
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys, json, argparse
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])
sys.path.insert(0, _CCID_ROOT + "/analysis/b6_stats")
import b6_common as S  # noqa: E402
import b0_common as B  # noqa: E402

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ARMS = ["A", "B", "Bgap", "R", "C", "D", "Dmasked"]
K = 4
HERE = _pl.Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--si-dir", default=str(S.ROOT.parent / "rev3" / "si"))
    args = ap.parse_args()

    # read the b6 annotation cache, but write any new annotations to a local cache
    S._load_ann()
    S._ANN_PATH = HERE / "b9_key_annot.pkl"

    known = S.known()
    rows_bin, rows_cnt = [], []
    for arm in ARMS:
        d = S.load_draws(arm, K)
        d = d[d["valid"]]
        pooled_yield, per_run_single = set(), []
        for r in range(5):
            keys = sorted(set(d.loc[d["run"] == r, "key"]))
            a = S.ann_frame(keys)
            n = a["n_cat"]
            row = dict(arm=arm, label=S.label(arm), run=r, distinct_valid=len(keys),
                       mean_n_cations=float(n.mean()))
            for c in (1, 2, 3, 4):
                row[f"share_{c}_cations"] = float((n == c).mean())
            rows_cnt.append(row)
            y = [k for k in keys if k not in known and a.loc[k, "chem_pass"]]
            pooled_yield |= set(y)
            per_run_single.append(sum(1 for k in y if a.loc[k, "n_cat"] == 1))
        a = S.ann_frame(sorted(pooled_yield))
        single = sorted(k for k in pooled_yield if a.loc[k, "n_cat"] == 1)
        rows_bin.append(dict(arm=arm, label=S.label(arm), pooled_yield=len(pooled_yield),
                             single_cation_yield=len(single),
                             single_cation_share=len(single) / max(1, len(pooled_yield)),
                             single_cation_formulas=" ".join(single),
                             per_run_single_cation_mean=float(np.mean(per_run_single))))
    S.save_ann()

    nb = pd.DataFrame(rows_bin)
    nb.to_csv(S.RESULTS / "b9_novel_binaries.csv", index=False)
    print(nb.drop(columns="single_cation_formulas").to_string())

    cnt = pd.DataFrame(rows_cnt)
    cols = ["mean_n_cations", "share_1_cations", "share_2_cations", "share_3_cations",
            "share_4_cations"]
    agg = []
    for arm in ARMS:
        g = cnt[cnt["arm"] == arm]
        for stat, f in (("mean", np.mean), ("sd", lambda x: np.std(x, ddof=1))):
            row = dict(arm=arm, label=S.label(arm), run=stat,
                       distinct_valid=f(g["distinct_valid"]))
            row.update({c: f(g[c]) for c in cols})
            agg.append(row)
    out = pd.concat([cnt, pd.DataFrame(agg)], ignore_index=True)
    out.to_csv(S.RESULTS / "b9_cation_counts.csv", index=False)

    # cross-check against the b6 run table
    rt = pd.read_csv(S.RESULTS / "b6_run_table.csv")
    rt = rt[rt["top_cations"] == K]
    for r in rows_cnt:
        m = rt[(rt["arm"] == r["arm"]) & (rt["run"] == r["run"])].iloc[0]
        assert abs(m["mean_n_cations"] - r["mean_n_cations"]) < 1e-9, r
        assert abs(m["share_4_cations"] - r["share_4_cations"]) < 1e-9, r
        assert int(m["distinct_valid"]) == r["distinct_valid"], r
    print("cation counts agree with b6_run_table.csv")

    # SI table body
    lines = [r"\begin{tabular}{l@{\hspace{8pt}}r@{\hspace{8pt}}r@{\hspace{8pt}}r@{\hspace{8pt}}r@{\hspace{8pt}}r}",
             r"\toprule",
             r"Method & \begin{tabular}[b]{@{}c@{}}Mean \\ cations\end{tabular} & 1 cation & 2 cations & 3 cations & 4 cations \\",
             r"\midrule"]
    for arm in ARMS:
        m = out[(out["arm"] == arm) & (out["run"] == "mean")].iloc[0]
        s = out[(out["arm"] == arm) & (out["run"] == "sd")].iloc[0]
        cells = [f"{m['mean_n_cations']:.2f} $\\pm$ {s['mean_n_cations']:.2f}"]
        cells += [f"{m[f'share_{c}_cations']:.3f}" for c in (1, 2, 3, 4)]
        lines.append(f"{S.label(arm)} & " + " & ".join(cells) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    p = _pl.Path(args.si_dir) / "tab_si_cation_counts.tex"
    p.write_text("\n".join(lines) + "\n")
    print("wrote", p)

    # Hf, Zr or Al in development records
    t = S.tox()
    dev = t[t["split"].isin(["train", "val"])]
    has = dev["key"].map(lambda k: bool(set(B.parse_formula(k)) & S.HFZRAL))
    wide = dev["u_g"] >= 0.5
    res = dict(n_dev=int(len(dev)), n_dev_hfzral=int(has.sum()),
               share_dev_hfzral=float(has.mean()),
               n_dev_wide=int(wide.sum()), n_dev_wide_hfzral=int((has & wide).sum()),
               share_dev_wide_hfzral=float(has[wide].mean()),
               n_dev_not_wide=int((~wide).sum()),
               share_dev_not_wide_hfzral=float(has[~wide].mean()))
    (S.RESULTS / "b9_hfzral_records.json").write_text(json.dumps(res, indent=2))
    print(res)


if __name__ == "__main__":
    main()
