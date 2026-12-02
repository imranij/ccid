"""b2_arm_c.py -- arm C, ion substitution (Hautier et al. 2011 probabilities via pymatgen).

Logic reused from analysis/a9_fourarm/a9_arm_c_substitution.py (_parent_species,
_admissible_tuples, generate) and a9_counts.arm_c (fraction vector, non-vocabulary
booking).  The only change of design is the parent pool:

  parents = development-split formulas (train + val) of results/b0_T_ox.csv for which
  pymatgen's first oxidation-state guess assigns O2- and a positive integer state to
  every other element, and every parent species is in the Hautier lambda table
  ("qualifying parents").  Parents with no admissible tuple at the threshold cannot be
  sampled and are counted separately.

Replacement ions: positive species of the 40 whitelist cations (a9 C3).  Threshold on
the joint probability: 1e-3 (primary); 1e-2 and 1e-4 as sensitivity (top-4 only).
Sampling (a9 C7): parent uniform over sampleable parents, tuple proportional to its joint
probability.  RNG: numpy default_rng(SEED_BASE[threshold] + run), runs 0-4,
20,000 proposals per run.  The same proposals are filtered at top_cations=4 and 3.

Outputs
  results/b2_draws_C_top4.csv, b2_draws_C_top3.csv
  results/b2_draws_C_thr1e-2_top4.csv, b2_draws_C_thr1e-4_top4.csv
  results/b2_decoded_C_run<r>.npy, b2_vocab_C.json     (primary threshold vectors)
  results/b2_arm_c_parents.json                        parent pool statistics
  results/b2_arm_c_summary.csv                         per threshold x K x run metrics
"""
from __future__ import annotations

import os as _os, pathlib as _pl, sys
_CCID_ROOT = _os.environ.get("CCID_ROOT") or str(_pl.Path(__file__).resolve().parents[2])  # repo root
sys.path.insert(0, _CCID_ROOT + "/analysis/b2_baselines")
import b2_common as W  # noqa: E402

import json, time  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from pymatgen.core import Composition, Species  # noqa: E402
from pymatgen.analysis.structure_prediction.substitution_probability import (  # noqa: E402
    SubstitutionProbability)

import a9_arm_c_substitution as SUB  # noqa: E402
from generate_composition_candidates import composition_vector  # noqa: E402

C = W.C
R = W.RESULTS
THRESHOLDS = {"1e-3": 1e-3, "1e-2": 1e-2, "1e-4": 1e-4}
SEED_BASE = {"1e-3": 2_050_000, "1e-2": 2_050_100, "1e-4": 2_050_200}


def build_parents() -> dict:
    p = SubstitutionProbability()
    wl = W.whitelist_cations()
    repl = sorted([s for s in p.species if s.oxi_state > 0 and str(s.element) in wl], key=str)
    d = W.dev_table()
    reasons: dict[str, int] = {}
    qual = []
    for f, key, src, nc in zip(d["formula"], d["key"], d["sources"], d["n_cations"]):
        info, why = SUB._parent_species(f)
        if info is None:
            reasons[why] = reasons.get(why, 0) + 1
            continue
        if any(Species(el, q) not in p.species for el, q, _ in info["sites"]):
            reasons["species not in Hautier lambda table"] = reasons.get(
                "species not in Hautier lambda table", 0) + 1
            continue
        qual.append(dict(parent=f, parent_key=key, source=src, n_cations=int(nc),
                         sites=info["sites"], n_O=info["n_O"]))
    out = dict(n_development_formulas=int(len(d)), excluded=reasons,
               n_qualifying=len(qual),
               qualifying_by_n_cations=pd.Series([q["n_cations"] for q in qual])
               .value_counts().sort_index().to_dict(),
               development_by_n_cations=d["n_cations"].value_counts().sort_index().to_dict(),
               n_replacement_species=len(repl), thresholds={})
    per_thr = {}
    for name, thr in THRESHOLDS.items():
        SUB.THRESHOLD = thr                      # module global read by _admissible_tuples
        ps = []
        for q in qual:
            tup = SUB._admissible_tuples(q["sites"], q["n_O"], p, repl)
            if tup:
                ps.append(dict(q, tuples=[list(t) for t, _ in tup], probs=[pr for _, pr in tup]))
        per_thr[name] = ps
        out["thresholds"][name] = dict(
            threshold=thr, n_sampleable_parents=len(ps),
            sampleable_by_n_cations=pd.Series([q["n_cations"] for q in ps])
            .value_counts().sort_index().to_dict(),
            admissible_tuples_median=float(np.median([len(q["tuples"]) for q in ps])),
            admissible_tuples_max=int(max(len(q["tuples"]) for q in ps)),
            admissible_tuples_total=int(sum(len(q["tuples"]) for q in ps)))
    SUB.THRESHOLD = 1e-3
    return out, per_thr


