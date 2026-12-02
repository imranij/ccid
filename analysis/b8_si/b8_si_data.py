"""b8_si_data.py -- counts and table bodies for the Supplementary section on data provenance
and the construction of the oxide table.

Recomputes every count from the raw matminer files (via load_material_table) and from
results/b0_T_ox.csv; reads results/b1_leakage.json only for the reconstruction errors,
and checks its row-overlap counts against an independent recomputation.

Outputs
  results/b8_si_data_counts.json
  rev3 SI table bodies (path given by --si-dir, default ../../../rev3/si relative to repo):
    tab_si_provenance.tex, tab_si_oxtable.tex, tab_si_whitelist.tex
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b0_data")
import b0_common as B  # noqa: E402

import argparse  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
from itertools import combinations  # noqa: E402

import pandas as pd  # noqa: E402

from composition_cvae_common import (  # noqa: E402
    load_material_table, parse_formula, split_indices, load_json_gz,
    COMMON_CERAMIC_ELEMENTS, HIGH_RISK_ELEMENTS, OXIDATION_STATES)
sys.path.insert(0, _CCID_ROOT + "/analysis/a7_quality")

SRC_ORDER = ["castelli_perovskites", "wolverton_oxides", "double_perovskites_gap"]
SRC_NAME = {"castelli_perovskites": "Castelli perovskites",
            "wolverton_oxides": "Wolverton oxides",
            "double_perovskites_gap": "Double perovskites"}
SRC_SHORT = {"castelli_perovskites": "C", "wolverton_oxides": "W", "double_perovskites_gap": "D"}


def fmt(n):
    return f"{int(n):,}".replace(",", "{,}")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--si-dir", default=str(B.ROOT.parent / "rev3" / "si"))
    a = ap.parse_args()
    si = _pl.Path(a.si_dir)
    out = {}

    # ---------------------------------------------------------------- raw files
    shared = B.ROOT / "shared_datasets" / "matminer"
    raw = {}
    for s in SRC_ORDER:
        p = shared / f"{s}.json.gz"
        df = load_json_gz(p)
        raw[s] = dict(file=str(p.relative_to(B.ROOT)), sha256=sha256(p), raw_rows=len(df),
                      columns=list(df.columns))
    out["raw_files"] = raw

    # Wolverton: are duplicated formulas A/B site swaps of the same pair of cations?
    w = load_json_gz(shared / "wolverton_oxides.json.gz")
    w["key"] = w["formula"].map(B.formula_key)
    dup = w[w.duplicated("key", keep=False)]
    swap = 0
    for k, g in dup.groupby("key"):
        pairs = set(zip(g["atom a"], g["atom b"]))
        if len(g) == 2 and len(pairs) == 2 and all((b_, a_) in pairs for a_, b_ in pairs):
            swap += 1
    out["wolverton_dup_keys"] = int(dup["key"].nunique())
    out["wolverton_dup_keys_that_are_AB_swaps_of_two_rows"] = swap
    out["wolverton_rows_per_key_max"] = int(w["key"].value_counts().max())
    out["wolverton_rows_with_Te"] = int(w["formula"].map(lambda f: "Te" in parse_formula(f)).sum())
    out["wolverton_Te_rows_Te_on_B_site"] = int((w["atom b"] == "Te").sum())

    # Castelli: anion classes and site-swap duplicates (first two sites of the structure)
    c = load_json_gz(shared / "castelli_perovskites.json.gz")
    c["key"] = c["formula"].map(B.formula_key)
    an = c["formula"].map(lambda f: "".join(sorted(e for e in parse_formula(f)
                                                   if e in B.OTHER_ANIONS | {"O"})))
    out["castelli_anion_classes"] = an.value_counts().to_dict()
    out["castelli_rows_with_Te"] = int(c["formula"].map(lambda f: "Te" in parse_formula(f)).sum())
    nd, sw = 0, 0
    for k, x in c[c.duplicated("key", keep=False)].groupby("key"):
        nd += 1
        s = [[st["sites"][i]["species"][0]["element"] for i in range(2)] for st in x["structure"]]
        if len(x) == 2 and s[0] == s[1][::-1] and s[0][0] != s[0][1]:
            sw += 1
    out["castelli_dup_keys"] = nd
    out["castelli_dup_keys_first_two_sites_swapped"] = sw
    d2 = load_json_gz(shared / "double_perovskites_gap.json.gz")
    d2["key"] = d2["formula"].map(B.formula_key)
    dd = d2[d2.duplicated("key", keep=False)]
    out["double_dup_keys"] = int(dd["key"].nunique())
    out["double_dup_max_abs_gap_difference_eV"] = float(dd.groupby("key")["gap gllbsc"].agg(lambda v: v.max() - v.min()).max())
    del c, d2

    # ---------------------------------------------------------------- full table
    t = load_material_table(B.ROOT, include_double=True)
    t["key"] = t["formula"].map(B.formula_key)
    t["els"] = t["formula"].map(lambda f: set(parse_formula(f)))
    t["other_anion"] = t["els"].map(lambda e: bool(e & B.OTHER_ANIONS))
    t["has_O"] = t["els"].map(lambda e: "O" in e)
    t["pure_oxide"] = t["els"].map(lambda e: ("O" in e) and not (e & B.OTHER_ANIONS) and len(e) >= 2)
    t["gap0"] = t["gap"] == 0
    vc = t["key"].value_counts()
    t["n_rows_key"] = t["key"].map(vc)

    def stats(g):
        kv = g["key"].value_counts()
        return dict(records=len(g), distinct_formulas=int(g["key"].nunique()),
                    other_anion_rows=int(g["other_anion"].sum()),
                    other_anion_share=float(g["other_anion"].mean()),
                    rows_without_O=int((~g["has_O"]).sum()),
                    pure_oxide_rows=int(g["pure_oxide"].sum()),
                    not_pure_oxide_rows=int((~g["pure_oxide"]).sum()),
                    gap_zero_rows=int(g["gap0"].sum()),
                    gap_zero_share=float(g["gap0"].mean()),
                    formulas_in_more_than_one_row=int((kv > 1).sum()),
                    rows_in_duplicated_formulas=int(kv[kv > 1].sum()),
                    max_rows_per_formula=int(kv.max()),
                    mean_rows_per_formula=float(len(g) / g["key"].nunique()),
                    pure_oxide_gap_zero_rows=int((g["pure_oxide"] & g["gap0"]).sum()),
                    pure_oxide_rows_gap_positive=int((g["pure_oxide"] & ~g["gap0"]).sum()),
                    gap_positive_rows=int((~g["gap0"]).sum()),
                    gap_positive_rows_pure_oxide=int((g["pure_oxide"] & ~g["gap0"]).sum()),
                    gap_zero_rows_pure_oxide=int((g["pure_oxide"] & g["gap0"]).sum()))
    full = {s: stats(t[t["source_dataset"] == s]) for s in SRC_ORDER}
    full["all"] = stats(t)
    out["full_table"] = full
    # formulas of the full table shared between sources
    ks = {s: set(t.loc[t["source_dataset"] == s, "key"]) for s in SRC_ORDER}
    out["full_table_key_overlap"] = {f"{SRC_SHORT[x]}&{SRC_SHORT[y]}": len(ks[x] & ks[y])
                                     for x, y in combinations(SRC_ORDER, 2)}
    out["full_table_key_in_all_three"] = len(ks[SRC_ORDER[0]] & ks[SRC_ORDER[1]] & ks[SRC_ORDER[2]])
    out["full_table_keys_in_more_than_one_source"] = int(
        (t.groupby("key")["source_dataset"].nunique() > 1).sum())
    out["known_formulas_file_rows"] = int(len(pd.read_csv(B.RESULTS / "b0_known_formulas.csv")))

    # ---------------------------------------------------------------- leakage (row-level split)
    sp = split_indices(len(t), seed=42, train_frac=0.8, val_frac=0.1)
    tr = set(t.loc[sp["train"], "key"])
    te = t.loc[sp["test"], "key"]
    va = t.loc[sp["val"], "key"]
    leak = json.load(open(B.RESULTS / "b1_leakage.json"))
    out["leakage_recomputed"] = dict(n_train=len(sp["train"]), n_val=len(sp["val"]), n_test=len(sp["test"]),
                                     test_rows_formula_in_train=int(te.isin(tr).sum()),
                                     share_test=float(te.isin(tr).mean()),
                                     val_rows_formula_in_train=int(va.isin(tr).sum()),
                                     share_val=float(va.isin(tr).mean()),
                                     distinct_test_keys=int(te.nunique()),
                                     distinct_test_keys_in_train=int(te[te.isin(tr)].nunique()))
    assert out["leakage_recomputed"]["test_rows_formula_in_train"] == leak["test_rows_formula_in_train"]
    assert out["leakage_recomputed"]["val_rows_formula_in_train"] == leak["val_rows_formula_in_train"]
    out["leakage_file"] = {k: leak[k] for k in ("test_composition_mse_formula_in_train",
                                                 "test_composition_mse_formula_not_in_train",
                                                 "test_composition_mse_all", "train_seed_for_mse")}

    # ---------------------------------------------------------------- oxide table
    ox = B.load_T_ox()
    out["T_ox_formulas"] = len(ox)
    ox["src"] = ox["sources"].str.split(";")
    per_src = {}
    for s in SRC_ORDER:
        m = ox["src"].map(lambda l: s in l)
        per_src[s] = int(m.sum())
    out["T_ox_formulas_per_source"] = per_src
    out["T_ox_n_sources"] = ox["n_sources"].value_counts().sort_index().to_dict()
    combos = ox["sources"].value_counts().to_dict()
    out["T_ox_source_combinations"] = combos
    # pure-oxide rows per source and reduction by dedup
    out["pure_oxide_rows_per_source"] = {s: full[s]["pure_oxide_rows"] for s in SRC_ORDER}
    po = t[t["pure_oxide"]]
    out["pure_oxide_distinct_keys_per_source"] = {s: int(po.loc[po["source_dataset"] == s, "key"].nunique())
                                                  for s in SRC_ORDER}
    out["pure_oxide_distinct_keys_all"] = int(po["key"].nunique())
    # positive-gap formulas per source (u_g reference sets)
    pos = {}
    for s in SRC_ORDER:
        g = po[po["source_dataset"] == s]
        if s == "double_perovskites_gap":
            gg = g.groupby("key")["gap"].mean()
        else:
            gg = g.sort_values(["key", "stability"]).drop_duplicates("key").set_index("key")["gap"]
        pos[s] = int((gg > 0).sum())
    out["positive_gap_oxide_formulas_per_source"] = pos
    out["T_ox_u_g_positive"] = int((ox["u_g"] > 0).sum())
    out["T_ox_u_g_ge_0p5"] = int((ox["u_g"] >= 0.5).sum())
    out["T_ox_low_hull"] = int(ox["low_hull"].sum())
    out["T_ox_with_wolverton_e_hull"] = int(ox["e_hull_wolverton"].notna().sum())
    out["T_ox_families"] = int(ox["family_key"].nunique())

    splits = ["train", "val", "test"]
    tab = {}
    for sp_ in splits + ["all"]:
        g = ox if sp_ == "all" else ox[ox["split"] == sp_]
        d = dict(n=len(g))
        for s in SRC_ORDER:
            d[s] = int(g["src"].map(lambda l: s in l).sum())
        d["multi_source"] = int((g["n_sources"] > 1).sum())
        for k in (1, 2, 3, 4):
            d[f"ncat{k}"] = int((g["n_cations"] == k).sum())
        d["u_g_pos"] = int((g["u_g"] > 0).sum())
        d["wide_gap"] = int(g["wide_gap"].sum())
        d["low_hull"] = int(g["low_hull"].sum())
        d["families"] = int(g["family_key"].nunique())
        tab[sp_] = d
    out["T_ox_by_split"] = tab
    out["T_ox_by_split_family"] = ox["split_family"].value_counts().to_dict()
    # cation count of the wide-gap and low-hull test targets
    test = ox[ox["split"] == "test"]
    out["test_wide_gap_by_ncat"] = test[test["wide_gap"]]["n_cations"].value_counts().sort_index().to_dict()
    out["test_low_hull_by_ncat"] = test[test["low_hull"]]["n_cations"].value_counts().sort_index().to_dict()
    out["test_low_hull_sources"] = test[test["low_hull"]]["sources"].value_counts().to_dict()
    # four-cation formulas by source
    out["ncat4_sources"] = ox[ox["n_cations"] == 4]["sources"].value_counts().to_dict()
    out["ncat_by_source_combo"] = {k: g["n_cations"].value_counts().sort_index().to_dict()
                                   for k, g in ox.groupby("sources")}
    # share of positive u_g carried by four-cation formulas
    out["u_g_pos_by_ncat"] = ox[ox["u_g"] > 0]["n_cations"].value_counts().sort_index().to_dict()
    out["wide_gap_by_ncat"] = ox[ox["wide_gap"]]["n_cations"].value_counts().sort_index().to_dict()
    # development formulas made only of whitelist cations
    dev = ox[ox["split"].isin(["train", "val"])]
    wl = COMMON_CERAMIC_ELEMENTS - HIGH_RISK_ELEMENTS
    allwl = dev["key"].map(lambda k: set(parse_formula(k)) <= wl)
    out["dev_formulas"] = len(dev)
    out["dev_formulas_all_whitelist"] = int(allwl.sum())
    tall = test["key"].map(lambda k: set(parse_formula(k)) <= wl)
    out["test_formulas_all_whitelist"] = int(tall.sum())
    out["T_ox_elements"] = len(set().union(*ox["key"].map(lambda k: set(parse_formula(k)))))

    # ---------------------------------------------------------------- whitelist
    from a7_chem_sanity import _open_shell
    cats = sorted(COMMON_CERAMIC_ELEMENTS - {"O"})
    rows = []
    for e in cats:
        st = OXIDATION_STATES[e]
        rows.append(dict(element=e, states=st, highest=max(st), closed=not _open_shell(e, max(st))))
    out["whitelist_cations"] = len(cats)
    out["closed_shell_cations"] = [r["element"] for r in rows if r["closed"]]
    out["n_closed_shell"] = sum(r["closed"] for r in rows)
    out["ox_table_cations_not_in_whitelist"] = sorted(set(OXIDATION_STATES) - COMMON_CERAMIC_ELEMENTS)
    out["high_risk"] = sorted(HIGH_RISK_ELEMENTS)
    out["whitelist_high_risk_overlap"] = sorted(COMMON_CERAMIC_ELEMENTS & HIGH_RISK_ELEMENTS)
    nullj = json.load(open(B.RESULTS / "b2_arm_R_null.json"))
    assert sorted(nullj["closed_shell_cations"]) == sorted(out["closed_shell_cations"])

    json.dump(out, open(B.RESULTS / "b8_si_data_counts.json", "w"), indent=1, default=int)

    # ================================================================ table bodies
    si.mkdir(parents=True, exist_ok=True)
    # provenance (transposed: one column per source)
    cite = {"castelli_perovskites": "\\cite{castelli2012new}", "wolverton_oxides": "\\cite{emery2017high}",
            "double_perovskites_gap": "\\cite{pilania2016machine}"}
    gapl = {"castelli_perovskites": "GLLB-SC", "wolverton_oxides": "PBE", "double_perovskites_gap": "GLLB-SC"}
    enl = {"castelli_perovskites": "heat of formation", "wolverton_oxides": "$E_{\\mathrm{hull}}$ (OQMD)",
           "double_perovskites_gap": "none"}
    head = {"castelli_perovskites": "Castelli", "wolverton_oxides": "Wolverton",
            "double_perovskites_gap": "Double perovskites"}
    cols = SRC_ORDER + ["all"]
    L = ["\\begin{tabular}{lrrrr}", "\\toprule",
         " & " + " & ".join(head[s] for s in SRC_ORDER) + " & Full table \\\\", "\\midrule"]
    L.append("Reference & " + " & ".join(cite[s] for s in SRC_ORDER) + " & \\\\")
    L.append("Band-gap label & " + " & ".join(gapl[s] for s in SRC_ORDER) + " & \\\\")
    L.append("Energy label & " + " & ".join(enl[s] for s in SRC_ORDER) + " & \\\\")
    L.append("\\midrule")
    def prow(name, key):
        return f"{name} & " + " & ".join(fmt(full[c][key]) for c in cols) + " \\\\"
    L.append(prow("Records", "records"))
    L.append(prow("Distinct formulas", "distinct_formulas"))
    L.append(prow("Repeated formulas", "formulas_in_more_than_one_row"))
    L.append(prow("Rows with other anions", "other_anion_rows"))
    L.append(prow("Rows with zero gap", "gap_zero_rows"))
    L.append(prow("Rows kept by the anion rule", "pure_oxide_rows"))
    L.append("Oxide-table formulas & " + " & ".join(fmt(per_src[s]) for s in SRC_ORDER) + f" & {fmt(len(ox))} \\\\")
    L += ["\\bottomrule", "\\end{tabular}"]
    (si / "tab_si_provenance.tex").write_text("\n".join(L) + "\n")

    # oxide table by split
    L = ["\\begin{tabular}{lrrrr}", "\\toprule",
         " & Train & Validation & Test & All \\\\", "\\midrule"]
    def row(name, key):
        return f"{name} & " + " & ".join(fmt(tab[s][key]) for s in splits + ["all"]) + " \\\\"
    L.append(row("Formulas", "n"))
    L.append("\\midrule")
    L.append("\\multicolumn{5}{l}{\\emph{Source (a formula can have several)}} \\\\")
    for s in SRC_ORDER:
        L.append(row(SRC_NAME[s], s))
    L.append(row("In more than one source", "multi_source"))
    L.append("\\midrule")
    L.append("\\multicolumn{5}{l}{\\emph{Number of cations}} \\\\")
    for k in (1, 2, 3, 4):
        L.append(row(str(k), f"ncat{k}"))
    L.append("\\midrule")
    L.append(row("$u_g > 0$", "u_g_pos"))
    L.append(row("Wide gap ($u_g \\geq 0.5$)", "wide_gap"))
    L.append(row("Low hull ($E_{\\mathrm{hull}} \\leq 0.05$ eV\\,atom$^{-1}$)", "low_hull"))
    L.append(row("Families", "families"))
    L += ["\\bottomrule", "\\end{tabular}"]
    (si / "tab_si_oxtable.tex").write_text("\n".join(L) + "\n")

    # whitelist, two blocks of 20 side by side
    def cell(r):
        st = ", ".join(f"$+{v}$" for v in r["states"])
        return f"{r['element']} & {st} & {'yes' if r['closed'] else 'no'}"
    half = (len(rows) + 1) // 2
    L = ["\\begin{tabular}{lll@{\\hspace{2.5em}}lll}", "\\toprule",
         "Cation & Oxidation states & Closed shell & Cation & Oxidation states & Closed shell \\\\",
         "\\midrule"]
    for i in range(half):
        right = cell(rows[half + i]) if half + i < len(rows) else " & & "
        L.append(cell(rows[i]) + " & " + right + " \\\\")
    L += ["\\bottomrule", "\\end{tabular}"]
    (si / "tab_si_whitelist.tex").write_text("\n".join(L) + "\n")
    print(json.dumps(out, indent=1, default=int))


if __name__ == "__main__":
    main()
