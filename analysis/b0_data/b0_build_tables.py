"""b0_build_tables.py -- build the oxide table T_ox, its formula-level split, the known set
and a provenance summary.

T_ox: records of the full table whose only anion is O, one record per reduced formula.
Within a source, duplicates are resolved by keeping the lowest-energy entry (the mean gap
is used where the source carries no stability value). Split: 70/10/20 at formula level (seed 42). The gap utility u_g is normalised
within source: 0 for a zero gap, otherwise the empirical-CDF rank among the positive-gap
oxide formulas of that source; a formula present in several sources takes the mean.
Outputs: results/b0_T_ox.csv, b0_known_formulas.csv, b0_provenance.csv, b0_summary.json
"""
from __future__ import annotations
import json
import numpy as np
import pandas as pd
import b0_common as B
from composition_cvae_common import load_material_table, parse_formula
import a9_common as K

LOW_HULL = 0.05  # eV per atom, Wolverton energy above hull

QUANTITY = {
    "castelli_perovskites": ("heat of formation e_form (eV, per formula record as supplied)", "GLLB-SC gap (eV)"),
    "wolverton_oxides": ("energy above hull e_hull (eV per atom)", "PBE gap (eV)"),
    "double_perovskites_gap": ("not supplied", "GLLB-SC gap (eV)"),
}


def main():
    t = load_material_table(B.ROOT, include_double=True)
    t["key"] = t["formula"].map(B.formula_key)
    t["elements"] = t["formula"].map(lambda f: sorted(parse_formula(f)))
    t["pure_oxide"] = t["elements"].map(lambda e: ("O" in e) and not (set(e) & B.OTHER_ANIONS) and len(e) >= 2)
    pd.DataFrame({"key": sorted(set(t["key"]))}).to_csv(B.RESULTS / "b0_known_formulas.csv", index=False)

    ox = t[t["pure_oxide"]].copy()
    per_source = []
    for src, g in ox.groupby("source_dataset"):
        if g["stability_known"].iloc[0] == 1:
            g = g.sort_values(["key", "stability"]).drop_duplicates("key", keep="first")[["key", "gap", "stability"]]
        else:
            g = g.groupby("key", as_index=False).agg(gap=("gap", "mean"))
            g["stability"] = np.nan
        pos = g["gap"] > 0
        u = np.zeros(len(g))
        if pos.any():
            ranks = g.loc[pos, "gap"].rank(method="average").to_numpy()
            u[pos.to_numpy()] = ranks / pos.sum()
        g = g.assign(u_g=u, source=src)
        per_source.append(g)
    ps = pd.concat(per_source, ignore_index=True)
    agg = ps.groupby("key").agg(u_g=("u_g", "mean"), gap_max=("gap", "max"),
                                sources=("source", lambda s: ";".join(sorted(set(s)))),
                                n_sources=("source", "nunique")).reset_index()
    first_formula = ox.drop_duplicates("key").set_index("key")["formula"]
    agg["formula"] = agg["key"].map(first_formula)
    wol = ps[ps["source"] == "wolverton_oxides"].set_index("key")["stability"]
    cas = ps[ps["source"] == "castelli_perovskites"].set_index("key")["stability"]
    agg["e_hull_wolverton"] = agg["key"].map(wol)
    agg["e_form_castelli"] = agg["key"].map(cas)
    # single-source DFT stability label used only as an evaluation target, never pooled
    agg["low_hull"] = agg["e_hull_wolverton"] <= LOW_HULL
    agg["wide_gap"] = agg["u_g"] >= 0.5
    agg["n_cations"] = agg["key"].map(lambda k: len(parse_formula(k)) - 1)
    agg["family_key"] = agg["key"].map(K.family_id)
    rng = np.random.default_rng(42)
    idx = rng.permutation(len(agg))
    n_tr, n_va = int(0.7 * len(agg)), int(0.1 * len(agg))
    split = np.empty(len(agg), dtype=object)
    split[idx[:n_tr]] = "train"; split[idx[n_tr:n_tr + n_va]] = "val"; split[idx[n_tr + n_va:]] = "test"
    agg["split"] = split
    # family-grouped split for the sensitivity check
    fams = agg["family_key"].unique()
    frng = np.random.default_rng(42); fperm = frng.permutation(len(fams))
    fsplit = {}
    cum = 0; target_tr, target_va = 0.7 * len(agg), 0.8 * len(agg)
    sizes = agg["family_key"].value_counts()
    for i in fperm:
        f = fams[i]
        fsplit[f] = "train" if cum < target_tr else ("val" if cum < target_va else "test")
        cum += int(sizes[f])
    agg["split_family"] = agg["family_key"].map(fsplit)
    agg = agg[["key", "formula", "sources", "n_sources", "n_cations", "gap_max", "u_g", "e_hull_wolverton", "e_form_castelli",
               "low_hull", "wide_gap", "family_key", "split", "split_family"]]
    agg.to_csv(B.RESULTS / "b0_T_ox.csv", index=False)

    prov = []
    for src, g in t.groupby("source_dataset"):
        o = g[g["pure_oxide"]]
        prov.append(dict(source=src, records=len(g), distinct_formulas=g["key"].nunique(),
                         pure_oxide_records=len(o), distinct_oxide_formulas=o["key"].nunique(),
                         oxide_formulas_gap_positive=int(ps[(ps["source"] == src) & (ps["gap"] > 0)].shape[0]),
                         stability_quantity=QUANTITY[src][0], gap_quantity=QUANTITY[src][1]))
    prov = pd.DataFrame(prov); prov.to_csv(B.RESULTS / "b0_provenance.csv", index=False)
    summ = dict(T_full_records=int(len(t)), T_full_distinct_formulas=int(t["key"].nunique()),
                T_full_pure_oxide_records=int(t["pure_oxide"].sum()),
                T_full_gap_zero_records=int((t["gap"] == 0).sum()),
                T_ox_formulas=int(len(agg)),
                T_ox_split=agg["split"].value_counts().to_dict(),
                T_ox_split_family=agg["split_family"].value_counts().to_dict(),
                T_ox_gap_positive=int((agg["u_g"] > 0).sum()),
                T_ox_u_g_ge_0p5=int((agg["u_g"] >= 0.5).sum()),
                T_ox_in_multiple_sources=int((agg["n_sources"] > 1).sum()),
                T_ox_n_cations=agg["n_cations"].value_counts().sort_index().to_dict(),
                T_ox_families=int(agg["family_key"].nunique()),
                test_formulas=int((agg["split"] == "test").sum()),
                test_wide_gap=int(((agg["split"] == "test") & agg["wide_gap"]).sum()),
                test_low_hull=int(((agg["split"] == "test") & agg["low_hull"]).sum()),
                test_by_n_cations=agg[agg["split"] == "test"]["n_cations"].value_counts().sort_index().to_dict(),
                test_wide_gap_by_n_cations=agg[(agg["split"] == "test") & agg["wide_gap"]]["n_cations"].value_counts().sort_index().to_dict(),
                test_low_hull_by_n_cations=agg[(agg["split"] == "test") & agg["low_hull"]]["n_cations"].value_counts().sort_index().to_dict(),
                low_hull_total=int(agg["low_hull"].sum()), low_hull_threshold_eV_per_atom=LOW_HULL)
    json.dump(summ, open(B.RESULTS / "b0_summary.json", "w"), indent=1, default=int)
    print(prov.to_string()); print(json.dumps(summ, indent=1, default=int))


if __name__ == "__main__":
    main()
