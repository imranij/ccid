# Comparative Evaluation of Machine Learning, Random Sampling and Ion Substitution for Generating Ceramic Oxide Compositions

This repository holds the code, trained models, generated proposals, result tables and tests for the paper below.

> Imran, M. Nouioua, T. S. Tamir. *Comparative Evaluation of Machine Learning, Random Sampling and Ion Substitution for Generating Ceramic Oxide Compositions.*

The code is kept on GitHub at https://github.com/imranij/ccid. The archived copy has the Zenodo concept DOI [10.5281/zenodo.23565589](https://doi.org/10.5281/zenodo.23565589), which always resolves to the latest version.

## The study

The paper compares six ways of proposing ceramic oxide compositions, and every proposal passes through one and the same chemical filter. Four of the methods use no learned model, namely uniform random sampling of cations, sampling by element frequency in the training data, frequency sampling restricted to wide-gap records, and a closed-shell rule that draws only cations whose d or f shell is empty or full at their highest oxidation state. The fifth method is data-mined ion substitution into known oxides (Hautier et al., through pymatgen), and the sixth is a conditional variational autoencoder trained on an oxide-only table of 3,809 formulas (CVAE-ox). Each method makes 20,000 proposals per run in five runs.

The filter output is evaluated in four ways. Proportions (validity, distinct valid formulas, and the share of them that pass an electron-counting check) are read against the model-free methods. Absolute yield counts the distinct, novel and chemically acceptable formulas per 20,000 proposals. Held-out rediscovery counts how many withheld test formulas of the oxide table a method produces. The conditioning test asks whether the learned model's output follows the band-gap utility it is asked for. Differences between methods carry seed-level intervals from a hierarchical bootstrap and exact permutation tests with Holm correction.

## Repository layout

| Path | Contents |
|---|---|
| `analysis/b0_data/` | Oxide table, its formula-level split, the set of known formulas and the shared formula key (`b0_common.formula_key`). |
| `analysis/b1_models/` | Training, selection and generation of the learned models (CVAE-ox with the 1,130-epoch and 150-epoch schedules, and CVAE-full). Checkpoints and training histories are in `checkpoints/`. |
| `analysis/b2_baselines/` | The model-free methods, ion substitution, a parametrised copy of the filter, its agreement check and the filter sensitivity runs. |
| `analysis/b3_collapse/` | Latent-collapse diagnostics of full-table models (Supplementary Information). |
| `analysis/b4_energetics/` | Re-analysis of the existing exploratory energetic screen (Supplementary Information). No structure is relaxed here. |
| `analysis/b6_stats/` | Run table, pairwise statistics, rediscovery, conditioning, filter sensitivity and the LaTeX table bodies. |
| `analysis/b7_figures/` | Every figure of the paper and the Supplementary table bodies on collapse and energetics. |
| `analysis/b8_si/` | Supplementary tables on data provenance and the reachable output space of the filter. |
| `analysis/b9_writing/` | Small counts quoted in the text and the Supplementary tables on model selection. |
| `tests/` | Test suite (pytest). |
| `results/` | Every result file. Files of the analyses above start with `b0_` to `b9_`. |
| `dgx/` | Composition-CVAE code with the filter (`decode_composition_vector`), and the deposited full-table checkpoint. |
| `analysis/a1_*` to `analysis/a11_*` | Supporting and archived analyses (see the section below). |

## Tables and figures

Script paths in the table are relative to `analysis/` and result files are in `results/`. Table bodies are LaTeX `tabular` environments that the paper inputs unchanged. Where two scripts are listed, the first writes the result file and the second writes the table body or figure from it.