def proposals(seed: int, parents: list) -> tuple[pd.DataFrame, np.ndarray, np.ndarray]:
    g = SUB.generate(seed, W.N, {"parents": parents})
    pk = {q["parent"]: q["parent_key"] for q in parents}
    g["parent_key"] = g["parent"].map(pk)
    voc = list(W.vocab())
    vec = np.vstack([composition_vector(f, voc) for f in g["pre_filter_formula"]])
    vset = set(voc)
    nonv = np.array([not set(Composition(f).get_el_amt_dict()) <= vset
                     for f in g["pre_filter_formula"]])
    return g, vec, nonv


def filtered(g, vec, nonv, K, run, seed) -> pd.DataFrame:
    voc = list(W.vocab())
    cand = C.decode_batch(vec, voc, top_cations=K)
    cand.loc[nonv, ["valid", "charge_balanced"]] = False
    cand.loc[nonv, "status"] = "element outside 77-element vocabulary"
    cand.loc[nonv, "formula"] = g.loc[nonv, "pre_filter_formula"].values
    df = W.draws_frame(cand, run)
    for col in ("parent", "parent_key", "substitution", "n_substituted_sites", "joint_prob",
                "pre_filter_formula"):
        df[col] = g[col].values
    df["pre_filter_key"] = [W.B.formula_key(f) for f in g["pre_filter_formula"]]
    df["rng_seed"] = seed
    return df


def c_metrics(df: pd.DataFrame) -> dict:
    v = df[df["valid"]]
    dk = W.dev_keys()
    m = W.run_metrics(df)
    m.update(share_valid_in_development=float(v["key"].isin(dk).mean()),
             share_valid_returns_parent=float((v["key"] == v["parent_key"]).mean()),
             share_valid_keeps_substituted_formula=float(
                 (v["key"] == v["pre_filter_key"]).mean()),
             mean_substituted_sites=float(df["n_substituted_sites"].mean()),
             n_distinct_parents_drawn=int(df["parent"].nunique()))
    return m


def main():
    t0 = time.time()
    voc = list(W.vocab())
    (R / "b2_vocab_C.json").write_text(json.dumps(voc))
    info, per_thr = build_parents()
    W.save_json(info, R / "b2_arm_c_parents.json")
    print(json.dumps(info, indent=1, default=str), f"{time.time()-t0:.0f}s", flush=True)

    summ = []
    for name in ("1e-3", "1e-2", "1e-4"):
        Ks = (4, 3) if name == "1e-3" else (4,)
        frames = {K: [] for K in Ks}
        for run in W.RUNS:
            seed = SEED_BASE[name] + run
            g, vec, nonv = proposals(seed, per_thr[name])
            if name == "1e-3":
                np.save(R / f"b2_decoded_C_run{run}.npy", vec.astype(np.float32))
            for K in Ks:
                df = filtered(g, vec, nonv, K, run, seed)
                frames[K].append(df)
                m = c_metrics(df)
                m.update(threshold=name, K=K, run=run, rng_seed=seed)
                summ.append(m)
                print(name, K, run, round(m["validity"], 4), m["distinct_valid"],
                      round(m["share_valid_in_development"], 3),
                      round(m["share_valid_returns_parent"], 3), f"{time.time()-t0:.0f}s",
                      flush=True)
        for K in Ks:
            tag = "" if name == "1e-3" else f"_thr{name}"
            pd.concat(frames[K], ignore_index=True).to_csv(R / f"b2_draws_C{tag}_top{K}.csv",
                                                           index=False)
    pd.DataFrame(summ).to_csv(R / "b2_arm_c_summary.csv", index=False)
    print(f"done {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