| Item | Label | Script | Result file |
|---|---|---|---|
| Table 1, composition generators and their baselines | `tab:related` | none (taken from the cited papers) | none |
| Table 2, proposal methods | `tab:arms` | `b2_baselines/b2_arms_modelfree.py` | `b2_arm_weights.csv` |
| Table 3, counts and proportions | `tab:counts` | `b6_stats/b6_runtable.py`, `b6_stats/b6_tables.py` | `b6_arm_summary.csv` |
| Table 4, differences from CVAE-ox | `tab:pairwise` | `b6_stats/b6_pairwise.py`, `b6_stats/b6_tables.py` | `b6_pairwise.csv` |
| Table 5, held-out rediscovery | `tab:rediscovery` | `b6_stats/b6_runtable.py`, `b6_stats/b6_tables.py` | `b6_rediscovery.csv` |
| Table 6, conditioning response | `tab:conditioning` | `b6_stats/b6_conditioning.py`, `b6_stats/b6_tables.py` | `b6_conditioning.csv`, `b6_conditioning_profile_matched.csv` |
| Figure 1, evaluation set-up | `fig:concept` | `b7_figures/b7_fig1_concept.py` | none (diagram) |
| Figure 2, data and proposal methods | `fig:methods` | `b7_figures/b7_fig2_methods.py` | `b0_summary.json`, `b2_arm_weights.csv`, `b2_arm_c_parents.json` |
| Figure 3, the filter on a worked example | `fig:filter` | `b7_figures/b7_fig3_filter.py` | `b7_fig3_worked_example.json` (from `b1_decoded_D_run0.npy`, `b1_draws_D_top4.csv`) |
| Figure 4, validity, distinct valid and selectivity | `fig:counts` | `b7_figures/b7_fig4_counts.py` | `b6_run_table.csv` |
| Figure 5, yield | `fig:yield` | `b7_figures/b7_fig5_yield.py` | `b6_run_table.csv`, `b6_cumulative.csv` |
| Figure 6, held-out rediscovery | `fig:rediscovery` | `b7_figures/b7_fig6_rediscovery.py` | `b6_rediscovery.csv`, `b6_rediscovery_breakdown.csv` |
| Figure 7, response to the requested gap utility | `fig:conditioning` | `b7_figures/b7_fig7_conditioning.py` | `b6_conditioning.csv`, `b6_conditioning_tests.csv` |
| Table S1, records per source (full table) | `tab:si-provenance` | `b0_data/b0_build_tables.py`, `b8_si/b8_si_data.py` | `b0_provenance.csv`, `b8_si_data_counts.json` |
| Table S2, oxide table | `tab:si-oxtable` | `b8_si/b8_si_data.py` | `b8_si_data_counts.json` |
| Table S3, whitelist and oxidation states | `tab:si-whitelist` | `b8_si/b8_si_data.py` | `b8_si_data_counts.json` |
| Table S4, reachable output space | `tab:si-reachable` | `b8_si/b8_si_filter.py` | `b8_si_filter_facts.json` |
| Table S5, filter sensitivity | `tab:si-filter-sens` | `b6_stats/b6_filter_sens.py`, `b6_stats/b6_tables.py` | `b6_filter_sensitivity.csv` |
| Table S6, selection grid of CVAE-ox | `tab:si-grid` | `b1_models/b1_ox_grid.py`, `b9_writing/b9_si_model_tables.py` | `b1_selection_grid.csv`, `b1_short_selection_grid.csv` |
| Table S7, training schedules | `tab:si-schedule` | `b1_models/b1_schedule_compare.py`, `b9_writing/b9_memorisation_pooled.py`, `b9_writing/b9_si_model_tables.py` | `b1_schedule_comparison.csv`, `b1_family_split.json`, `b1_short_family_split.json`, `b6_variance_split.csv`, `b9_memorisation_pooled.csv` |
| Table S8, model variants | `tab:si-variants` | `b6_stats/b6_runtable.py`, `b6_stats/b6_tables.py` | `b6_arm_summary.csv` |
| Table S9, counts at the three-cation setting | `tab:si-counts-top3` | `b6_stats/b6_runtable.py`, `b6_stats/b6_tables.py` | `b6_arm_summary.csv` |
| Table S10, cation-count distribution | `tab:si-cation-counts` | `b9_writing/b9_novel_binaries.py` | `b9_cation_counts.csv` |
| Table S11, overlap between methods | `tab:si-overlap` | `b6_stats/b6_runtable.py`, `b6_stats/b6_tables.py` | `b6_overlap.csv` |
| Table S12, substitution threshold | `tab:si-csub` | `b6_stats/b6_runtable.py`, `b6_stats/b6_tables.py` | `b6_arm_summary.csv`, `b6_rediscovery.csv` |
| Table S13, latent-collapse diagnostics | `tab:si-collapse` | `b3_collapse/b3_diagnostics.py`, `b3_collapse/b3_make_table.py`, `b7_figures/b7_si_tables.py` | `b3_collapse_cells.csv`, `b3_clamp_summary.json` |
| Table S14, energetic screen protocol | `tab:si-energetics-protocol` | `b4_energetics/b4_energetics.py`, `b7_figures/b7_si_tables.py` | `b4_protocol_counts.csv`, `b4_sample_composition.csv`, `b4_search_uncertainty.csv` |
| Table S15, decomposition energies | `tab:si-energetics` | `b4_energetics/b4_energetics.py`, `b7_figures/b7_si_tables.py` | `b4_stratified.csv` |
| Figure S1, filter sensitivity | `fig:si-filter` | `b7_figures/b7_figS3_filter.py` | `b6_filter_sensitivity.csv` |
| Figure S2, training curves | `fig:si-training` | `b7_figures/b7_figS4_training.py` | `b1_ox_models.csv`, `b1_short_ox_models.csv`, `b1_models/checkpoints/*_history.csv` |
| Figure S3, latent-collapse diagnostics | `fig:si-collapse` | `b7_figures/b7_figS1_collapse.py` | `b3_collapse_table.csv` |
| Figure S4, exploratory energetic screen | `fig:si-energetics` | `b7_figures/b7_figS2_energetics.py` | `b4_figure_data.csv` |

Numbers are those printed in the compiled paper and Supplementary Information. The figure scripts keep their original file names, so `b7_figS3_filter.py` writes `figS3_filter.pdf`, which prints as Figure S1 (likewise S4 to S2, S1 to S3 and S2 to S4). Numbers quoted in the text come from `results/b6_numbers.md` and `results/b6_numbers.json`, where every value is listed with the file and column it is read from. Further counts quoted in the text are in `results/b9_anion_mismatch.csv`, `b9_novel_binaries.csv` and `b9_hfzral_records.json`.

## Setup

### Software

All b-series analyses and the tests ran with Python 3.13.18 on a CPU with 2 cores and 7 GB of memory, one thread per job. The exact package versions are pinned in `requirements-analysis.txt`.

| Package | Version |
|---|---|
| Python | 3.13.18 |
| torch | 2.15.0 (run on the CPU) |
| numpy | 2.5.3 |
| pandas | 3.0.5 |
| scipy | 1.18.1 |
| scikit-learn | 1.9.1 |
| matplotlib | 3.11.2 |
| pymatgen | 2026.10.24 (pymatgen-core 2026.10.31) |
| pytest | 9.1.1 |

```bash
pip install -r requirements-analysis.txt
```

The archived structure relaxations (`analysis/a4_umlip`, `a7_quality`, `a9_fourarm`) also used matminer, ASE, CHGNet, MACE, PyXtal and ElMD in a separate Python 3.11 environment. Their versions are listed at the end of `requirements-analysis.txt`. None of them is needed to reproduce the paper from the files in this repository.

### Datasets

The source datasets are public and are not redistributed here. Download them to these paths, relative to the repository root.

| File | Source | SHA-256 |
|---|---|---|
| `shared_datasets/matminer/castelli_perovskites.json.gz` | Matminer, `load_dataset("castelli_perovskites")` | `fc8b44d7213515f9bc2ef3a5a5d3e4b946b321c1311f14c8be31f857b61b10d7` |
| `shared_datasets/matminer/wolverton_oxides.json.gz` | Matminer, `load_dataset("wolverton_oxides")` | `3e66c2a5bd23dac335f045210258ca14babf730824bf989b0127640c24bcb78b` |
| `shared_datasets/matminer/double_perovskites_gap.json.gz` | Matminer, `load_dataset("double_perovskites_gap")` | `746072db995ec46f44b67c3f55fccdc24a7ec6233be1b96cc52dab8db4bf0ba4` |
| `Paper_1_Uncertainty_Calibrated_Data_Repair_for_Ceramic_Materials/data/dielectric_constant.json.gz` | Materials Project dielectric dataset ([figshare](https://ndownloader.figshare.com/files/13213475)) | `8eb24812148732786cd7c657eccfc6b5ee66533429c2cfbcc4f0059c0295e8b6` |

The three Matminer files build the full table of 25,148 records. The dielectric file is read only by the archived analyses in `analysis/a1_*` and `analysis/a5_*`, and `analysis/a5_*` also reads `shared_datasets/matminer/phonon_dielectric_mp.json.gz`. The loader skips a missing file without an error, so check the files before building the tables. `python -m pytest tests/test_datasets.py` compares the checksums of the files that are present.

### Paths

Every script finds the repository root from its own location. To run the scripts from a copy elsewhere, set the environment variable `CCID_ROOT` to the repository path. Scripts that write LaTeX table bodies or figure files put them in a folder `rev3` next to the repository by default (`rev3/ms`, `rev3/si` and `rev3/figs`). The variables `REV3_ROOT`, `B6_REV_DIR` and `B7_FIG_DIR` and the option `--si-dir` change this folder.

## Reproducing the paper

Run the steps below from the repository root, in this order, with one thread per job.

```bash
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
```

The times are wall-clock times on the 2-core CPU, read from the run logs. Times marked with an asterisk come from a re-run of the step on a fresh copy of the repository, which reproduced the stored result files byte for byte (apart from timing fields).

| Step | Commands | Time |
|---|---|---|
| 1. Oxide table and known formulas | `python analysis/b0_data/b0_build_tables.py` | 4 s* |
| 2. Model-free methods | `python analysis/b2_baselines/b2_arms_modelfree.py` | 2.0 min |
| | `python analysis/b2_baselines/b2_arm_c.py` | 1.4 min |
| | `python analysis/b2_baselines/b2_filter_verify.py` | 0.5 min* |
| | `python analysis/b2_baselines/b2_filter_sensitivity.py` | 1.5 min |
| | `python analysis/b2_baselines/b2_descriptives.py` | 1.9 min |
| 3a. CVAE-ox, 150-epoch schedule | `python analysis/b1_models/b1_ox_grid.py --schedule short` | 3.0 min |
| | `python analysis/b1_models/b1_ox_final.py --schedule short` | 3.1 min |
| | `python analysis/b1_models/b1_family_split.py --schedule short` | 0.3 min |
| | `python analysis/b1_models/b1_check_wrapper.py` | 0.5 min* |
| 3b. CVAE-full | `python analysis/b1_models/b1_full.py` | 8.5 min |
| 3c. CVAE-ox, 1,130-epoch schedule | `python analysis/b1_models/b1_ox_grid.py --schedule long` | 15.6 min |
| | `python analysis/b1_models/b1_ox_final.py --schedule long` | 8.9 min |
| | `python analysis/b1_models/b1_family_split.py --schedule long` | 1.5 min |
| 3d. Summaries of the learned models | `python analysis/b1_models/b1_run_stats.py` | 10 s* |
| | `python analysis/b1_models/b1_summary.py` | 3 s* |
| | `python analysis/b1_models/b1_schedule_compare.py` | 3 s* |
| 4. Latent-collapse diagnostics | `python analysis/b3_collapse/b3_check_equivalence.py <scratch folder>` | 15 s |
| | `bash analysis/b3_collapse/b3_run_all.sh` | 15.2 min |
| | `python analysis/b3_collapse/b3_clamp_trace.py` | 5 s |
| | `python analysis/b3_collapse/b3_diagnostics.py` | 2.8 min |
| | `python analysis/b3_collapse/b3_make_table.py` | 1 s* |
| 5. Exploratory energetic screen | `python analysis/b4_energetics/b4_energetics.py` | 5 s* |
| 6. Statistics and main-text tables | `bash analysis/b6_stats/b6_run_all.sh` | 13.8 min |
| 7. Figures and SI tables on collapse and energetics | `python analysis/b7_figures/b7_fig1_concept.py` (and the same for `b7_fig2` to `b7_fig7` and `b7_figS1` to `b7_figS4`) | 1 to 3 s each* |
| | `python analysis/b7_figures/b7_si_tables.py` | 1 s* |
| 8. SI tables on data and filter | `python analysis/b8_si/b8_si_data.py` | 5 s* |
| | `python analysis/b8_si/b8_si_filter.py` | 17 s* |
| 9. Counts for the text and SI tables on the learned model | `python analysis/b9_writing/b9_anion_mismatch.py` | 2 s* |
| | `python analysis/b9_writing/b9_memorisation_pooled.py` | 3 s* |
| | `python analysis/b9_writing/b9_si_model_tables.py` | 2 s* |
| | `python analysis/b9_writing/b9_novel_binaries.py` | 20 s* |
| 10. Tests | `python -m pytest` | 10 s* |

The full sequence takes about 1 h 25 min. Step 3a must come before step 3c, because `b1_check_wrapper.py` compares against a 150-epoch checkpoint and `b1_run_stats.py` reads the draws of both schedules. Step 6 reads the outputs of steps 1 to 3, and steps 7 to 9 read the outputs of the steps before them.

The `b6` driver clears its cache in `analysis/b6_stats/cache/` and runs `b6_runtable.py`, `b6_pairwise.py`, `b6_conditioning.py`, `b6_filter_sens.py` and `b6_tables.py`, then the checks in `test_b6.py`, and it writes one log per script to `analysis/b6_stats/logs/`. The slowest part is the filter sensitivity grid, which takes about 11.5 min.

### Random seeds

Every random draw in the b-series analyses uses a fixed seed. The model-free method with index a, filter setting K and run r uses the NumPy seed 2,000,000 + 10,000 a + 100 K + r (`b2_common.rng_seed`), and ion substitution uses 2,050,000 + r at the primary threshold. Run k of a learned model uses training seed k and generation seed k. The selection grid uses training seed 100 and generation seeds 100 to 102. The oxide table split uses seed 42, and the bootstrap of `b6_pairwise.py` uses the base seed 20261125. Every draws file also stores the seed of each row (`rng_seed`, or `train_seed` and `gen_seed`).

## Tests

The command `python -m pytest` runs the test suite in `tests/` in about 10 s on one core; it checks the formula key, the agreement of the re-implemented filter with the project filter, the chemical acceptability check, the oxide table and its splits, the schema of every proposal file and the statistics outputs, including the checks in `analysis/b6_stats/test_b6.py`.

## Supporting and archived analyses

The folders `analysis/a1_*` to `analysis/a11_*` and `dgx/` hold supporting analyses on the full table and on the Composition-CVAE trained on it. They are kept unchanged because several b-series scripts import code or read files from them. Their own result files start with `a1_` to `a11_` in `results/`, and each `results/aN_REPORT.md` describes one folder.

| Path | Contents |
|---|---|
| `dgx/code/` | Composition-CVAE model, data loader (`load_material_table`) and the filter `decode_composition_vector`, which every proposal in the paper passes through. Also the real-data screening scripts of the project. |
| `dgx/outputs_dgx/` | The deposited full-table checkpoint (trained with a batch-total KL floor), its training history and its generated samples. The latent-collapse analysis in `analysis/b3_collapse/` uses it. |
| `analysis/a1_stage1/` | Property-based screening of the real-data tables and checks that the deposited screening outputs reproduce. |
| `analysis/a2_generative/` | Generation runs of the deposited checkpoint, random controls and condition sweeps. `a2_common.decode_batch` is the filter wrapper used by the b-series. |
| `analysis/a3_novelty/` | Nearest-neighbour novelty (Element Mover's Distance) and substitution families. |
| `analysis/a4_umlip/` | Structure hypotheses and CHGNet and MACE-MP-0 relaxations, the inputs of the exploratory energetic screen. |
| `analysis/a5_surrogate/` | Composition-only property surrogates. They are not used in the paper. |
| `analysis/a6_figures/` | Figures of the archived analyses. |
| `analysis/a7_quality/` | Comparison of candidate quality. `a7_chem_sanity.annotate` is the chemical acceptability check used by the b-series. |
| `analysis/a8_retrain/` | Loss variants of the full-table model with per-dimension free bits, and their checkpoints. |
| `analysis/a9_fourarm/` | Four-method comparison with the full-table model. It provides the ion-substitution code reused by `b2_arm_c.py`, the family definition `a9_common.family_id` and the relaxations re-analysed in `b4_energetics.py`. |
| `analysis/a10_reaudit/`, `analysis/a11_second_opinion/` | Audits that regenerate the a9 comparison per seed and check its statistics independently. |

## File names worth knowing

* In the b1 files, arm `D` is CVAE-ox with the 1,130-epoch schedule and `Dshort` is the 150-epoch schedule. Two older summary files, `results/b1_short_draws_run_stats.csv` and `results/b1_short_training_summary.csv`, label the 150-epoch model `D`. Their values equal the `Dshort` rows of `results/b1_draws_run_stats.csv` and `results/b1_training_summary.csv`, and `b6_runtable.py` reads the first one only for a cross-check.
* Some model tags and one `--loss` option value in `analysis/a8_retrain/` and `analysis/b3_collapse/` use a short label inherited from `a8_train.py` for the batch-total KL floor of `composition_cvae_common.cvae_loss`. The labels are kept because the checkpoint file names are built from them, and `b3_common.MODELS` maps every tag to its floor type.
* Proposal files follow one pattern, `results/b<k>_draws_<METHOD>_top<K>.csv`, where K = 4 is the primary filter setting and K = 3 the sensitivity setting. Read them with `keep_default_na=False` so that empty keys stay empty, and select `valid == True` before counting formulas.

## Not included

* The source datasets (public, see Setup).
* Run logs (`*.log`) and the caches that the scripts rebuild (`analysis/b6_stats/cache/`).
* The trained surrogate models of `analysis/a5_surrogate/` (69 to 313 MB each, above the GitHub file limit), which the `a5_train_*.py` scripts regenerate.
* External database cross-checks and DFT calculations.

## Citation

Please cite the paper above and the archived version of this repository, https://doi.org/10.5281/zenodo.23565589.
