# b6 headline numbers

Reference learned arm for comparisons: **D** (CVAE-ox).

Per-run values are mean and s.d. over 5 runs of 20,000 proposals. Differences are arm minus reference arm; intervals are 95% hierarchical-bootstrap percentile intervals (2,000 replicates); p is the exact run-level permutation p (252 splits, smallest 0.0079); p_holm is Holm-adjusted within the comparison family.

## Headline values

### Counts, top-4 (b6_arm_summary.csv, columns <metric>_mean, <metric>_std)

| Method | Validity | Distinct valid | Selectivity | Yield | Families |
|---|---|---|---|---|---|
| Random (A) | 0.640 ± 0.003 | 8052.2 ± 34.4 | 0.189 ± 0.002 | 1459.0 ± 18.7 | 3897.6 ± 21.5 |
| Frequency (B) | 0.604 ± 0.003 | 5697.8 ± 51.6 | 0.355 ± 0.005 | 1928.6 ± 35.0 | 2800.0 ± 30.0 |
| Gap frequency (Bgap) | 0.569 ± 0.004 | 7516.0 ± 75.0 | 0.521 ± 0.005 | 3782.8 ± 36.5 | 2155.4 ± 30.4 |
| Closed-shell rule (R) | 0.542 ± 0.004 | 5568.4 ± 98.4 | 0.674 ± 0.004 | 3666.0 ± 76.0 | 2809.4 ± 34.2 |
| Ion substitution (C) | 0.592 ± 0.001 | 705.8 ± 6.1 | 0.463 ± 0.006 | 144.0 ± 4.6 | 158.4 ± 3.3 |
| CVAE-ox (D) | 0.308 ± 0.020 | 2774.8 ± 137.3 | 0.608 ± 0.052 | 1482.2 ± 110.6 | 674.4 ± 28.5 |
| CVAE-ox (masked) (Dmasked) | 0.613 ± 0.030 | 5994.8 ± 471.0 | 0.506 ± 0.042 | 2786.6 ± 143.3 | 1507.6 ± 158.5 |
| CVAE-ox (150 epochs) (Dshort) | 0.656 ± 0.062 | 235.0 ± 62.3 | 0.801 ± 0.081 | 170.2 ± 55.2 | 126.0 ± 30.9 |
| CVAE-ox (150 epochs, masked) (Dshortmasked) | 0.670 ± 0.070 | 243.2 ± 67.4 | 0.809 ± 0.077 | 178.2 ± 59.4 | 128.4 ± 33.3 |
| CVAE-full (Dfull) | 0.426 ± 0.068 | 1695.8 ± 376.8 | 0.672 ± 0.039 | 1061.0 ± 234.7 | 519.6 ± 74.4 |
| CVAE-full (masked) (Dfullmasked) | 0.643 ± 0.046 | 3162.0 ± 577.4 | 0.578 ± 0.009 | 1733.2 ± 330.3 | 944.2 ± 98.4 |
| Ion substitution ($10^{-2}$) (C_thr1e-2) | 0.449 ± 0.003 | 167.0 ± 0.0 | 0.497 ± 0.000 | 29.0 ± 0.0 | 72.0 ± 0.0 |
| Ion substitution ($10^{-4}$) (C_thr1e-4) | 0.655 ± 0.004 | 1900.2 ± 28.4 | 0.439 ± 0.008 | 485.0 ± 20.2 | 362.4 ± 7.5 |

### Counts, top-3 (b6_arm_summary.csv, columns <metric>_mean, <metric>_std)

| Method | Validity | Distinct valid | Selectivity | Yield | Families |
|---|---|---|---|---|---|
| Random (A) | 0.624 ± 0.003 | 7304.0 ± 48.5 | 0.220 ± 0.003 | 1535.2 ± 18.3 | 2640.0 ± 33.1 |
| Frequency (B) | 0.589 ± 0.004 | 4899.6 ± 16.9 | 0.386 ± 0.004 | 1802.0 ± 22.8 | 1786.0 ± 13.7 |
| Gap frequency (Bgap) | 0.551 ± 0.002 | 5351.0 ± 32.3 | 0.545 ± 0.007 | 2821.6 ± 38.2 | 1029.0 ± 25.5 |
| Closed-shell rule (R) | 0.534 ± 0.004 | 4779.8 ± 39.6 | 0.703 ± 0.006 | 3277.0 ± 32.7 | 1661.0 ± 18.6 |
| Ion substitution (C) | 0.586 ± 0.001 | 659.8 ± 7.0 | 0.413 ± 0.005 | 151.8 ± 3.5 | 156.4 ± 3.7 |
| CVAE-ox (D) | 0.368 ± 0.023 | 2255.6 ± 136.2 | 0.611 ± 0.053 | 1310.4 ± 53.5 | 485.6 ± 27.6 |
| CVAE-ox (masked) (Dmasked) | 0.601 ± 0.021 | 3871.8 ± 301.0 | 0.524 ± 0.042 | 1946.8 ± 89.0 | 822.0 ± 68.7 |
| CVAE-ox (150 epochs) (Dshort) | 0.679 ± 0.069 | 177.4 ± 51.0 | 0.825 ± 0.075 | 134.4 ± 45.1 | 91.4 ± 21.2 |
| CVAE-ox (150 epochs, masked) (Dshortmasked) | 0.686 ± 0.070 | 180.8 ± 53.6 | 0.842 ± 0.066 | 140.2 ± 48.4 | 91.6 ± 22.2 |
| CVAE-full (Dfull) | 0.468 ± 0.073 | 1300.8 ± 255.7 | 0.717 ± 0.028 | 891.6 ± 199.6 | 379.0 ± 46.4 |
| CVAE-full (masked) (Dfullmasked) | 0.640 ± 0.059 | 2127.0 ± 335.9 | 0.630 ± 0.018 | 1295.2 ± 233.7 | 596.4 ± 56.4 |

### Differences against the learned model (D), top-4 (b6_pairwise.csv, comparison=vs_learned)

| Metric | Method | Difference | 95% interval | p | p_holm |
|---|---|---|---|---|---|
| validity | A | 0.3323 | [0.2977, 0.3708] | 0.0079 | 0.0397 |
| distinct_valid | A | 5277 | [4961, 5633] | 0.0079 | 0.0397 |
| selectivity | A | -0.4187 | [-0.4634, -0.3708] | 0.0079 | 0.0397 |
| yield | A | -23.2 | [-175.4, 123.8] | 0.6587 | 0.6587 |
| hits_test_all | A | 25.8 | [1.8, 54.2] | 0.0079 | 0.0397 |
| hits_test_wide_gap | A | -4 | [-19.6, 12.8] | 0.0873 | 0.1746 |
| hits_test_low_hull | A | 22.4 | [15, 31] | 0.0079 | 0.0397 |
| precision_test_all | A | -0.006224 | [-0.01178, -0.0008142] | 0.0079 | 0.0397 |
| precision_test_wide_gap | A | -0.008479 | [-0.01307, -0.004346] | 0.0079 | 0.0397 |
| precision_test_low_hull | A | 0.002864 | [0.001939, 0.003917] | 0.0079 | 0.0397 |
| validity | B | 0.2964 | [0.2648, 0.3308] | 0.0079 | 0.0397 |
| distinct_valid | B | 2923 | [2651, 3204] | 0.0079 | 0.0397 |
| selectivity | B | -0.2534 | [-0.2986, -0.2044] | 0.0079 | 0.0397 |
| yield | B | 446.4 | [294.1, 594.8] | 0.0079 | 0.0397 |
| hits_test_all | B | 18.8 | [-1.2, 39.4] | 0.0079 | 0.0397 |
| hits_test_wide_gap | B | -4.2 | [-19.2, 10.8] | 0.0476 | 0.1429 |
| hits_test_low_hull | B | 21.2 | [14, 29.2] | 0.0079 | 0.0397 |
| precision_test_all | B | -0.00409 | [-0.009814, 0.001166] | 0.0079 | 0.0397 |
| precision_test_wide_gap | B | -0.007067 | [-0.01191, -0.002737] | 0.0079 | 0.0397 |
| precision_test_low_hull | B | 0.003874 | [0.00257, 0.005359] | 0.0079 | 0.0397 |
| validity | Bgap | 0.2613 | [0.2319, 0.2929] | 0.0079 | 0.0397 |
| distinct_valid | Bgap | 4741 | [4457, 5043] | 0.0079 | 0.0397 |
| selectivity | Bgap | -0.08701 | [-0.1324, -0.03836] | 0.0079 | 0.0397 |
| yield | Bgap | 2301 | [2095, 2498] | 0.0079 | 0.0397 |
| hits_test_all | Bgap | 6.2 | [-10.01, 23] | 0.0794 | 0.0794 |
| hits_test_wide_gap | Bgap | -1.6 | [-14.81, 10.8] | 0.5397 | 0.5397 |
| hits_test_low_hull | Bgap | 11.4 | [7.2, 16] | 0.0079 | 0.0397 |
| precision_test_all | Bgap | -0.008378 | [-0.0136, -0.003788] | 0.0079 | 0.0397 |
| precision_test_wide_gap | Bgap | -0.007933 | [-0.0125, -0.004123] | 0.0079 | 0.0397 |
| precision_test_low_hull | Bgap | 0.001554 | [0.0009861, 0.002204] | 0.0079 | 0.0397 |
| validity | R | 0.2343 | [0.1947, 0.275] | 0.0079 | 0.0397 |
| distinct_valid | R | 2794 | [2550, 3042] | 0.0079 | 0.0397 |
| selectivity | R | 0.06554 | [0.02011, 0.1135] | 0.0079 | 0.0397 |
| yield | R | 2184 | [1997, 2374] | 0.0079 | 0.0397 |
| hits_test_all | R | -15.4 | [-29, -3.2] | 0.0079 | 0.0397 |
| hits_test_wide_gap | R | -15.8 | [-27.8, -5.2] | 0.0079 | 0.0397 |
| hits_test_low_hull | R | 10 | [6.2, 14.6] | 0.0079 | 0.0397 |
| precision_test_all | R | -0.01034 | [-0.01545, -0.005973] | 0.0079 | 0.0397 |
| precision_test_wide_gap | R | -0.009188 | [-0.01365, -0.005303] | 0.0079 | 0.0397 |
| precision_test_low_hull | R | 0.001827 | [0.001117, 0.002668] | 0.0079 | 0.0397 |
| validity | C | 0.2839 | [0.2574, 0.3146] | 0.0079 | 0.0397 |
| distinct_valid | C | -2069 | [-2274, -1862] | 0.0079 | 0.0397 |
| selectivity | C | -0.1451 | [-0.1911, -0.09619] | 0.0079 | 0.0397 |
| yield | C | -1338 | [-1478, -1200] | 0.0079 | 0.0397 |
| hits_test_all | C | 55 | [42.48, 66.51] | 0.0079 | 0.0397 |
| hits_test_wide_gap | C | 11.4 | [0.1625, 21.14] | 0.0079 | 0.0397 |
| hits_test_low_hull | C | 25.8 | [23.97, 27.86] | 0.0079 | 0.0397 |
| precision_test_all | C | 0.2501 | [0.2337, 0.2691] | 0.0079 | 0.0397 |
| precision_test_wide_gap | C | 0.109 | [0.09938, 0.1207] | 0.0079 | 0.0397 |
| precision_test_low_hull | C | 0.07461 | [0.06808, 0.08206] | 0.0079 | 0.0397 |

### Held-out rediscovery, top-4, pooled over 5 runs (b6_rediscovery.csv, run=pooled)

| Method | Target set | Hits | Targets | Reachable | Precision | Enrichment vs Random |
|---|---|---|---|---|---|---|
| A | test_all | 75 | 763 | 147 | 0.0024 | 1.00 |
| A | test_wide_gap | 31 | 179 | 84 | 0.0010 | 1.00 |
| A | test_low_hull | 27 | 90 | 27 | 0.0009 | 1.00 |
| B | test_all | 85 | 763 | 147 | 0.0043 | 1.80 |
| B | test_wide_gap | 37 | 179 | 84 | 0.0019 | 1.90 |
| B | test_low_hull | 27 | 90 | 27 | 0.0014 | 1.59 |
| Bgap | test_all | 99 | 763 | 147 | 0.0038 | 1.57 |
| Bgap | test_wide_gap | 64 | 179 | 84 | 0.0024 | 2.46 |
| Bgap | test_low_hull | 17 | 90 | 27 | 0.0006 | 0.75 |
| R | test_all | 30 | 763 | 147 | 0.0015 | 0.63 |
| R | test_wide_gap | 21 | 179 | 84 | 0.0010 | 1.06 |
| R | test_low_hull | 10 | 90 | 27 | 0.0005 | 0.58 |
| C | test_all | 93 | 763 | 147 | 0.2274 | 95.11 |
| C | test_wide_gap | 43 | 179 | 84 | 0.1051 | 106.39 |
| C | test_low_hull | 27 | 90 | 27 | 0.0660 | 76.70 |
| D | test_all | 61 | 763 | 147 | 0.0069 | 2.87 |
| D | test_wide_gap | 48 | 179 | 84 | 0.0054 | 5.46 |
| D | test_low_hull | 0 | 90 | 27 | 0.0000 | 0.00 |
| Dmasked | test_all | 78 | 763 | 147 | 0.0037 | 1.53 |
| Dmasked | test_wide_gap | 57 | 179 | 84 | 0.0027 | 2.70 |
| Dmasked | test_low_hull | 7 | 90 | 27 | 0.0003 | 0.38 |
| Dshort | test_all | 16 | 763 | 147 | 0.0249 | 10.41 |
| Dshort | test_wide_gap | 14 | 179 | 84 | 0.0218 | 22.03 |
| Dshort | test_low_hull | 5 | 90 | 27 | 0.0078 | 9.03 |
| Dshortmasked | test_all | 16 | 763 | 147 | 0.0235 | 9.84 |
| Dshortmasked | test_wide_gap | 15 | 179 | 84 | 0.0221 | 22.32 |
| Dshortmasked | test_low_hull | 5 | 90 | 27 | 0.0074 | 8.54 |
| Dfull | test_all | 41 | 763 | 147 | 0.0071 | 2.98 |
| Dfull | test_wide_gap | 34 | 179 | 84 | 0.0059 | 5.97 |
| Dfull | test_low_hull | 0 | 90 | 27 | 0.0000 | 0.00 |
| Dfullmasked | test_all | 45 | 763 | 147 | 0.0039 | 1.64 |
| Dfullmasked | test_wide_gap | 37 | 179 | 84 | 0.0032 | 3.27 |
| Dfullmasked | test_low_hull | 1 | 90 | 27 | 0.0001 | 0.10 |
| C_thr1e-2 | test_all | 23 | 763 | 147 | 0.2706 | 113.18 |
| C_thr1e-2 | test_wide_gap | 12 | 179 | 84 | 0.1412 | 142.87 |
| C_thr1e-2 | test_low_hull | 12 | 90 | 27 | 0.1412 | 164.03 |
| C_thr1e-4 | test_all | 135 | 763 | 147 | 0.0478 | 19.98 |
| C_thr1e-4 | test_wide_gap | 73 | 179 | 84 | 0.0258 | 26.14 |
| C_thr1e-4 | test_low_hull | 27 | 90 | 27 | 0.0096 | 11.10 |
| Dseed0 | test_all | 51 | 763 | 147 | 0.0066 | 2.77 |
| Dseed0 | test_wide_gap | 40 | 179 | 84 | 0.0052 | 5.26 |
| Dseed0 | test_low_hull | 0 | 90 | 27 | 0.0000 | 0.00 |
| Dshortseed0 | test_all | 6 | 763 | 147 | 0.0151 | 6.31 |
| Dshortseed0 | test_wide_gap | 5 | 179 | 84 | 0.0126 | 12.71 |
| Dshortseed0 | test_low_hull | 2 | 90 | 27 | 0.0050 | 5.84 |

### Conditioning (b6_conditioning_tests.csv)

| Arm | Response | Spearman (seed level) | 95% interval over seeds | Spearman (request means) | at request 0 | at request 1 | Gap frequency |
|---|---|---|---|---|---|---|---|
| D | mean_u_g_dev_rows | 0.854 | [0.747, 0.976] | 0.991 | 0.582 | 0.915 | 0.6267 |
| D | mean_u_g_test_rows | 0.716 | [0.540, 0.908] | 0.927 | 0.4174 | 0.8876 | 0.7459 |
| D | mean_u_g_dev_distinct | 0.867 | [0.765, 0.983] | 0.991 | 0.582 | 0.8777 | 0.6154 |
| D | mean_u_g_test_distinct | 0.650 | [0.424, 0.875] | 0.927 | 0.4174 | 0.8499 | 0.6951 |
| D | widegap_hits | 0.889 | [0.869, 0.908] | 0.916 | 0.2 | 14.2 | 14.4 |
| D | widegap_hit_rate_per_valid | 0.891 | [0.834, 0.948] | 0.927 | 0.001527 | 0.03394 | 0.0128 |
| D | hfzral_share | 0.957 | [0.944, 0.984] | 1.000 | 0.2483 | 0.6149 | 0.4802 |
| D | share_4_cations | 0.651 | [0.554, 0.727] | 0.691 | 0.9317 | 0.9884 | 0.514 |
| D | validity | 0.946 | [0.920, 0.984] | 1.000 | 0.061 | 0.4088 | 0.5706 |
| D | distinct_valid | 0.877 | [0.845, 0.947] | 0.973 | 239.2 | 841 | 1869 |
| D | selectivity | 0.920 | [0.879, 0.976] | 1.000 | 0.2219 | 0.7585 | 0.5612 |
| D | yield | 0.963 | [0.945, 0.991] | 1.000 | 43.6 | 540 | 998.2 |

### Saturation of yield (b6_saturation.csv, metric=yield, top-4)

| Method | Yield after run 0 | after runs 0-3 | after runs 0-4 | Run-4 yield | New in run 4 | Share of run-4 yield that is new |
|---|---|---|---|---|---|---|
| A | 1479 | 4241 | 5054 | 1473 | 813 | 0.552 |
| B | 1963 | 5413 | 6414 | 1902 | 1001 | 0.526 |
| Bgap | 3745 | 10554 | 12174 | 3779 | 1620 | 0.429 |
| R | 3552 | 11005 | 12981 | 3675 | 1976 | 0.538 |
| C | 142 | 170 | 171 | 149 | 1 | 0.007 |
| D | 1323 | 3868 | 4415 | 1538 | 547 | 0.356 |
| Dmasked | 2646 | 7373 | 8481 | 2858 | 1108 | 0.388 |
| Dshort | 193 | 471 | 507 | 185 | 36 | 0.195 |
| Dshortmasked | 201 | 500 | 541 | 195 | 41 | 0.210 |
| Dfull | 1413 | 3226 | 3627 | 976 | 401 | 0.411 |
| Dfullmasked | 2160 | 5017 | 5970 | 1964 | 953 | 0.485 |
| C_thr1e-2 | 29 | 29 | 29 | 29 | 0 | 0.000 |
| C_thr1e-4 | 521 | 899 | 948 | 477 | 49 | 0.103 |
| Dseed0 | 1323 | 2857 | 3186 | 1305 | 329 | 0.252 |
| Dshortseed0 | 193 | 281 | 297 | 210 | 16 | 0.076 |

### Training-seed versus sampling-seed variance (b6_variance_split.csv)

| Arm | Metric | s.d. (training+sampling seeds) | s.d. (sampling seed only) | variance ratio |
|---|---|---|---|---|
| D | validity | 0.02013 | 0.002334 | 74.4 |
| D | distinct_valid | 137.3 | 34.1 | 16.2 |
| D | selectivity | 0.052 | 0.005453 | 90.9 |
| D | yield | 110.6 | 14.06 | 61.8 |
| D | families | 28.47 | 19.15 | 2.2 |
| Dshort | validity | 0.06213 | 0.003861 | 259.0 |
| Dshort | distinct_valid | 62.25 | 6.189 | 101.2 |
| Dshort | selectivity | 0.08053 | 0.008646 | 86.8 |
| Dshort | yield | 55.17 | 6.686 | 68.1 |
| Dshort | families | 30.85 | 3.286 | 88.1 |

## All values (key | value | file | column | row)

| key | value | file | column | row |
|---|---|---|---|---|
| `top4.A.validity.mean` | 0.6401 | results/b6_arm_summary.csv | validity_mean | arm=A, top_cations=4 |
| `top4.A.validity.std` | 0.00307 | results/b6_arm_summary.csv | validity_std | arm=A, top_cations=4 |
| `top4.A.distinct_valid.mean` | 8052 | results/b6_arm_summary.csv | distinct_valid_mean | arm=A, top_cations=4 |
| `top4.A.distinct_valid.std` | 34.42 | results/b6_arm_summary.csv | distinct_valid_std | arm=A, top_cations=4 |
| `top4.A.selectivity.mean` | 0.1894 | results/b6_arm_summary.csv | selectivity_mean | arm=A, top_cations=4 |
| `top4.A.selectivity.std` | 0.002414 | results/b6_arm_summary.csv | selectivity_std | arm=A, top_cations=4 |
| `top4.A.yield.mean` | 1459 | results/b6_arm_summary.csv | yield_mean | arm=A, top_cations=4 |
| `top4.A.yield.std` | 18.75 | results/b6_arm_summary.csv | yield_std | arm=A, top_cations=4 |
| `top4.A.families.mean` | 3898 | results/b6_arm_summary.csv | families_mean | arm=A, top_cations=4 |
| `top4.A.families.std` | 21.48 | results/b6_arm_summary.csv | families_std | arm=A, top_cations=4 |
| `top4.A.novel.mean` | 7759 | results/b6_arm_summary.csv | novel_mean | arm=A, top_cations=4 |
| `top4.A.novel.std` | 34.54 | results/b6_arm_summary.csv | novel_std | arm=A, top_cations=4 |
| `top4.A.hfzral_share.mean` | 0.202 | results/b6_arm_summary.csv | hfzral_share_mean | arm=A, top_cations=4 |
| `top4.A.hfzral_share.std` | 0.004518 | results/b6_arm_summary.csv | hfzral_share_std | arm=A, top_cations=4 |
| `top4.A.share_4_cations.mean` | 0.3278 | results/b6_arm_summary.csv | share_4_cations_mean | arm=A, top_cations=4 |
| `top4.A.share_4_cations.std` | 0.005592 | results/b6_arm_summary.csv | share_4_cations_std | arm=A, top_cations=4 |
| `top4.A.open_shell_share.mean` | 0.7955 | results/b6_arm_summary.csv | open_shell_share_mean | arm=A, top_cations=4 |
| `top4.A.open_shell_share.std` | 0.002328 | results/b6_arm_summary.csv | open_shell_share_std | arm=A, top_cations=4 |
| `top4.B.validity.mean` | 0.6041 | results/b6_arm_summary.csv | validity_mean | arm=B, top_cations=4 |
| `top4.B.validity.std` | 0.002636 | results/b6_arm_summary.csv | validity_std | arm=B, top_cations=4 |
| `top4.B.distinct_valid.mean` | 5698 | results/b6_arm_summary.csv | distinct_valid_mean | arm=B, top_cations=4 |
| `top4.B.distinct_valid.std` | 51.62 | results/b6_arm_summary.csv | distinct_valid_std | arm=B, top_cations=4 |
| `top4.B.selectivity.mean` | 0.3547 | results/b6_arm_summary.csv | selectivity_mean | arm=B, top_cations=4 |
| `top4.B.selectivity.std` | 0.004789 | results/b6_arm_summary.csv | selectivity_std | arm=B, top_cations=4 |
| `top4.B.yield.mean` | 1929 | results/b6_arm_summary.csv | yield_mean | arm=B, top_cations=4 |
| `top4.B.yield.std` | 35.02 | results/b6_arm_summary.csv | yield_std | arm=B, top_cations=4 |
| `top4.B.families.mean` | 2800 | results/b6_arm_summary.csv | families_mean | arm=B, top_cations=4 |
| `top4.B.families.std` | 29.99 | results/b6_arm_summary.csv | families_std | arm=B, top_cations=4 |
| `top4.B.novel.mean` | 5418 | results/b6_arm_summary.csv | novel_mean | arm=B, top_cations=4 |
| `top4.B.novel.std` | 61.89 | results/b6_arm_summary.csv | novel_std | arm=B, top_cations=4 |
| `top4.B.hfzral_share.mean` | 0.2964 | results/b6_arm_summary.csv | hfzral_share_mean | arm=B, top_cations=4 |
| `top4.B.hfzral_share.std` | 0.007004 | results/b6_arm_summary.csv | hfzral_share_std | arm=B, top_cations=4 |
| `top4.B.share_4_cations.mean` | 0.428 | results/b6_arm_summary.csv | share_4_cations_mean | arm=B, top_cations=4 |
| `top4.B.share_4_cations.std` | 0.002038 | results/b6_arm_summary.csv | share_4_cations_std | arm=B, top_cations=4 |
| `top4.B.open_shell_share.mean` | 0.5994 | results/b6_arm_summary.csv | open_shell_share_mean | arm=B, top_cations=4 |
| `top4.B.open_shell_share.std` | 0.005794 | results/b6_arm_summary.csv | open_shell_share_std | arm=B, top_cations=4 |
| `top4.Bgap.validity.mean` | 0.5691 | results/b6_arm_summary.csv | validity_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.validity.std` | 0.004131 | results/b6_arm_summary.csv | validity_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.distinct_valid.mean` | 7516 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.distinct_valid.std` | 74.99 | results/b6_arm_summary.csv | distinct_valid_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.selectivity.mean` | 0.5211 | results/b6_arm_summary.csv | selectivity_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.selectivity.std` | 0.005004 | results/b6_arm_summary.csv | selectivity_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.yield.mean` | 3783 | results/b6_arm_summary.csv | yield_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.yield.std` | 36.51 | results/b6_arm_summary.csv | yield_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.families.mean` | 2155 | results/b6_arm_summary.csv | families_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.families.std` | 30.35 | results/b6_arm_summary.csv | families_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.novel.mean` | 7296 | results/b6_arm_summary.csv | novel_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.novel.std` | 67.64 | results/b6_arm_summary.csv | novel_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.hfzral_share.mean` | 0.4983 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.hfzral_share.std` | 0.003228 | results/b6_arm_summary.csv | hfzral_share_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.share_4_cations.mean` | 0.596 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.share_4_cations.std` | 0.004743 | results/b6_arm_summary.csv | share_4_cations_std | arm=Bgap, top_cations=4 |
| `top4.Bgap.open_shell_share.mean` | 0.3956 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Bgap, top_cations=4 |
| `top4.Bgap.open_shell_share.std` | 0.005392 | results/b6_arm_summary.csv | open_shell_share_std | arm=Bgap, top_cations=4 |
| `top4.R.validity.mean` | 0.5421 | results/b6_arm_summary.csv | validity_mean | arm=R, top_cations=4 |
| `top4.R.validity.std` | 0.003908 | results/b6_arm_summary.csv | validity_std | arm=R, top_cations=4 |
| `top4.R.distinct_valid.mean` | 5568 | results/b6_arm_summary.csv | distinct_valid_mean | arm=R, top_cations=4 |
| `top4.R.distinct_valid.std` | 98.41 | results/b6_arm_summary.csv | distinct_valid_std | arm=R, top_cations=4 |
| `top4.R.selectivity.mean` | 0.6737 | results/b6_arm_summary.csv | selectivity_mean | arm=R, top_cations=4 |
| `top4.R.selectivity.std` | 0.004337 | results/b6_arm_summary.csv | selectivity_std | arm=R, top_cations=4 |
| `top4.R.yield.mean` | 3666 | results/b6_arm_summary.csv | yield_mean | arm=R, top_cations=4 |
| `top4.R.yield.std` | 76.03 | results/b6_arm_summary.csv | yield_std | arm=R, top_cations=4 |
| `top4.R.families.mean` | 2809 | results/b6_arm_summary.csv | families_mean | arm=R, top_cations=4 |
| `top4.R.families.std` | 34.21 | results/b6_arm_summary.csv | families_std | arm=R, top_cations=4 |
| `top4.R.novel.mean` | 5453 | results/b6_arm_summary.csv | novel_mean | arm=R, top_cations=4 |
| `top4.R.novel.std` | 96.24 | results/b6_arm_summary.csv | novel_std | arm=R, top_cations=4 |
| `top4.R.hfzral_share.mean` | 0.3214 | results/b6_arm_summary.csv | hfzral_share_mean | arm=R, top_cations=4 |
| `top4.R.hfzral_share.std` | 0.006708 | results/b6_arm_summary.csv | hfzral_share_std | arm=R, top_cations=4 |
| `top4.R.share_4_cations.mean` | 0.3647 | results/b6_arm_summary.csv | share_4_cations_mean | arm=R, top_cations=4 |
| `top4.R.share_4_cations.std` | 0.003545 | results/b6_arm_summary.csv | share_4_cations_std | arm=R, top_cations=4 |
| `top4.R.open_shell_share.mean` | 0.2623 | results/b6_arm_summary.csv | open_shell_share_mean | arm=R, top_cations=4 |
| `top4.R.open_shell_share.std` | 0.003052 | results/b6_arm_summary.csv | open_shell_share_std | arm=R, top_cations=4 |
| `top4.C.validity.mean` | 0.5917 | results/b6_arm_summary.csv | validity_mean | arm=C, top_cations=4 |
| `top4.C.validity.std` | 0.0009533 | results/b6_arm_summary.csv | validity_std | arm=C, top_cations=4 |
| `top4.C.distinct_valid.mean` | 705.8 | results/b6_arm_summary.csv | distinct_valid_mean | arm=C, top_cations=4 |
| `top4.C.distinct_valid.std` | 6.058 | results/b6_arm_summary.csv | distinct_valid_std | arm=C, top_cations=4 |
| `top4.C.selectivity.mean` | 0.463 | results/b6_arm_summary.csv | selectivity_mean | arm=C, top_cations=4 |
| `top4.C.selectivity.std` | 0.006365 | results/b6_arm_summary.csv | selectivity_std | arm=C, top_cations=4 |
| `top4.C.yield.mean` | 144 | results/b6_arm_summary.csv | yield_mean | arm=C, top_cations=4 |
| `top4.C.yield.std` | 4.637 | results/b6_arm_summary.csv | yield_std | arm=C, top_cations=4 |
| `top4.C.families.mean` | 158.4 | results/b6_arm_summary.csv | families_mean | arm=C, top_cations=4 |
| `top4.C.families.std` | 3.286 | results/b6_arm_summary.csv | families_std | arm=C, top_cations=4 |
| `top4.C.novel.mean` | 254.4 | results/b6_arm_summary.csv | novel_mean | arm=C, top_cations=4 |
| `top4.C.novel.std` | 3.647 | results/b6_arm_summary.csv | novel_std | arm=C, top_cations=4 |
| `top4.C.hfzral_share.mean` | 0.1873 | results/b6_arm_summary.csv | hfzral_share_mean | arm=C, top_cations=4 |
| `top4.C.hfzral_share.std` | 0.00213 | results/b6_arm_summary.csv | hfzral_share_std | arm=C, top_cations=4 |
| `top4.C.share_4_cations.mean` | 0.191 | results/b6_arm_summary.csv | share_4_cations_mean | arm=C, top_cations=4 |
| `top4.C.share_4_cations.std` | 0.004184 | results/b6_arm_summary.csv | share_4_cations_std | arm=C, top_cations=4 |
| `top4.C.open_shell_share.mean` | 0.5223 | results/b6_arm_summary.csv | open_shell_share_mean | arm=C, top_cations=4 |
| `top4.C.open_shell_share.std` | 0.005876 | results/b6_arm_summary.csv | open_shell_share_std | arm=C, top_cations=4 |
| `top4.D.validity.mean` | 0.3078 | results/b6_arm_summary.csv | validity_mean | arm=D, top_cations=4 |
| `top4.D.validity.std` | 0.02013 | results/b6_arm_summary.csv | validity_std | arm=D, top_cations=4 |
| `top4.D.distinct_valid.mean` | 2775 | results/b6_arm_summary.csv | distinct_valid_mean | arm=D, top_cations=4 |
| `top4.D.distinct_valid.std` | 137.3 | results/b6_arm_summary.csv | distinct_valid_std | arm=D, top_cations=4 |
| `top4.D.selectivity.mean` | 0.6081 | results/b6_arm_summary.csv | selectivity_mean | arm=D, top_cations=4 |
| `top4.D.selectivity.std` | 0.052 | results/b6_arm_summary.csv | selectivity_std | arm=D, top_cations=4 |
| `top4.D.yield.mean` | 1482 | results/b6_arm_summary.csv | yield_mean | arm=D, top_cations=4 |
| `top4.D.yield.std` | 110.6 | results/b6_arm_summary.csv | yield_std | arm=D, top_cations=4 |
| `top4.D.families.mean` | 674.4 | results/b6_arm_summary.csv | families_mean | arm=D, top_cations=4 |
| `top4.D.families.std` | 28.47 | results/b6_arm_summary.csv | families_std | arm=D, top_cations=4 |
| `top4.D.novel.mean` | 2547 | results/b6_arm_summary.csv | novel_mean | arm=D, top_cations=4 |
| `top4.D.novel.std` | 144.3 | results/b6_arm_summary.csv | novel_std | arm=D, top_cations=4 |
| `top4.D.hfzral_share.mean` | 0.5 | results/b6_arm_summary.csv | hfzral_share_mean | arm=D, top_cations=4 |
| `top4.D.hfzral_share.std` | 0.0168 | results/b6_arm_summary.csv | hfzral_share_std | arm=D, top_cations=4 |
| `top4.D.share_4_cations.mean` | 0.9877 | results/b6_arm_summary.csv | share_4_cations_mean | arm=D, top_cations=4 |
| `top4.D.share_4_cations.std` | 0.00772 | results/b6_arm_summary.csv | share_4_cations_std | arm=D, top_cations=4 |
| `top4.D.open_shell_share.mean` | 0.3396 | results/b6_arm_summary.csv | open_shell_share_mean | arm=D, top_cations=4 |
| `top4.D.open_shell_share.std` | 0.05757 | results/b6_arm_summary.csv | open_shell_share_std | arm=D, top_cations=4 |
| `top4.Dmasked.validity.mean` | 0.6129 | results/b6_arm_summary.csv | validity_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.validity.std` | 0.02967 | results/b6_arm_summary.csv | validity_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.distinct_valid.mean` | 5995 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.distinct_valid.std` | 471 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.selectivity.mean` | 0.5062 | results/b6_arm_summary.csv | selectivity_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.selectivity.std` | 0.04188 | results/b6_arm_summary.csv | selectivity_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.yield.mean` | 2787 | results/b6_arm_summary.csv | yield_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.yield.std` | 143.3 | results/b6_arm_summary.csv | yield_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.families.mean` | 1508 | results/b6_arm_summary.csv | families_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.families.std` | 158.5 | results/b6_arm_summary.csv | families_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.novel.mean` | 5726 | results/b6_arm_summary.csv | novel_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.novel.std` | 458.9 | results/b6_arm_summary.csv | novel_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.hfzral_share.mean` | 0.4112 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.hfzral_share.std` | 0.02482 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.share_4_cations.mean` | 0.9096 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.share_4_cations.std` | 0.02096 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.open_shell_share.mean` | 0.4728 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dmasked, top_cations=4 |
| `top4.Dmasked.open_shell_share.std` | 0.04824 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dmasked, top_cations=4 |
| `top4.Dshort.validity.mean` | 0.6557 | results/b6_arm_summary.csv | validity_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.validity.std` | 0.06213 | results/b6_arm_summary.csv | validity_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.distinct_valid.mean` | 235 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.distinct_valid.std` | 62.25 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.selectivity.mean` | 0.8011 | results/b6_arm_summary.csv | selectivity_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.selectivity.std` | 0.08053 | results/b6_arm_summary.csv | selectivity_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.yield.mean` | 170.2 | results/b6_arm_summary.csv | yield_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.yield.std` | 55.17 | results/b6_arm_summary.csv | yield_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.families.mean` | 126 | results/b6_arm_summary.csv | families_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.families.std` | 30.85 | results/b6_arm_summary.csv | families_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.novel.mean` | 213.6 | results/b6_arm_summary.csv | novel_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.novel.std` | 55.15 | results/b6_arm_summary.csv | novel_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.hfzral_share.mean` | 0.6586 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.hfzral_share.std` | 0.072 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.share_4_cations.mean` | 0.5136 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.share_4_cations.std` | 0.03762 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dshort, top_cations=4 |
| `top4.Dshort.open_shell_share.mean` | 0.1638 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dshort, top_cations=4 |
| `top4.Dshort.open_shell_share.std` | 0.07423 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dshort, top_cations=4 |
| `top4.Dshortmasked.validity.mean` | 0.6701 | results/b6_arm_summary.csv | validity_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.validity.std` | 0.07022 | results/b6_arm_summary.csv | validity_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.distinct_valid.mean` | 243.2 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.distinct_valid.std` | 67.4 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.selectivity.mean` | 0.809 | results/b6_arm_summary.csv | selectivity_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.selectivity.std` | 0.07711 | results/b6_arm_summary.csv | selectivity_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.yield.mean` | 178.2 | results/b6_arm_summary.csv | yield_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.yield.std` | 59.44 | results/b6_arm_summary.csv | yield_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.families.mean` | 128.4 | results/b6_arm_summary.csv | families_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.families.std` | 33.33 | results/b6_arm_summary.csv | families_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.novel.mean` | 221.4 | results/b6_arm_summary.csv | novel_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.novel.std` | 59.61 | results/b6_arm_summary.csv | novel_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.hfzral_share.mean` | 0.6505 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.hfzral_share.std` | 0.07253 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.share_4_cations.mean` | 0.511 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.share_4_cations.std` | 0.0409 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.open_shell_share.mean` | 0.1658 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dshortmasked, top_cations=4 |
| `top4.Dshortmasked.open_shell_share.std` | 0.07413 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dshortmasked, top_cations=4 |
| `top4.Dfull.validity.mean` | 0.4263 | results/b6_arm_summary.csv | validity_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.validity.std` | 0.06824 | results/b6_arm_summary.csv | validity_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.distinct_valid.mean` | 1696 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.distinct_valid.std` | 376.8 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.selectivity.mean` | 0.6725 | results/b6_arm_summary.csv | selectivity_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.selectivity.std` | 0.03861 | results/b6_arm_summary.csv | selectivity_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.yield.mean` | 1061 | results/b6_arm_summary.csv | yield_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.yield.std` | 234.7 | results/b6_arm_summary.csv | yield_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.families.mean` | 519.6 | results/b6_arm_summary.csv | families_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.families.std` | 74.38 | results/b6_arm_summary.csv | families_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.novel.mean` | 1602 | results/b6_arm_summary.csv | novel_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.novel.std` | 356.8 | results/b6_arm_summary.csv | novel_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.hfzral_share.mean` | 0.7344 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.hfzral_share.std` | 0.08112 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.share_4_cations.mean` | 0.9984 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.share_4_cations.std` | 0.001433 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dfull, top_cations=4 |
| `top4.Dfull.open_shell_share.mean` | 0.2391 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dfull, top_cations=4 |
| `top4.Dfull.open_shell_share.std` | 0.02505 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dfull, top_cations=4 |
| `top4.Dfullmasked.validity.mean` | 0.6431 | results/b6_arm_summary.csv | validity_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.validity.std` | 0.04644 | results/b6_arm_summary.csv | validity_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.distinct_valid.mean` | 3162 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.distinct_valid.std` | 577.4 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.selectivity.mean` | 0.5776 | results/b6_arm_summary.csv | selectivity_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.selectivity.std` | 0.00889 | results/b6_arm_summary.csv | selectivity_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.yield.mean` | 1733 | results/b6_arm_summary.csv | yield_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.yield.std` | 330.3 | results/b6_arm_summary.csv | yield_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.families.mean` | 944.2 | results/b6_arm_summary.csv | families_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.families.std` | 98.44 | results/b6_arm_summary.csv | families_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.novel.mean` | 3054 | results/b6_arm_summary.csv | novel_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.novel.std` | 572.8 | results/b6_arm_summary.csv | novel_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.hfzral_share.mean` | 0.6158 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.hfzral_share.std` | 0.06581 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.share_4_cations.mean` | 0.988 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.share_4_cations.std` | 0.002273 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.open_shell_share.mean` | 0.3711 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dfullmasked, top_cations=4 |
| `top4.Dfullmasked.open_shell_share.std` | 0.02533 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dfullmasked, top_cations=4 |
| `top4.C_thr1e-2.validity.mean` | 0.4485 | results/b6_arm_summary.csv | validity_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.validity.std` | 0.002863 | results/b6_arm_summary.csv | validity_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.distinct_valid.mean` | 167 | results/b6_arm_summary.csv | distinct_valid_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.distinct_valid.std` | 0 | results/b6_arm_summary.csv | distinct_valid_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.selectivity.mean` | 0.497 | results/b6_arm_summary.csv | selectivity_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.selectivity.std` | 0 | results/b6_arm_summary.csv | selectivity_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.yield.mean` | 29 | results/b6_arm_summary.csv | yield_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.yield.std` | 0 | results/b6_arm_summary.csv | yield_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.families.mean` | 72 | results/b6_arm_summary.csv | families_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.families.std` | 0 | results/b6_arm_summary.csv | families_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.novel.mean` | 62 | results/b6_arm_summary.csv | novel_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.novel.std` | 0 | results/b6_arm_summary.csv | novel_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.hfzral_share.mean` | 0.1557 | results/b6_arm_summary.csv | hfzral_share_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.hfzral_share.std` | 0 | results/b6_arm_summary.csv | hfzral_share_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.open_shell_share.mean` | 0.479 | results/b6_arm_summary.csv | open_shell_share_mean | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-2.open_shell_share.std` | 0 | results/b6_arm_summary.csv | open_shell_share_std | arm=C_thr1e-2, top_cations=4 |
| `top4.C_thr1e-4.validity.mean` | 0.6553 | results/b6_arm_summary.csv | validity_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.validity.std` | 0.003647 | results/b6_arm_summary.csv | validity_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.distinct_valid.mean` | 1900 | results/b6_arm_summary.csv | distinct_valid_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.distinct_valid.std` | 28.4 | results/b6_arm_summary.csv | distinct_valid_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.selectivity.mean` | 0.439 | results/b6_arm_summary.csv | selectivity_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.selectivity.std` | 0.007954 | results/b6_arm_summary.csv | selectivity_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.yield.mean` | 485 | results/b6_arm_summary.csv | yield_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.yield.std` | 20.19 | results/b6_arm_summary.csv | yield_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.families.mean` | 362.4 | results/b6_arm_summary.csv | families_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.families.std` | 7.503 | results/b6_arm_summary.csv | families_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.novel.mean` | 1241 | results/b6_arm_summary.csv | novel_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.novel.std` | 28.66 | results/b6_arm_summary.csv | novel_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.hfzral_share.mean` | 0.3427 | results/b6_arm_summary.csv | hfzral_share_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.hfzral_share.std` | 0.005772 | results/b6_arm_summary.csv | hfzral_share_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.share_4_cations.mean` | 0.5472 | results/b6_arm_summary.csv | share_4_cations_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.share_4_cations.std` | 0.006255 | results/b6_arm_summary.csv | share_4_cations_std | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.open_shell_share.mean` | 0.5206 | results/b6_arm_summary.csv | open_shell_share_mean | arm=C_thr1e-4, top_cations=4 |
| `top4.C_thr1e-4.open_shell_share.std` | 0.009436 | results/b6_arm_summary.csv | open_shell_share_std | arm=C_thr1e-4, top_cations=4 |
| `top4.Dseed0.validity.mean` | 0.3001 | results/b6_arm_summary.csv | validity_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.validity.std` | 0.002334 | results/b6_arm_summary.csv | validity_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.distinct_valid.mean` | 2894 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.distinct_valid.std` | 34.1 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.selectivity.mean` | 0.5251 | results/b6_arm_summary.csv | selectivity_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.selectivity.std` | 0.005453 | results/b6_arm_summary.csv | selectivity_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.yield.mean` | 1321 | results/b6_arm_summary.csv | yield_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.yield.std` | 14.06 | results/b6_arm_summary.csv | yield_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.families.mean` | 713.6 | results/b6_arm_summary.csv | families_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.families.std` | 19.15 | results/b6_arm_summary.csv | families_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.novel.mean` | 2675 | results/b6_arm_summary.csv | novel_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.novel.std` | 38.35 | results/b6_arm_summary.csv | novel_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.hfzral_share.mean` | 0.5186 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.hfzral_share.std` | 0.007342 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.share_4_cations.mean` | 0.9807 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.share_4_cations.std` | 0.003832 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.open_shell_share.mean` | 0.4402 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dseed0, top_cations=4 |
| `top4.Dseed0.open_shell_share.std` | 0.007754 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dseed0, top_cations=4 |
| `top4.Dshortseed0.validity.mean` | 0.6381 | results/b6_arm_summary.csv | validity_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.validity.std` | 0.003861 | results/b6_arm_summary.csv | validity_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.distinct_valid.mean` | 290.4 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.distinct_valid.std` | 6.189 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.selectivity.mean` | 0.7754 | results/b6_arm_summary.csv | selectivity_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.selectivity.std` | 0.008646 | results/b6_arm_summary.csv | selectivity_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.yield.mean` | 200.2 | results/b6_arm_summary.csv | yield_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.yield.std` | 6.686 | results/b6_arm_summary.csv | yield_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.families.mean` | 146.4 | results/b6_arm_summary.csv | families_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.families.std` | 3.286 | results/b6_arm_summary.csv | families_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.novel.mean` | 264 | results/b6_arm_summary.csv | novel_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.novel.std` | 6 | results/b6_arm_summary.csv | novel_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.hfzral_share.mean` | 0.5936 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.hfzral_share.std` | 0.01303 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.share_4_cations.mean` | 0.5444 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.share_4_cations.std` | 0.01897 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.open_shell_share.mean` | 0.1812 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dshortseed0, top_cations=4 |
| `top4.Dshortseed0.open_shell_share.std` | 0.007224 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dshortseed0, top_cations=4 |
| `top3.A.validity.mean` | 0.6237 | results/b6_arm_summary.csv | validity_mean | arm=A, top_cations=3 |
| `top3.A.validity.std` | 0.002998 | results/b6_arm_summary.csv | validity_std | arm=A, top_cations=3 |
| `top3.A.distinct_valid.mean` | 7304 | results/b6_arm_summary.csv | distinct_valid_mean | arm=A, top_cations=3 |
| `top3.A.distinct_valid.std` | 48.5 | results/b6_arm_summary.csv | distinct_valid_std | arm=A, top_cations=3 |
| `top3.A.selectivity.mean` | 0.22 | results/b6_arm_summary.csv | selectivity_mean | arm=A, top_cations=3 |
| `top3.A.selectivity.std` | 0.002682 | results/b6_arm_summary.csv | selectivity_std | arm=A, top_cations=3 |
| `top3.A.yield.mean` | 1535 | results/b6_arm_summary.csv | yield_mean | arm=A, top_cations=3 |
| `top3.A.yield.std` | 18.25 | results/b6_arm_summary.csv | yield_std | arm=A, top_cations=3 |
| `top3.A.families.mean` | 2640 | results/b6_arm_summary.csv | families_mean | arm=A, top_cations=3 |
| `top3.A.families.std` | 33.11 | results/b6_arm_summary.csv | families_std | arm=A, top_cations=3 |
| `top3.A.novel.mean` | 7004 | results/b6_arm_summary.csv | novel_mean | arm=A, top_cations=3 |
| `top3.A.novel.std` | 47.44 | results/b6_arm_summary.csv | novel_std | arm=A, top_cations=3 |
| `top3.A.hfzral_share.mean` | 0.1713 | results/b6_arm_summary.csv | hfzral_share_mean | arm=A, top_cations=3 |
| `top3.A.hfzral_share.std` | 0.002359 | results/b6_arm_summary.csv | hfzral_share_std | arm=A, top_cations=3 |
| `top3.A.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=A, top_cations=3 |
| `top3.A.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=A, top_cations=3 |
| `top3.A.open_shell_share.mean` | 0.7646 | results/b6_arm_summary.csv | open_shell_share_mean | arm=A, top_cations=3 |
| `top3.A.open_shell_share.std` | 0.002844 | results/b6_arm_summary.csv | open_shell_share_std | arm=A, top_cations=3 |
| `top3.B.validity.mean` | 0.5889 | results/b6_arm_summary.csv | validity_mean | arm=B, top_cations=3 |
| `top3.B.validity.std` | 0.003909 | results/b6_arm_summary.csv | validity_std | arm=B, top_cations=3 |
| `top3.B.distinct_valid.mean` | 4900 | results/b6_arm_summary.csv | distinct_valid_mean | arm=B, top_cations=3 |
| `top3.B.distinct_valid.std` | 16.86 | results/b6_arm_summary.csv | distinct_valid_std | arm=B, top_cations=3 |
| `top3.B.selectivity.mean` | 0.3856 | results/b6_arm_summary.csv | selectivity_mean | arm=B, top_cations=3 |
| `top3.B.selectivity.std` | 0.003675 | results/b6_arm_summary.csv | selectivity_std | arm=B, top_cations=3 |
| `top3.B.yield.mean` | 1802 | results/b6_arm_summary.csv | yield_mean | arm=B, top_cations=3 |
| `top3.B.yield.std` | 22.84 | results/b6_arm_summary.csv | yield_std | arm=B, top_cations=3 |
| `top3.B.families.mean` | 1786 | results/b6_arm_summary.csv | families_mean | arm=B, top_cations=3 |
| `top3.B.families.std` | 13.67 | results/b6_arm_summary.csv | families_std | arm=B, top_cations=3 |
| `top3.B.novel.mean` | 4623 | results/b6_arm_summary.csv | novel_mean | arm=B, top_cations=3 |
| `top3.B.novel.std` | 20.48 | results/b6_arm_summary.csv | novel_std | arm=B, top_cations=3 |
| `top3.B.hfzral_share.mean` | 0.2465 | results/b6_arm_summary.csv | hfzral_share_mean | arm=B, top_cations=3 |
| `top3.B.hfzral_share.std` | 0.005078 | results/b6_arm_summary.csv | hfzral_share_std | arm=B, top_cations=3 |
| `top3.B.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=B, top_cations=3 |
| `top3.B.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=B, top_cations=3 |
| `top3.B.open_shell_share.mean` | 0.5692 | results/b6_arm_summary.csv | open_shell_share_mean | arm=B, top_cations=3 |
| `top3.B.open_shell_share.std` | 0.004721 | results/b6_arm_summary.csv | open_shell_share_std | arm=B, top_cations=3 |
| `top3.Bgap.validity.mean` | 0.5513 | results/b6_arm_summary.csv | validity_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.validity.std` | 0.0017 | results/b6_arm_summary.csv | validity_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.distinct_valid.mean` | 5351 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.distinct_valid.std` | 32.32 | results/b6_arm_summary.csv | distinct_valid_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.selectivity.mean` | 0.5451 | results/b6_arm_summary.csv | selectivity_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.selectivity.std` | 0.007293 | results/b6_arm_summary.csv | selectivity_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.yield.mean` | 2822 | results/b6_arm_summary.csv | yield_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.yield.std` | 38.21 | results/b6_arm_summary.csv | yield_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.families.mean` | 1029 | results/b6_arm_summary.csv | families_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.families.std` | 25.49 | results/b6_arm_summary.csv | families_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.novel.mean` | 5173 | results/b6_arm_summary.csv | novel_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.novel.std` | 33.87 | results/b6_arm_summary.csv | novel_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.hfzral_share.mean` | 0.3965 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.hfzral_share.std` | 0.001759 | results/b6_arm_summary.csv | hfzral_share_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=Bgap, top_cations=3 |
| `top3.Bgap.open_shell_share.mean` | 0.3781 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Bgap, top_cations=3 |
| `top3.Bgap.open_shell_share.std` | 0.004811 | results/b6_arm_summary.csv | open_shell_share_std | arm=Bgap, top_cations=3 |
| `top3.R.validity.mean` | 0.5338 | results/b6_arm_summary.csv | validity_mean | arm=R, top_cations=3 |
| `top3.R.validity.std` | 0.004273 | results/b6_arm_summary.csv | validity_std | arm=R, top_cations=3 |
| `top3.R.distinct_valid.mean` | 4780 | results/b6_arm_summary.csv | distinct_valid_mean | arm=R, top_cations=3 |
| `top3.R.distinct_valid.std` | 39.56 | results/b6_arm_summary.csv | distinct_valid_std | arm=R, top_cations=3 |
| `top3.R.selectivity.mean` | 0.703 | results/b6_arm_summary.csv | selectivity_mean | arm=R, top_cations=3 |
| `top3.R.selectivity.std` | 0.005811 | results/b6_arm_summary.csv | selectivity_std | arm=R, top_cations=3 |
| `top3.R.yield.mean` | 3277 | results/b6_arm_summary.csv | yield_mean | arm=R, top_cations=3 |
| `top3.R.yield.std` | 32.69 | results/b6_arm_summary.csv | yield_std | arm=R, top_cations=3 |
| `top3.R.families.mean` | 1661 | results/b6_arm_summary.csv | families_mean | arm=R, top_cations=3 |
| `top3.R.families.std` | 18.6 | results/b6_arm_summary.csv | families_std | arm=R, top_cations=3 |
| `top3.R.novel.mean` | 4668 | results/b6_arm_summary.csv | novel_mean | arm=R, top_cations=3 |
| `top3.R.novel.std` | 39.86 | results/b6_arm_summary.csv | novel_std | arm=R, top_cations=3 |
| `top3.R.hfzral_share.mean` | 0.2876 | results/b6_arm_summary.csv | hfzral_share_mean | arm=R, top_cations=3 |
| `top3.R.hfzral_share.std` | 0.004725 | results/b6_arm_summary.csv | hfzral_share_std | arm=R, top_cations=3 |
| `top3.R.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=R, top_cations=3 |
| `top3.R.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=R, top_cations=3 |
| `top3.R.open_shell_share.mean` | 0.2338 | results/b6_arm_summary.csv | open_shell_share_mean | arm=R, top_cations=3 |
| `top3.R.open_shell_share.std` | 0.007008 | results/b6_arm_summary.csv | open_shell_share_std | arm=R, top_cations=3 |
| `top3.C.validity.mean` | 0.5864 | results/b6_arm_summary.csv | validity_mean | arm=C, top_cations=3 |
| `top3.C.validity.std` | 0.0005374 | results/b6_arm_summary.csv | validity_std | arm=C, top_cations=3 |
| `top3.C.distinct_valid.mean` | 659.8 | results/b6_arm_summary.csv | distinct_valid_mean | arm=C, top_cations=3 |
| `top3.C.distinct_valid.std` | 6.979 | results/b6_arm_summary.csv | distinct_valid_std | arm=C, top_cations=3 |
| `top3.C.selectivity.mean` | 0.4126 | results/b6_arm_summary.csv | selectivity_mean | arm=C, top_cations=3 |
| `top3.C.selectivity.std` | 0.004994 | results/b6_arm_summary.csv | selectivity_std | arm=C, top_cations=3 |
| `top3.C.yield.mean` | 151.8 | results/b6_arm_summary.csv | yield_mean | arm=C, top_cations=3 |
| `top3.C.yield.std` | 3.493 | results/b6_arm_summary.csv | yield_std | arm=C, top_cations=3 |
| `top3.C.families.mean` | 156.4 | results/b6_arm_summary.csv | families_mean | arm=C, top_cations=3 |
| `top3.C.families.std` | 3.715 | results/b6_arm_summary.csv | families_std | arm=C, top_cations=3 |
| `top3.C.novel.mean` | 271.6 | results/b6_arm_summary.csv | novel_mean | arm=C, top_cations=3 |
| `top3.C.novel.std` | 5.55 | results/b6_arm_summary.csv | novel_std | arm=C, top_cations=3 |
| `top3.C.hfzral_share.mean` | 0.1609 | results/b6_arm_summary.csv | hfzral_share_mean | arm=C, top_cations=3 |
| `top3.C.hfzral_share.std` | 0.001884 | results/b6_arm_summary.csv | hfzral_share_std | arm=C, top_cations=3 |
| `top3.C.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=C, top_cations=3 |
| `top3.C.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=C, top_cations=3 |
| `top3.C.open_shell_share.mean` | 0.5756 | results/b6_arm_summary.csv | open_shell_share_mean | arm=C, top_cations=3 |
| `top3.C.open_shell_share.std` | 0.004488 | results/b6_arm_summary.csv | open_shell_share_std | arm=C, top_cations=3 |
| `top3.D.validity.mean` | 0.3676 | results/b6_arm_summary.csv | validity_mean | arm=D, top_cations=3 |
| `top3.D.validity.std` | 0.02265 | results/b6_arm_summary.csv | validity_std | arm=D, top_cations=3 |
| `top3.D.distinct_valid.mean` | 2256 | results/b6_arm_summary.csv | distinct_valid_mean | arm=D, top_cations=3 |
| `top3.D.distinct_valid.std` | 136.2 | results/b6_arm_summary.csv | distinct_valid_std | arm=D, top_cations=3 |
| `top3.D.selectivity.mean` | 0.6109 | results/b6_arm_summary.csv | selectivity_mean | arm=D, top_cations=3 |
| `top3.D.selectivity.std` | 0.05266 | results/b6_arm_summary.csv | selectivity_std | arm=D, top_cations=3 |
| `top3.D.yield.mean` | 1310 | results/b6_arm_summary.csv | yield_mean | arm=D, top_cations=3 |
| `top3.D.yield.std` | 53.54 | results/b6_arm_summary.csv | yield_std | arm=D, top_cations=3 |
| `top3.D.families.mean` | 485.6 | results/b6_arm_summary.csv | families_mean | arm=D, top_cations=3 |
| `top3.D.families.std` | 27.59 | results/b6_arm_summary.csv | families_std | arm=D, top_cations=3 |
| `top3.D.novel.mean` | 2182 | results/b6_arm_summary.csv | novel_mean | arm=D, top_cations=3 |
| `top3.D.novel.std` | 137.3 | results/b6_arm_summary.csv | novel_std | arm=D, top_cations=3 |
| `top3.D.hfzral_share.mean` | 0.3662 | results/b6_arm_summary.csv | hfzral_share_mean | arm=D, top_cations=3 |
| `top3.D.hfzral_share.std` | 0.01316 | results/b6_arm_summary.csv | hfzral_share_std | arm=D, top_cations=3 |
| `top3.D.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=D, top_cations=3 |
| `top3.D.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=D, top_cations=3 |
| `top3.D.open_shell_share.mean` | 0.3414 | results/b6_arm_summary.csv | open_shell_share_mean | arm=D, top_cations=3 |
| `top3.D.open_shell_share.std` | 0.05867 | results/b6_arm_summary.csv | open_shell_share_std | arm=D, top_cations=3 |
| `top3.Dmasked.validity.mean` | 0.601 | results/b6_arm_summary.csv | validity_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.validity.std` | 0.02056 | results/b6_arm_summary.csv | validity_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.distinct_valid.mean` | 3872 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.distinct_valid.std` | 301 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.selectivity.mean` | 0.5235 | results/b6_arm_summary.csv | selectivity_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.selectivity.std` | 0.04194 | results/b6_arm_summary.csv | selectivity_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.yield.mean` | 1947 | results/b6_arm_summary.csv | yield_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.yield.std` | 88.96 | results/b6_arm_summary.csv | yield_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.families.mean` | 822 | results/b6_arm_summary.csv | families_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.families.std` | 68.65 | results/b6_arm_summary.csv | families_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.novel.mean` | 3777 | results/b6_arm_summary.csv | novel_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.novel.std` | 296.6 | results/b6_arm_summary.csv | novel_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.hfzral_share.mean` | 0.3026 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.hfzral_share.std` | 0.02007 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.open_shell_share.mean` | 0.4546 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dmasked, top_cations=3 |
| `top3.Dmasked.open_shell_share.std` | 0.04826 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dmasked, top_cations=3 |
| `top3.Dshort.validity.mean` | 0.6792 | results/b6_arm_summary.csv | validity_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.validity.std` | 0.06907 | results/b6_arm_summary.csv | validity_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.distinct_valid.mean` | 177.4 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.distinct_valid.std` | 51.04 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.selectivity.mean` | 0.8255 | results/b6_arm_summary.csv | selectivity_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.selectivity.std` | 0.07463 | results/b6_arm_summary.csv | selectivity_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.yield.mean` | 134.4 | results/b6_arm_summary.csv | yield_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.yield.std` | 45.06 | results/b6_arm_summary.csv | yield_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.families.mean` | 91.4 | results/b6_arm_summary.csv | families_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.families.std` | 21.24 | results/b6_arm_summary.csv | families_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.novel.mean` | 162.8 | results/b6_arm_summary.csv | novel_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.novel.std` | 44.75 | results/b6_arm_summary.csv | novel_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.hfzral_share.mean` | 0.5777 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.hfzral_share.std` | 0.0687 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dshort, top_cations=3 |
| `top3.Dshort.open_shell_share.mean` | 0.1458 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dshort, top_cations=3 |
| `top3.Dshort.open_shell_share.std` | 0.07674 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dshort, top_cations=3 |
| `top3.Dshortmasked.validity.mean` | 0.6859 | results/b6_arm_summary.csv | validity_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.validity.std` | 0.06982 | results/b6_arm_summary.csv | validity_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.distinct_valid.mean` | 180.8 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.distinct_valid.std` | 53.56 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.selectivity.mean` | 0.8415 | results/b6_arm_summary.csv | selectivity_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.selectivity.std` | 0.06579 | results/b6_arm_summary.csv | selectivity_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.yield.mean` | 140.2 | results/b6_arm_summary.csv | yield_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.yield.std` | 48.4 | results/b6_arm_summary.csv | yield_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.families.mean` | 91.6 | results/b6_arm_summary.csv | families_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.families.std` | 22.2 | results/b6_arm_summary.csv | families_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.novel.mean` | 166.2 | results/b6_arm_summary.csv | novel_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.novel.std` | 47.31 | results/b6_arm_summary.csv | novel_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.hfzral_share.mean` | 0.5786 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.hfzral_share.std` | 0.07024 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.open_shell_share.mean` | 0.1408 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dshortmasked, top_cations=3 |
| `top3.Dshortmasked.open_shell_share.std` | 0.06822 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dshortmasked, top_cations=3 |
| `top3.Dfull.validity.mean` | 0.468 | results/b6_arm_summary.csv | validity_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.validity.std` | 0.07309 | results/b6_arm_summary.csv | validity_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.distinct_valid.mean` | 1301 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.distinct_valid.std` | 255.7 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.selectivity.mean` | 0.7169 | results/b6_arm_summary.csv | selectivity_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.selectivity.std` | 0.02778 | results/b6_arm_summary.csv | selectivity_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.yield.mean` | 891.6 | results/b6_arm_summary.csv | yield_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.yield.std` | 199.6 | results/b6_arm_summary.csv | yield_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.families.mean` | 379 | results/b6_arm_summary.csv | families_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.families.std` | 46.37 | results/b6_arm_summary.csv | families_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.novel.mean` | 1245 | results/b6_arm_summary.csv | novel_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.novel.std` | 249.2 | results/b6_arm_summary.csv | novel_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.hfzral_share.mean` | 0.5713 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.hfzral_share.std` | 0.05651 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dfull, top_cations=3 |
| `top3.Dfull.open_shell_share.mean` | 0.2083 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dfull, top_cations=3 |
| `top3.Dfull.open_shell_share.std` | 0.01146 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dfull, top_cations=3 |
| `top3.Dfullmasked.validity.mean` | 0.6396 | results/b6_arm_summary.csv | validity_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.validity.std` | 0.05926 | results/b6_arm_summary.csv | validity_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.distinct_valid.mean` | 2127 | results/b6_arm_summary.csv | distinct_valid_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.distinct_valid.std` | 335.9 | results/b6_arm_summary.csv | distinct_valid_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.selectivity.mean` | 0.6301 | results/b6_arm_summary.csv | selectivity_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.selectivity.std` | 0.01818 | results/b6_arm_summary.csv | selectivity_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.yield.mean` | 1295 | results/b6_arm_summary.csv | yield_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.yield.std` | 233.7 | results/b6_arm_summary.csv | yield_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.families.mean` | 596.4 | results/b6_arm_summary.csv | families_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.families.std` | 56.42 | results/b6_arm_summary.csv | families_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.novel.mean` | 2067 | results/b6_arm_summary.csv | novel_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.novel.std` | 332.2 | results/b6_arm_summary.csv | novel_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.hfzral_share.mean` | 0.4681 | results/b6_arm_summary.csv | hfzral_share_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.hfzral_share.std` | 0.04912 | results/b6_arm_summary.csv | hfzral_share_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.share_4_cations.mean` | 0 | results/b6_arm_summary.csv | share_4_cations_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.share_4_cations.std` | 0 | results/b6_arm_summary.csv | share_4_cations_std | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.open_shell_share.mean` | 0.3231 | results/b6_arm_summary.csv | open_shell_share_mean | arm=Dfullmasked, top_cations=3 |
| `top3.Dfullmasked.open_shell_share.std` | 0.02237 | results/b6_arm_summary.csv | open_shell_share_std | arm=Dfullmasked, top_cations=3 |
| `top4.vs_learned.A-D.validity.difference` | 0.3323 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=validity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.validity.ci_lo` | 0.2977 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=validity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.validity.ci_hi` | 0.3708 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=validity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=validity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=validity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.distinct_valid.difference` | 5277 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.distinct_valid.ci_lo` | 4961 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.distinct_valid.ci_hi` | 5633 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.selectivity.difference` | -0.4187 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=selectivity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.selectivity.ci_lo` | -0.4634 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=selectivity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.selectivity.ci_hi` | -0.3708 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=selectivity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.yield.difference` | -23.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=yield, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.yield.ci_lo` | -175.4 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=yield, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.yield.ci_hi` | 123.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=yield, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.yield.p_perm` | 0.6587 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=yield, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.yield.p_holm` | 0.6587 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=yield, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_all.difference` | 25.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_all.ci_lo` | 1.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_all.ci_hi` | 54.2 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_wide_gap.difference` | -4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_wide_gap.ci_lo` | -19.6 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_wide_gap.ci_hi` | 12.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_wide_gap.p_perm` | 0.0873 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_wide_gap.p_holm` | 0.1746 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_low_hull.difference` | 22.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_low_hull.ci_lo` | 15 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_low_hull.ci_hi` | 31 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_all.difference` | -0.006224 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_all.ci_lo` | -0.01178 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_all.ci_hi` | -0.0008142 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_wide_gap.difference` | -0.008479 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_wide_gap.ci_lo` | -0.01307 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_wide_gap.ci_hi` | -0.004346 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_low_hull.difference` | 0.002864 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_low_hull.ci_lo` | 0.001939 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_low_hull.ci_hi` | 0.003917 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.A-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top4.vs_learned.B-D.validity.difference` | 0.2964 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=validity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.validity.ci_lo` | 0.2648 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=validity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.validity.ci_hi` | 0.3308 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=validity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=validity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=validity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.distinct_valid.difference` | 2923 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.distinct_valid.ci_lo` | 2651 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.distinct_valid.ci_hi` | 3204 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.selectivity.difference` | -0.2534 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=selectivity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.selectivity.ci_lo` | -0.2986 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=selectivity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.selectivity.ci_hi` | -0.2044 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=selectivity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.yield.difference` | 446.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=yield, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.yield.ci_lo` | 294.1 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=yield, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.yield.ci_hi` | 594.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=yield, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=yield, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=yield, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_all.difference` | 18.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_all.ci_lo` | -1.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_all.ci_hi` | 39.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_wide_gap.difference` | -4.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_wide_gap.ci_lo` | -19.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_wide_gap.ci_hi` | 10.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_wide_gap.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_wide_gap.p_holm` | 0.1429 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_low_hull.difference` | 21.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_low_hull.ci_lo` | 14 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_low_hull.ci_hi` | 29.2 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_all.difference` | -0.00409 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_all.ci_lo` | -0.009814 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_all.ci_hi` | 0.001166 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_wide_gap.difference` | -0.007067 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_wide_gap.ci_lo` | -0.01191 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_wide_gap.ci_hi` | -0.002737 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_low_hull.difference` | 0.003874 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_low_hull.ci_lo` | 0.00257 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_low_hull.ci_hi` | 0.005359 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.B-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top4.vs_learned.Bgap-D.validity.difference` | 0.2613 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=validity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.validity.ci_lo` | 0.2319 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=validity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.validity.ci_hi` | 0.2929 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=validity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=validity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=validity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.distinct_valid.difference` | 4741 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.distinct_valid.ci_lo` | 4457 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.distinct_valid.ci_hi` | 5043 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.selectivity.difference` | -0.08701 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.selectivity.ci_lo` | -0.1324 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.selectivity.ci_hi` | -0.03836 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.yield.difference` | 2301 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=yield, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.yield.ci_lo` | 2095 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=yield, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.yield.ci_hi` | 2498 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=yield, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=yield, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=yield, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_all.difference` | 6.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_all.ci_lo` | -10.01 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_all.ci_hi` | 23 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_all.p_perm` | 0.07937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_all.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_wide_gap.difference` | -1.6 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_wide_gap.ci_lo` | -14.81 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_wide_gap.ci_hi` | 10.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_wide_gap.p_perm` | 0.5397 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_wide_gap.p_holm` | 0.5397 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_low_hull.difference` | 11.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_low_hull.ci_lo` | 7.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_low_hull.ci_hi` | 16 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_all.difference` | -0.008378 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_all.ci_lo` | -0.0136 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_all.ci_hi` | -0.003788 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_wide_gap.difference` | -0.007933 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_wide_gap.ci_lo` | -0.0125 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_wide_gap.ci_hi` | -0.004123 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_low_hull.difference` | 0.001554 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_low_hull.ci_lo` | 0.0009861 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_low_hull.ci_hi` | 0.002204 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.Bgap-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top4.vs_learned.R-D.validity.difference` | 0.2343 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=validity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.validity.ci_lo` | 0.1947 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=validity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.validity.ci_hi` | 0.275 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=validity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=validity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=validity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.distinct_valid.difference` | 2794 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.distinct_valid.ci_lo` | 2550 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.distinct_valid.ci_hi` | 3042 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.selectivity.difference` | 0.06554 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=selectivity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.selectivity.ci_lo` | 0.02011 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=selectivity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.selectivity.ci_hi` | 0.1135 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=selectivity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.yield.difference` | 2184 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=yield, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.yield.ci_lo` | 1997 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=yield, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.yield.ci_hi` | 2374 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=yield, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=yield, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=yield, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_all.difference` | -15.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_all.ci_lo` | -29 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_all.ci_hi` | -3.2 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_wide_gap.difference` | -15.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_wide_gap.ci_lo` | -27.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_wide_gap.ci_hi` | -5.2 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_low_hull.difference` | 10 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_low_hull.ci_lo` | 6.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_low_hull.ci_hi` | 14.6 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_all.difference` | -0.01034 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_all.ci_lo` | -0.01545 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_all.ci_hi` | -0.005973 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_wide_gap.difference` | -0.009188 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_wide_gap.ci_lo` | -0.01365 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_wide_gap.ci_hi` | -0.005303 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_low_hull.difference` | 0.001827 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_low_hull.ci_lo` | 0.001117 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_low_hull.ci_hi` | 0.002668 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.R-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top4.vs_learned.C-D.validity.difference` | 0.2839 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=validity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.validity.ci_lo` | 0.2574 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=validity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.validity.ci_hi` | 0.3146 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=validity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=validity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=validity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.distinct_valid.difference` | -2069 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.distinct_valid.ci_lo` | -2274 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.distinct_valid.ci_hi` | -1862 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=distinct_valid, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.selectivity.difference` | -0.1451 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=selectivity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.selectivity.ci_lo` | -0.1911 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=selectivity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.selectivity.ci_hi` | -0.09619 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=selectivity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=selectivity, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.yield.difference` | -1338 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=yield, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.yield.ci_lo` | -1478 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=yield, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.yield.ci_hi` | -1200 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=yield, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=yield, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=yield, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_all.difference` | 55 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_all.ci_lo` | 42.48 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_all.ci_hi` | 66.51 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_wide_gap.difference` | 11.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_wide_gap.ci_lo` | 0.1625 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_wide_gap.ci_hi` | 21.14 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_low_hull.difference` | 25.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_low_hull.ci_lo` | 23.97 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_low_hull.ci_hi` | 27.86 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_all.difference` | 0.2501 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_all.ci_lo` | 0.2337 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_all.ci_hi` | 0.2691 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_all, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_wide_gap.difference` | 0.109 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_wide_gap.ci_lo` | 0.09938 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_wide_gap.ci_hi` | 0.1207 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_low_hull.difference` | 0.07461 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_low_hull.ci_lo` | 0.06808 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_low_hull.ci_hi` | 0.08206 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top4.vs_learned.C-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=4, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.validity.difference` | 0.3051 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.validity.ci_lo` | 0.2622 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.validity.ci_hi` | 0.3478 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.distinct_valid.difference` | 3220 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.distinct_valid.ci_lo` | 2747 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.distinct_valid.ci_hi` | 3721 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.selectivity.difference` | -0.1019 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.selectivity.ci_lo` | -0.1609 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.selectivity.ci_hi` | -0.03789 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.selectivity.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.selectivity.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.yield.difference` | 1304 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.yield.ci_lo` | 1078 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.yield.ci_hi` | 1530 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_all.difference` | 7.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_all.ci_lo` | -9.6 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_all.ci_hi` | 25.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_all.p_perm` | 0.05556 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_all.p_holm` | 0.05556 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_wide_gap.difference` | 5.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_wide_gap.ci_lo` | -10 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_wide_gap.ci_hi` | 20.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_wide_gap.p_perm` | 0.1349 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_wide_gap.p_holm` | 0.1349 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_low_hull.difference` | 1.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_low_hull.ci_lo` | 0.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_low_hull.ci_hi` | 3.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_low_hull.p_perm` | 0.1667 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.hits_test_low_hull.p_holm` | 0.5 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_all.difference` | -0.006551 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_all.ci_lo` | -0.01182 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_all.ci_hi` | -0.001701 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_wide_gap.difference` | -0.00569 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_wide_gap.ci_lo` | -0.01049 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_wide_gap.ci_hi` | -0.001479 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_low_hull.difference` | 0.0002692 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_low_hull.ci_lo` | 3.401e-05 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_low_hull.ci_hi` | 0.0005884 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_low_hull.p_perm` | 0.1667 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dmasked-D.precision_test_low_hull.p_holm` | 0.5 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.validity.difference` | 0.3479 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.validity.ci_lo` | 0.2302 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.validity.ci_hi` | 0.4342 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.distinct_valid.difference` | -2540 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.distinct_valid.ci_lo` | -2747 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.distinct_valid.ci_hi` | -2327 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.selectivity.difference` | 0.1929 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.selectivity.ci_lo` | 0.1098 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.selectivity.ci_hi` | 0.2779 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.yield.difference` | -1312 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.yield.ci_lo` | -1461 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.yield.ci_hi` | -1163 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_all.difference` | -30.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_all.ci_lo` | -43.01 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_all.ci_hi` | -20 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_wide_gap.difference` | -25.4 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_wide_gap.ci_lo` | -36.6 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_wide_gap.ci_hi` | -15.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_low_hull.difference` | 1.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_low_hull.ci_lo` | 0.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_low_hull.ci_hi` | 3.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.hits_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_all.difference` | 0.01039 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_all.ci_lo` | -0.002344 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_all.ci_hi` | 0.0253 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_all.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_all.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_wide_gap.difference` | 0.009475 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_wide_gap.ci_lo` | -0.003185 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_wide_gap.ci_hi` | 0.0248 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_wide_gap.p_perm` | 0.09524 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_wide_gap.p_holm` | 0.1905 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_low_hull.difference` | 0.006701 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_low_hull.ci_lo` | 0.0009948 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_low_hull.ci_hi` | 0.01463 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshort-D.precision_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.validity.difference` | 0.3623 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.validity.ci_lo` | 0.2461 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.validity.ci_hi` | 0.4507 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.distinct_valid.difference` | -2532 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.distinct_valid.ci_lo` | -2736 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.distinct_valid.ci_hi` | -2320 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.selectivity.difference` | 0.2009 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.selectivity.ci_lo` | 0.114 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.selectivity.ci_hi` | 0.2788 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.yield.difference` | -1304 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.yield.ci_lo` | -1451 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.yield.ci_hi` | -1160 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_all.difference` | -31 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_all.ci_lo` | -43.8 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_all.ci_hi` | -19.8 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.difference` | -25.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.ci_lo` | -36.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.ci_hi` | -15.2 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.difference` | 1.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.ci_lo` | 0.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.ci_hi` | 3.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_all.difference` | 0.007884 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_all.ci_lo` | -0.005323 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_all.ci_hi` | 0.02368 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_all.p_perm` | 0.1667 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_all.p_holm` | 0.1667 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.difference` | 0.009374 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.ci_lo` | -0.002917 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.ci_hi` | 0.02378 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.p_perm` | 0.09524 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.p_holm` | 0.1905 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.difference` | 0.006388 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.ci_lo` | 0.001356 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.ci_hi` | 0.01363 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.validity.difference` | 0.1185 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.validity.ci_lo` | 0.04529 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.validity.ci_hi` | 0.1848 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.validity.p_perm` | 0.02381 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.distinct_valid.difference` | -1079 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.distinct_valid.ci_lo` | -1430 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.distinct_valid.ci_hi` | -690.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.selectivity.difference` | 0.06432 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.selectivity.ci_lo` | 0.007064 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.selectivity.ci_hi` | 0.124 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.selectivity.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.yield.difference` | -421.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.yield.ci_lo` | -658.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.yield.ci_hi` | -167.8 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.yield.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_all.difference` | -20.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_all.ci_lo` | -34.01 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_all.ci_hi` | -7.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_wide_gap.difference` | -17 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_wide_gap.ci_lo` | -28.61 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_wide_gap.ci_hi` | -5.795 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_low_hull.difference` | 0 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_low_hull.ci_hi` | 0 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.hits_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_all.difference` | -0.004469 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_all.ci_lo` | -0.01047 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_all.ci_hi` | 0.001347 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_all.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_all.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_wide_gap.difference` | -0.003652 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_wide_gap.ci_lo` | -0.008706 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_wide_gap.ci_hi` | 0.001355 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_wide_gap.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_wide_gap.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_low_hull.difference` | 0 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_low_hull.ci_hi` | 0 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfull-D.precision_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.validity.difference` | 0.3353 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.validity.ci_lo` | 0.2814 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.validity.ci_hi` | 0.3921 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.distinct_valid.difference` | 387.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.distinct_valid.ci_lo` | -102.8 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.distinct_valid.ci_hi` | 902 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.distinct_valid.p_perm` | 0.2222 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.distinct_valid.p_holm` | 0.2222 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.selectivity.difference` | -0.03052 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.selectivity.ci_lo` | -0.07833 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.selectivity.ci_hi` | 0.0214 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.selectivity.p_perm` | 0.254 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.selectivity.p_holm` | 0.254 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.yield.difference` | 251 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.yield.ci_lo` | -41.41 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.yield.ci_hi` | 570.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.yield.p_perm` | 0.1825 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.yield.p_holm` | 0.1825 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_all.difference` | -17.4 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_all.ci_lo` | -31 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_all.ci_hi` | -4.195 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.difference` | -14 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.ci_lo` | -26.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.ci_hi` | -2 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.difference` | 0.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.ci_hi` | 1 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_all.difference` | -0.007912 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_all.ci_lo` | -0.01329 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_all.ci_hi` | -0.003005 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.difference` | -0.006495 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.ci_lo` | -0.01126 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.ci_hi` | -0.002227 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.difference` | 5.313e-05 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.ci_hi` | 0.0002563 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=4, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top4.vs_random.B-A.distinct_valid.difference` | -2354 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=B, reference_arm=A |
| `top4.vs_random.B-A.distinct_valid.ci_lo` | -2690 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=B, reference_arm=A |
| `top4.vs_random.B-A.distinct_valid.ci_hi` | -2028 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=B, reference_arm=A |
| `top4.vs_random.B-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=B, reference_arm=A |
| `top4.vs_random.B-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=B, reference_arm=A |
| `top4.vs_random.B-A.selectivity.difference` | 0.1653 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=B, reference_arm=A |
| `top4.vs_random.B-A.selectivity.ci_lo` | 0.1523 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=B, reference_arm=A |
| `top4.vs_random.B-A.selectivity.ci_hi` | 0.1786 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=B, reference_arm=A |
| `top4.vs_random.B-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=B, reference_arm=A |
| `top4.vs_random.B-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=B, reference_arm=A |
| `top4.vs_random.B-A.yield.difference` | 469.6 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=B, reference_arm=A |
| `top4.vs_random.B-A.yield.ci_lo` | 375.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=B, reference_arm=A |
| `top4.vs_random.B-A.yield.ci_hi` | 561.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=B, reference_arm=A |
| `top4.vs_random.B-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=B, reference_arm=A |
| `top4.vs_random.B-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=B, reference_arm=A |
| `top4.vs_random.Bgap-A.distinct_valid.difference` | -536.2 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.distinct_valid.ci_lo` | -889.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.distinct_valid.ci_hi` | -189.2 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.selectivity.difference` | 0.3317 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.selectivity.ci_lo` | 0.3185 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.selectivity.ci_hi` | 0.3454 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.yield.difference` | 2324 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.yield.ci_lo` | 2179 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.yield.ci_hi` | 2477 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=Bgap, reference_arm=A |
| `top4.vs_random.Bgap-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=Bgap, reference_arm=A |
| `top4.vs_random.R-A.distinct_valid.difference` | -2484 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=R, reference_arm=A |
| `top4.vs_random.R-A.distinct_valid.ci_lo` | -2788 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=R, reference_arm=A |
| `top4.vs_random.R-A.distinct_valid.ci_hi` | -2204 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=R, reference_arm=A |
| `top4.vs_random.R-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=R, reference_arm=A |
| `top4.vs_random.R-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=R, reference_arm=A |
| `top4.vs_random.R-A.selectivity.difference` | 0.4843 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=R, reference_arm=A |
| `top4.vs_random.R-A.selectivity.ci_lo` | 0.4732 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=R, reference_arm=A |
| `top4.vs_random.R-A.selectivity.ci_hi` | 0.495 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=R, reference_arm=A |
| `top4.vs_random.R-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=R, reference_arm=A |
| `top4.vs_random.R-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=R, reference_arm=A |
| `top4.vs_random.R-A.yield.difference` | 2207 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=R, reference_arm=A |
| `top4.vs_random.R-A.yield.ci_lo` | 2074 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=R, reference_arm=A |
| `top4.vs_random.R-A.yield.ci_hi` | 2342 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=R, reference_arm=A |
| `top4.vs_random.R-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=R, reference_arm=A |
| `top4.vs_random.R-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=R, reference_arm=A |
| `top4.vs_random.C-A.distinct_valid.difference` | -7346 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C, reference_arm=A |
| `top4.vs_random.C-A.distinct_valid.ci_lo` | -7613 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C, reference_arm=A |
| `top4.vs_random.C-A.distinct_valid.ci_hi` | -7095 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C, reference_arm=A |
| `top4.vs_random.C-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C, reference_arm=A |
| `top4.vs_random.C-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C, reference_arm=A |
| `top4.vs_random.C-A.selectivity.difference` | 0.2736 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=C, reference_arm=A |
| `top4.vs_random.C-A.selectivity.ci_lo` | 0.2578 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=C, reference_arm=A |
| `top4.vs_random.C-A.selectivity.ci_hi` | 0.2899 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=C, reference_arm=A |
| `top4.vs_random.C-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=C, reference_arm=A |
| `top4.vs_random.C-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=C, reference_arm=A |
| `top4.vs_random.C-A.yield.difference` | -1315 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=C, reference_arm=A |
| `top4.vs_random.C-A.yield.ci_lo` | -1375 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=C, reference_arm=A |
| `top4.vs_random.C-A.yield.ci_hi` | -1256 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=C, reference_arm=A |
| `top4.vs_random.C-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=C, reference_arm=A |
| `top4.vs_random.C-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=C, reference_arm=A |
| `top4.vs_random.D-A.distinct_valid.difference` | -5277 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=D, reference_arm=A |
| `top4.vs_random.D-A.distinct_valid.ci_lo` | -5633 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=D, reference_arm=A |
| `top4.vs_random.D-A.distinct_valid.ci_hi` | -4961 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=D, reference_arm=A |
| `top4.vs_random.D-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=D, reference_arm=A |
| `top4.vs_random.D-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=D, reference_arm=A |
| `top4.vs_random.D-A.selectivity.difference` | 0.4187 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=D, reference_arm=A |
| `top4.vs_random.D-A.selectivity.ci_lo` | 0.3708 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=D, reference_arm=A |
| `top4.vs_random.D-A.selectivity.ci_hi` | 0.4634 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=D, reference_arm=A |
| `top4.vs_random.D-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=D, reference_arm=A |
| `top4.vs_random.D-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=D, reference_arm=A |
| `top4.vs_random.D-A.yield.difference` | 23.2 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=D, reference_arm=A |
| `top4.vs_random.D-A.yield.ci_lo` | -123.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=D, reference_arm=A |
| `top4.vs_random.D-A.yield.ci_hi` | 175.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=D, reference_arm=A |
| `top4.vs_random.D-A.yield.p_perm` | 0.6587 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=D, reference_arm=A |
| `top4.vs_random.D-A.yield.p_holm` | 0.6587 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=D, reference_arm=A |
| `top4.vs_random.Dmasked-A.distinct_valid.difference` | -2057 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.distinct_valid.ci_lo` | -2572 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.distinct_valid.ci_hi` | -1528 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.selectivity.difference` | 0.3168 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.selectivity.ci_lo` | 0.2764 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.selectivity.ci_hi` | 0.3521 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.yield.difference` | 1328 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.yield.ci_lo` | 1147 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.yield.ci_hi` | 1516 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dmasked-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=Dmasked, reference_arm=A |
| `top4.vs_random.Dshort-A.distinct_valid.difference` | -7817 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.distinct_valid.ci_lo` | -8091 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.distinct_valid.ci_hi` | -7560 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.selectivity.difference` | 0.6117 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.selectivity.ci_lo` | 0.5399 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.selectivity.ci_hi` | 0.6849 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.yield.difference` | -1289 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.yield.ci_lo` | -1362 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.yield.ci_hi` | -1210 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshort-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=Dshort, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.distinct_valid.difference` | -7809 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.distinct_valid.ci_lo` | -8086 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.distinct_valid.ci_hi` | -7554 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.selectivity.difference` | 0.6196 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.selectivity.ci_lo` | 0.5446 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.selectivity.ci_hi` | 0.6865 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.yield.difference` | -1281 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.yield.ci_lo` | -1362 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.yield.ci_hi` | -1205 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dshortmasked-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top4.vs_random.Dfull-A.distinct_valid.difference` | -6356 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.distinct_valid.ci_lo` | -6776 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.distinct_valid.ci_hi` | -5941 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.selectivity.difference` | 0.4831 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.selectivity.ci_lo` | 0.4406 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.selectivity.ci_hi` | 0.5207 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.yield.difference` | -398 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.yield.ci_lo` | -594.6 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.yield.ci_hi` | -178.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfull-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=Dfull, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.distinct_valid.difference` | -4890 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.distinct_valid.ci_lo` | -5413 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.distinct_valid.ci_hi` | -4348 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.selectivity.difference` | 0.3882 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.selectivity.ci_lo` | 0.368 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.selectivity.ci_hi` | 0.4087 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.yield.difference` | 274.2 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.yield.ci_lo` | 17.58 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.yield.ci_hi` | 557.6 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.yield.p_perm` | 0.127 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.Dfullmasked-A.yield.p_holm` | 0.254 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.distinct_valid.difference` | -7885 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.distinct_valid.ci_lo` | -8153 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.distinct_valid.ci_hi` | -7636 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.selectivity.difference` | 0.3076 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.selectivity.ci_lo` | 0.2831 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.selectivity.ci_hi` | 0.3331 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.yield.difference` | -1430 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.yield.ci_lo` | -1487 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.yield.ci_hi` | -1372 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-2-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-2, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.distinct_valid.difference` | -6152 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.distinct_valid.ci_lo` | -6432 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.distinct_valid.ci_hi` | -5899 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.distinct_valid.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=distinct_valid, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.selectivity.difference` | 0.2496 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.selectivity.ci_lo` | 0.2356 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.selectivity.ci_hi` | 0.2631 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.selectivity.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=selectivity, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.yield.difference` | -974 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.yield.ci_lo` | -1037 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.yield.ci_hi` | -909.5 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-4, reference_arm=A |
| `top4.vs_random.C_thr1e-4-A.yield.p_holm` | 0.09524 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=4, metric=yield, arm=C_thr1e-4, reference_arm=A |
| `top3.vs_learned.A-D.validity.difference` | 0.2562 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=validity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.validity.ci_lo` | 0.2155 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=validity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.validity.ci_hi` | 0.2982 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=validity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=validity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=validity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.distinct_valid.difference` | 5048 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.distinct_valid.ci_lo` | 4693 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.distinct_valid.ci_hi` | 5430 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.selectivity.difference` | -0.3909 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=selectivity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.selectivity.ci_lo` | -0.4385 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=selectivity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.selectivity.ci_hi` | -0.3386 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=selectivity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.yield.difference` | 224.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=yield, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.yield.ci_lo` | 102.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=yield, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.yield.ci_hi` | 348.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=yield, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=yield, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=yield, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_all.difference` | 52.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_all.ci_lo` | 31.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_all.ci_hi` | 78.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_wide_gap.difference` | 18.6 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_wide_gap.ci_lo` | 7 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_wide_gap.ci_hi` | 33 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_low_hull.difference` | 22.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_low_hull.ci_lo` | 15.6 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_low_hull.ci_hi` | 31.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_all.difference` | 0.004156 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_all.ci_lo` | 0.0006416 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_all.ci_hi` | 0.008311 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_wide_gap.difference` | 3.531e-05 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_wide_gap.ci_lo` | -0.00234 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_wide_gap.ci_hi` | 0.002628 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_wide_gap.p_perm` | 0.8651 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_wide_gap.p_holm` | 0.8651 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_low_hull.difference` | 0.003226 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_low_hull.ci_lo` | 0.002201 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_low_hull.ci_hi` | 0.004434 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.A-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=A, reference_arm=D |
| `top3.vs_learned.B-D.validity.difference` | 0.2213 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=validity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.validity.ci_lo` | 0.1834 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=validity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.validity.ci_hi` | 0.2592 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=validity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=validity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=validity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.distinct_valid.difference` | 2644 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.distinct_valid.ci_lo` | 2367 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.distinct_valid.ci_hi` | 2931 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.selectivity.difference` | -0.2253 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=selectivity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.selectivity.ci_lo` | -0.2733 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=selectivity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.selectivity.ci_hi` | -0.1723 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=selectivity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.yield.difference` | 491.6 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=yield, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.yield.ci_lo` | 362 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=yield, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.yield.ci_hi` | 620.6 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=yield, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=yield, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=yield, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_all.difference` | 46.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_all.ci_lo` | 28.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_all.ci_hi` | 68.6 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_wide_gap.difference` | 18.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_wide_gap.ci_lo` | 8.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_wide_gap.ci_hi` | 32.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_low_hull.difference` | 22 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_low_hull.ci_lo` | 15 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_low_hull.ci_hi` | 30.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_all.difference` | 0.007379 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_all.ci_lo` | 0.003368 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_all.ci_hi` | 0.01233 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_wide_gap.difference` | 0.002012 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_wide_gap.ci_lo` | -0.0007608 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_wide_gap.ci_hi` | 0.005094 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_low_hull.difference` | 0.004701 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_low_hull.ci_lo` | 0.003207 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_low_hull.ci_hi` | 0.006541 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.B-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=B, reference_arm=D |
| `top3.vs_learned.Bgap-D.validity.difference` | 0.1838 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=validity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.validity.ci_lo` | 0.1488 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=validity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.validity.ci_hi` | 0.2203 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=validity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=validity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=validity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.distinct_valid.difference` | 3095 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.distinct_valid.ci_lo` | 2792 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.distinct_valid.ci_hi` | 3394 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.selectivity.difference` | -0.06577 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.selectivity.ci_lo` | -0.1158 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.selectivity.ci_hi` | -0.01224 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.selectivity.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.selectivity.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.yield.difference` | 1511 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=yield, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.yield.ci_lo` | 1341 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=yield, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.yield.ci_hi` | 1685 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=yield, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=yield, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=yield, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_all.difference` | 21.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_all.ci_lo` | 10.6 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_all.ci_hi` | 33.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_wide_gap.difference` | 12.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_wide_gap.ci_lo` | 4.6 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_wide_gap.ci_hi` | 20.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_low_hull.difference` | 12.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_low_hull.ci_lo` | 7.6 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_low_hull.ci_hi` | 17.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_all.difference` | 0.001361 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_all.ci_lo` | -0.001512 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_all.ci_hi` | 0.004131 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_all.p_perm` | 0.03175 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_all.p_holm` | 0.06349 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_wide_gap.difference` | 0.0002015 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_wide_gap.ci_lo` | -0.002007 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_wide_gap.ci_hi` | 0.002238 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_wide_gap.p_perm` | 0.3571 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_wide_gap.p_holm` | 0.7143 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_low_hull.difference` | 0.002383 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_low_hull.ci_lo` | 0.001469 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_low_hull.ci_hi` | 0.00335 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.Bgap-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Bgap, reference_arm=D |
| `top3.vs_learned.R-D.validity.difference` | 0.1663 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=validity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.validity.ci_lo` | 0.124 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=validity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.validity.ci_hi` | 0.2121 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=validity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=validity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=validity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.distinct_valid.difference` | 2524 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.distinct_valid.ci_lo` | 2281 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.distinct_valid.ci_hi` | 2756 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.selectivity.difference` | 0.09206 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=selectivity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.selectivity.ci_lo` | 0.0435 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=selectivity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.selectivity.ci_hi` | 0.145 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=selectivity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.yield.difference` | 1967 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=yield, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.yield.ci_lo` | 1811 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=yield, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.yield.ci_hi` | 2126 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=yield, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=yield, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=yield, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_all.difference` | 10.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_all.ci_lo` | 2.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_all.ci_hi` | 17.6 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_wide_gap.difference` | 6.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_wide_gap.ci_lo` | -0.2 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_wide_gap.ci_hi` | 12.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_low_hull.difference` | 9.2 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_low_hull.ci_lo` | 5.4 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_low_hull.ci_hi` | 13.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_all.difference` | -0.0002805 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_all.ci_lo` | -0.002742 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_all.ci_hi` | 0.001888 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_all.p_perm` | 0.5317 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_all.p_holm` | 0.5317 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_wide_gap.difference` | -0.0006851 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_wide_gap.ci_lo` | -0.002725 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_wide_gap.ci_hi` | 0.00122 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_wide_gap.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_wide_gap.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_low_hull.difference` | 0.001963 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_low_hull.ci_lo` | 0.001163 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_low_hull.ci_hi` | 0.002863 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.R-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=R, reference_arm=D |
| `top3.vs_learned.C-D.validity.difference` | 0.2188 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=validity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.validity.ci_lo` | 0.1872 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=validity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.validity.ci_hi` | 0.2531 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=validity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=validity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=validity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.distinct_valid.difference` | -1596 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.distinct_valid.ci_lo` | -1797 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.distinct_valid.ci_hi` | -1402 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=distinct_valid, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.selectivity.difference` | -0.1984 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=selectivity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.selectivity.ci_lo` | -0.2485 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=selectivity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.selectivity.ci_hi` | -0.1463 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=selectivity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=selectivity, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.yield.difference` | -1159 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=yield, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.yield.ci_lo` | -1272 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=yield, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.yield.ci_hi` | -1054 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=yield, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=yield, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=yield, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_all.difference` | 70.4 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_all.ci_lo` | 64.96 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_all.ci_hi` | 75.9 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_wide_gap.difference` | 26.6 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_wide_gap.ci_lo` | 22.14 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_wide_gap.ci_hi` | 30.74 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_low_hull.difference` | 25.8 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_low_hull.ci_lo` | 24.02 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_low_hull.ci_hi` | 27.7 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.hits_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=hits_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_all.difference` | 0.2242 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_all.ci_lo` | 0.2106 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_all.ci_hi` | 0.2398 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_all, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_wide_gap.difference` | 0.09506 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_wide_gap.ci_lo` | 0.08746 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_wide_gap.ci_hi` | 0.104 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_low_hull.difference` | 0.07326 | results/b6_pairwise.csv | difference | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_low_hull.ci_lo` | 0.06728 | results/b6_pairwise.csv | ci_lo | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_low_hull.ci_hi` | 0.0802 | results/b6_pairwise.csv | ci_hi | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_low_hull.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top3.vs_learned.C-D.precision_test_low_hull.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=vs_learned, top_cations=3, metric=precision_test_low_hull, arm=C, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.validity.difference` | 0.2334 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.validity.ci_lo` | 0.1879 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.validity.ci_hi` | 0.2779 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.distinct_valid.difference` | 1616 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.distinct_valid.ci_lo` | 1242 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.distinct_valid.ci_hi` | 2032 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.selectivity.difference` | -0.08737 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.selectivity.ci_lo` | -0.1525 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.selectivity.ci_hi` | -0.02218 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.selectivity.p_perm` | 0.03968 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.yield.difference` | 636.4 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.yield.ci_lo` | 468.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.yield.ci_hi` | 801.2 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_all.difference` | 5 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_all.ci_lo` | -1.8 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_all.ci_hi` | 12.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_all.p_perm` | 0.01587 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_all.p_holm` | 0.04762 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_wide_gap.difference` | 2.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_wide_gap.ci_lo` | -3.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_wide_gap.ci_hi` | 7.8 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_wide_gap.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_wide_gap.p_holm` | 0.119 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_low_hull.difference` | 1.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_low_hull.ci_lo` | 0.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_low_hull.ci_hi` | 3.205 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_low_hull.p_perm` | 0.1667 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.hits_test_low_hull.p_holm` | 0.5 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_all.difference` | -0.0006676 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_all.ci_lo` | -0.003065 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_all.ci_hi` | 0.00178 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_all.p_perm` | 0.1667 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_all.p_holm` | 0.3333 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_wide_gap.difference` | -0.001016 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_wide_gap.ci_lo` | -0.002958 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_wide_gap.ci_hi` | 0.001015 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_low_hull.difference` | 0.0004088 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_low_hull.ci_lo` | 4.703e-05 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_low_hull.ci_hi` | 0.0008417 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_low_hull.p_perm` | 0.1667 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dmasked-D.precision_test_low_hull.p_holm` | 0.5 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.validity.difference` | 0.3116 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.validity.ci_lo` | 0.1821 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.validity.ci_hi` | 0.4037 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.distinct_valid.difference` | -2078 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.distinct_valid.ci_lo` | -2285 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.distinct_valid.ci_hi` | -1878 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.selectivity.difference` | 0.2146 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.selectivity.ci_lo` | 0.1257 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.selectivity.ci_hi` | 0.2963 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.yield.difference` | -1176 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.yield.ci_lo` | -1292 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.yield.ci_hi` | -1064 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_all.difference` | -6.4 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_all.ci_lo` | -11.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_all.ci_hi` | -1.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_wide_gap.difference` | -4.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_wide_gap.ci_lo` | -9.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_wide_gap.ci_hi` | -0.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_low_hull.difference` | 1.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_low_hull.ci_lo` | 0.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_low_hull.ci_hi` | 3.2 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.hits_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_all.difference` | 0.01713 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_all.ci_lo` | 0.004539 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_all.ci_hi` | 0.03331 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_wide_gap.difference` | 0.01551 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_wide_gap.ci_lo` | 0.003744 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_wide_gap.ci_hi` | 0.03025 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_low_hull.difference` | 0.008947 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_low_hull.ci_lo` | 0.001674 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_low_hull.ci_hi` | 0.01879 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshort-D.precision_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshort, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.validity.difference` | 0.3184 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.validity.ci_lo` | 0.1895 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.validity.ci_hi` | 0.4176 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.distinct_valid.difference` | -2075 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.distinct_valid.ci_lo` | -2288 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.distinct_valid.ci_hi` | -1875 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.selectivity.difference` | 0.2306 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.selectivity.ci_lo` | 0.1425 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.selectivity.ci_hi` | 0.3054 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.yield.difference` | -1170 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.yield.ci_lo` | -1290 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.yield.ci_hi` | -1059 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_all.difference` | -6.4 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_all.ci_lo` | -11.6 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_all.ci_hi` | -1.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.difference` | -4.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.ci_lo` | -9.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.ci_hi` | -0.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.difference` | 1.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.ci_lo` | 0.2 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.ci_hi` | 3.2 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.hits_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_all.difference` | 0.0166 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_all.ci_lo` | 0.00411 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_all.ci_hi` | 0.03207 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_all.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_all.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.difference` | 0.01512 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.ci_lo` | 0.003271 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.ci_hi` | 0.02933 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.difference` | 0.008631 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.ci_lo` | 0.001297 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.ci_hi` | 0.01818 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dshortmasked-D.precision_test_low_hull.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dshortmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.validity.difference` | 0.1004 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.validity.ci_lo` | 0.02518 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.validity.ci_hi` | 0.1721 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.validity.p_perm` | 0.02381 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.distinct_valid.difference` | -954.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.distinct_valid.ci_lo` | -1238 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.distinct_valid.ci_hi` | -661.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.distinct_valid.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.selectivity.difference` | 0.1059 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.selectivity.ci_lo` | 0.04959 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.selectivity.ci_hi` | 0.1653 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.selectivity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.yield.difference` | -418.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.yield.ci_lo` | -607.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.yield.ci_hi` | -213.4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.yield.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_all.difference` | -1.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_all.ci_lo` | -7.6 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_all.ci_hi` | 4 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_all.p_perm` | 0.119 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_all.p_holm` | 0.2381 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_wide_gap.difference` | -1.4 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_wide_gap.ci_lo` | -6.4 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_wide_gap.ci_hi` | 3.8 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_wide_gap.p_perm` | 0.03968 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_wide_gap.p_holm` | 0.119 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_low_hull.difference` | 0 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_low_hull.ci_hi` | 0 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.hits_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_all.difference` | 0.002121 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_all.ci_lo` | -0.001303 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_all.ci_hi` | 0.006092 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_all.p_perm` | 0.02381 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_all.p_holm` | 0.07143 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_wide_gap.difference` | 0.001789 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_wide_gap.ci_lo` | -0.001269 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_wide_gap.ci_hi` | 0.00521 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_wide_gap.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_wide_gap.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_low_hull.difference` | 0 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_low_hull.ci_hi` | 0 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfull-D.precision_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfull, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.validity.difference` | 0.272 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.validity.ci_lo` | 0.2033 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.validity.ci_hi` | 0.3385 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.validity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.validity.p_holm` | 0.03968 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=validity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.distinct_valid.difference` | -128.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.distinct_valid.ci_lo` | -479.6 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.distinct_valid.ci_hi` | 229.3 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.distinct_valid.p_perm` | 0.4603 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.distinct_valid.p_holm` | 0.4603 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.selectivity.difference` | 0.01915 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.selectivity.ci_lo` | -0.03773 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.selectivity.ci_hi` | 0.07532 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.selectivity.p_perm` | 0.5476 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.selectivity.p_holm` | 0.5476 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.yield.difference` | -15.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.yield.ci_lo` | -237.8 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.yield.ci_hi` | 215.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.yield.p_perm` | 0.9206 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.yield.p_holm` | 0.9206 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_all.difference` | -0.8 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_all.ci_lo` | -6.6 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_all.ci_hi` | 4.8 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_all.p_perm` | 0.3571 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_all.p_holm` | 0.3571 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.difference` | -0.6 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.ci_lo` | -5.805 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.ci_hi` | 4.6 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.p_perm` | 0.2778 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_wide_gap.p_holm` | 0.2778 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.difference` | 0.2 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.ci_hi` | 0.8 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.hits_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=hits_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_all.difference` | -8.15e-05 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_all.ci_lo` | -0.002846 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_all.ci_hi` | 0.002679 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_all.p_perm` | 0.8413 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_all.p_holm` | 0.8413 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_all, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.difference` | -3.702e-05 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.ci_lo` | -0.002503 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.ci_hi` | 0.002445 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.p_perm` | 0.9206 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_wide_gap.p_holm` | 0.9206 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_wide_gap, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.difference` | 8.15e-05 | results/b6_pairwise.csv | difference | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.ci_lo` | 0 | results/b6_pairwise.csv | ci_lo | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.ci_hi` | 0.0003437 | results/b6_pairwise.csv | ci_hi | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.p_perm` | 1 | results/b6_pairwise.csv | p_perm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.variant_vs_learned.Dfullmasked-D.precision_test_low_hull.p_holm` | 1 | results/b6_pairwise.csv | p_holm | comparison=variant_vs_learned, top_cations=3, metric=precision_test_low_hull, arm=Dfullmasked, reference_arm=D |
| `top3.vs_random.B-A.distinct_valid.difference` | -2404 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=B, reference_arm=A |
| `top3.vs_random.B-A.distinct_valid.ci_lo` | -2783 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=B, reference_arm=A |
| `top3.vs_random.B-A.distinct_valid.ci_hi` | -2043 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=B, reference_arm=A |
| `top3.vs_random.B-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=B, reference_arm=A |
| `top3.vs_random.B-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=B, reference_arm=A |
| `top3.vs_random.B-A.selectivity.difference` | 0.1656 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=B, reference_arm=A |
| `top3.vs_random.B-A.selectivity.ci_lo` | 0.1484 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=B, reference_arm=A |
| `top3.vs_random.B-A.selectivity.ci_hi` | 0.1824 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=B, reference_arm=A |
| `top3.vs_random.B-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=B, reference_arm=A |
| `top3.vs_random.B-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=B, reference_arm=A |
| `top3.vs_random.B-A.yield.difference` | 266.8 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=B, reference_arm=A |
| `top3.vs_random.B-A.yield.ci_lo` | 165.4 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=B, reference_arm=A |
| `top3.vs_random.B-A.yield.ci_hi` | 371.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=B, reference_arm=A |
| `top3.vs_random.B-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=B, reference_arm=A |
| `top3.vs_random.B-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=B, reference_arm=A |
| `top3.vs_random.Bgap-A.distinct_valid.difference` | -1953 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.distinct_valid.ci_lo` | -2363 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.distinct_valid.ci_hi` | -1572 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.selectivity.difference` | 0.3251 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.selectivity.ci_lo` | 0.3063 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.selectivity.ci_hi` | 0.343 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.yield.difference` | 1286 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.yield.ci_lo` | 1126 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.yield.ci_hi` | 1443 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=Bgap, reference_arm=A |
| `top3.vs_random.Bgap-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=Bgap, reference_arm=A |
| `top3.vs_random.R-A.distinct_valid.difference` | -2524 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=R, reference_arm=A |
| `top3.vs_random.R-A.distinct_valid.ci_lo` | -2880 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=R, reference_arm=A |
| `top3.vs_random.R-A.distinct_valid.ci_hi` | -2204 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=R, reference_arm=A |
| `top3.vs_random.R-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=R, reference_arm=A |
| `top3.vs_random.R-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=R, reference_arm=A |
| `top3.vs_random.R-A.selectivity.difference` | 0.4829 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=R, reference_arm=A |
| `top3.vs_random.R-A.selectivity.ci_lo` | 0.4689 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=R, reference_arm=A |
| `top3.vs_random.R-A.selectivity.ci_hi` | 0.4969 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=R, reference_arm=A |
| `top3.vs_random.R-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=R, reference_arm=A |
| `top3.vs_random.R-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=R, reference_arm=A |
| `top3.vs_random.R-A.yield.difference` | 1742 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=R, reference_arm=A |
| `top3.vs_random.R-A.yield.ci_lo` | 1610 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=R, reference_arm=A |
| `top3.vs_random.R-A.yield.ci_hi` | 1872 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=R, reference_arm=A |
| `top3.vs_random.R-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=R, reference_arm=A |
| `top3.vs_random.R-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=R, reference_arm=A |
| `top3.vs_random.C-A.distinct_valid.difference` | -6644 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=C, reference_arm=A |
| `top3.vs_random.C-A.distinct_valid.ci_lo` | -6971 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=C, reference_arm=A |
| `top3.vs_random.C-A.distinct_valid.ci_hi` | -6351 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=C, reference_arm=A |
| `top3.vs_random.C-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=C, reference_arm=A |
| `top3.vs_random.C-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=C, reference_arm=A |
| `top3.vs_random.C-A.selectivity.difference` | 0.1925 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=C, reference_arm=A |
| `top3.vs_random.C-A.selectivity.ci_lo` | 0.1759 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=C, reference_arm=A |
| `top3.vs_random.C-A.selectivity.ci_hi` | 0.2098 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=C, reference_arm=A |
| `top3.vs_random.C-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=C, reference_arm=A |
| `top3.vs_random.C-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=C, reference_arm=A |
| `top3.vs_random.C-A.yield.difference` | -1383 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=C, reference_arm=A |
| `top3.vs_random.C-A.yield.ci_lo` | -1446 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=C, reference_arm=A |
| `top3.vs_random.C-A.yield.ci_hi` | -1320 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=C, reference_arm=A |
| `top3.vs_random.C-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=C, reference_arm=A |
| `top3.vs_random.C-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=C, reference_arm=A |
| `top3.vs_random.D-A.distinct_valid.difference` | -5048 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=D, reference_arm=A |
| `top3.vs_random.D-A.distinct_valid.ci_lo` | -5430 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=D, reference_arm=A |
| `top3.vs_random.D-A.distinct_valid.ci_hi` | -4693 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=D, reference_arm=A |
| `top3.vs_random.D-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=D, reference_arm=A |
| `top3.vs_random.D-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=D, reference_arm=A |
| `top3.vs_random.D-A.selectivity.difference` | 0.3909 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=D, reference_arm=A |
| `top3.vs_random.D-A.selectivity.ci_lo` | 0.3386 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=D, reference_arm=A |
| `top3.vs_random.D-A.selectivity.ci_hi` | 0.4385 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=D, reference_arm=A |
| `top3.vs_random.D-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=D, reference_arm=A |
| `top3.vs_random.D-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=D, reference_arm=A |
| `top3.vs_random.D-A.yield.difference` | -224.8 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=D, reference_arm=A |
| `top3.vs_random.D-A.yield.ci_lo` | -348.8 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=D, reference_arm=A |
| `top3.vs_random.D-A.yield.ci_hi` | -102.8 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=D, reference_arm=A |
| `top3.vs_random.D-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=D, reference_arm=A |
| `top3.vs_random.D-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=D, reference_arm=A |
| `top3.vs_random.Dmasked-A.distinct_valid.difference` | -3432 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.distinct_valid.ci_lo` | -3877 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.distinct_valid.ci_hi` | -2969 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.selectivity.difference` | 0.3035 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.selectivity.ci_lo` | 0.2584 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.selectivity.ci_hi` | 0.3445 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.yield.difference` | 411.6 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.yield.ci_lo` | 269.4 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.yield.ci_hi` | 555.7 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dmasked-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=Dmasked, reference_arm=A |
| `top3.vs_random.Dshort-A.distinct_valid.difference` | -7127 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.distinct_valid.ci_lo` | -7464 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.distinct_valid.ci_hi` | -6827 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.selectivity.difference` | 0.6055 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.selectivity.ci_lo` | 0.5267 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.selectivity.ci_hi` | 0.6708 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.yield.difference` | -1401 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.yield.ci_lo` | -1476 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.yield.ci_hi` | -1327 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshort-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=Dshort, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.distinct_valid.difference` | -7123 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.distinct_valid.ci_lo` | -7461 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.distinct_valid.ci_hi` | -6825 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.selectivity.difference` | 0.6215 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.selectivity.ci_lo` | 0.5494 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.selectivity.ci_hi` | 0.6765 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.yield.difference` | -1395 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.yield.ci_lo` | -1471 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.yield.ci_hi` | -1319 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dshortmasked-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=Dshortmasked, reference_arm=A |
| `top3.vs_random.Dfull-A.distinct_valid.difference` | -6003 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.distinct_valid.ci_lo` | -6398 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.distinct_valid.ci_hi` | -5633 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.selectivity.difference` | 0.4968 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.selectivity.ci_lo` | 0.4627 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.selectivity.ci_hi` | 0.5289 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.yield.difference` | -643.6 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.yield.ci_lo` | -814 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.yield.ci_hi` | -457.4 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.yield.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfull-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=Dfull, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.distinct_valid.difference` | -5177 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.distinct_valid.ci_lo` | -5591 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.distinct_valid.ci_hi` | -4779 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.distinct_valid.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.distinct_valid.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=distinct_valid, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.selectivity.difference` | 0.41 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.selectivity.ci_lo` | 0.3815 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.selectivity.ci_hi` | 0.4371 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.selectivity.p_perm` | 0.007937 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.selectivity.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=selectivity, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.yield.difference` | -240 | results/b6_pairwise.csv | difference | comparison=vs_random, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.yield.ci_lo` | -440.4 | results/b6_pairwise.csv | ci_lo | comparison=vs_random, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.yield.ci_hi` | -39.39 | results/b6_pairwise.csv | ci_hi | comparison=vs_random, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.yield.p_perm` | 0.04762 | results/b6_pairwise.csv | p_perm | comparison=vs_random, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top3.vs_random.Dfullmasked-A.yield.p_holm` | 0.07937 | results/b6_pairwise.csv | p_holm | comparison=vs_random, top_cations=3, metric=yield, arm=Dfullmasked, reference_arm=A |
| `top4.rediscovery.A.test_all.pooled_hits` | 75 | results/b6_rediscovery.csv | hits | arm=A, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.A.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=A, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.A.test_all.pooled_recall` | 0.0983 | results/b6_rediscovery.csv | recall | arm=A, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.A.test_all.pooled_recall_reachable` | 0.5102 | results/b6_rediscovery.csv | recall_reachable | arm=A, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.A.test_all.pooled_precision` | 0.002391 | results/b6_rediscovery.csv | precision | arm=A, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.A.test_all.pooled_enrichment` | 1 | results/b6_rediscovery.csv | enrichment | arm=A, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.A.test_all.per_run_hits_mean` | 62.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=A, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.A.test_wide_gap.pooled_hits` | 31 | results/b6_rediscovery.csv | hits | arm=A, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.A.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=A, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.A.test_wide_gap.pooled_recall` | 0.1732 | results/b6_rediscovery.csv | recall | arm=A, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.A.test_wide_gap.pooled_recall_reachable` | 0.369 | results/b6_rediscovery.csv | recall_reachable | arm=A, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.A.test_wide_gap.pooled_precision` | 0.0009882 | results/b6_rediscovery.csv | precision | arm=A, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.A.test_wide_gap.pooled_enrichment` | 1 | results/b6_rediscovery.csv | enrichment | arm=A, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.A.test_wide_gap.per_run_hits_mean` | 26.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=A, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.A.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=A, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.A.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=A, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.A.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=A, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.A.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=A, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.A.test_low_hull.pooled_precision` | 0.0008607 | results/b6_rediscovery.csv | precision | arm=A, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.A.test_low_hull.pooled_enrichment` | 1 | results/b6_rediscovery.csv | enrichment | arm=A, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.A.test_low_hull.per_run_hits_mean` | 22.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=A, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.B.test_all.pooled_hits` | 85 | results/b6_rediscovery.csv | hits | arm=B, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.B.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=B, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.B.test_all.pooled_recall` | 0.1114 | results/b6_rediscovery.csv | recall | arm=B, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.B.test_all.pooled_recall_reachable` | 0.5782 | results/b6_rediscovery.csv | recall_reachable | arm=B, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.B.test_all.pooled_precision` | 0.004306 | results/b6_rediscovery.csv | precision | arm=B, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.B.test_all.pooled_enrichment` | 1.801 | results/b6_rediscovery.csv | enrichment | arm=B, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.B.test_all.per_run_hits_mean` | 55.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=B, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.B.test_wide_gap.pooled_hits` | 37 | results/b6_rediscovery.csv | hits | arm=B, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.B.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=B, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.B.test_wide_gap.pooled_recall` | 0.2067 | results/b6_rediscovery.csv | recall | arm=B, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.B.test_wide_gap.pooled_recall_reachable` | 0.4405 | results/b6_rediscovery.csv | recall_reachable | arm=B, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.B.test_wide_gap.pooled_precision` | 0.001874 | results/b6_rediscovery.csv | precision | arm=B, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.B.test_wide_gap.pooled_enrichment` | 1.897 | results/b6_rediscovery.csv | enrichment | arm=B, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.B.test_wide_gap.per_run_hits_mean` | 26.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=B, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.B.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=B, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.B.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=B, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.B.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=B, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.B.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=B, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.B.test_low_hull.pooled_precision` | 0.001368 | results/b6_rediscovery.csv | precision | arm=B, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.B.test_low_hull.pooled_enrichment` | 1.589 | results/b6_rediscovery.csv | enrichment | arm=B, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.B.test_low_hull.per_run_hits_mean` | 21.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=B, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Bgap.test_all.pooled_hits` | 99 | results/b6_rediscovery.csv | hits | arm=Bgap, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Bgap.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Bgap, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Bgap.test_all.pooled_recall` | 0.1298 | results/b6_rediscovery.csv | recall | arm=Bgap, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Bgap.test_all.pooled_recall_reachable` | 0.6735 | results/b6_rediscovery.csv | recall_reachable | arm=Bgap, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Bgap.test_all.pooled_precision` | 0.003765 | results/b6_rediscovery.csv | precision | arm=Bgap, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Bgap.test_all.pooled_enrichment` | 1.575 | results/b6_rediscovery.csv | enrichment | arm=Bgap, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Bgap.test_all.per_run_hits_mean` | 42.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Bgap, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Bgap.test_wide_gap.pooled_hits` | 64 | results/b6_rediscovery.csv | hits | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Bgap.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Bgap.test_wide_gap.pooled_recall` | 0.3575 | results/b6_rediscovery.csv | recall | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Bgap.test_wide_gap.pooled_recall_reachable` | 0.7619 | results/b6_rediscovery.csv | recall_reachable | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Bgap.test_wide_gap.pooled_precision` | 0.002434 | results/b6_rediscovery.csv | precision | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Bgap.test_wide_gap.pooled_enrichment` | 2.463 | results/b6_rediscovery.csv | enrichment | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Bgap.test_wide_gap.per_run_hits_mean` | 28.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Bgap, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Bgap.test_low_hull.pooled_hits` | 17 | results/b6_rediscovery.csv | hits | arm=Bgap, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Bgap.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Bgap, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Bgap.test_low_hull.pooled_recall` | 0.1889 | results/b6_rediscovery.csv | recall | arm=Bgap, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Bgap.test_low_hull.pooled_recall_reachable` | 0.6296 | results/b6_rediscovery.csv | recall_reachable | arm=Bgap, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Bgap.test_low_hull.pooled_precision` | 0.0006465 | results/b6_rediscovery.csv | precision | arm=Bgap, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Bgap.test_low_hull.pooled_enrichment` | 0.7512 | results/b6_rediscovery.csv | enrichment | arm=Bgap, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Bgap.test_low_hull.per_run_hits_mean` | 11.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Bgap, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.R.test_all.pooled_hits` | 30 | results/b6_rediscovery.csv | hits | arm=R, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.R.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=R, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.R.test_all.pooled_recall` | 0.03932 | results/b6_rediscovery.csv | recall | arm=R, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.R.test_all.pooled_recall_reachable` | 0.2041 | results/b6_rediscovery.csv | recall_reachable | arm=R, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.R.test_all.pooled_precision` | 0.001497 | results/b6_rediscovery.csv | precision | arm=R, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.R.test_all.pooled_enrichment` | 0.626 | results/b6_rediscovery.csv | enrichment | arm=R, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.R.test_all.per_run_hits_mean` | 21 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=R, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.R.test_wide_gap.pooled_hits` | 21 | results/b6_rediscovery.csv | hits | arm=R, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.R.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=R, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.R.test_wide_gap.pooled_recall` | 0.1173 | results/b6_rediscovery.csv | recall | arm=R, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.R.test_wide_gap.pooled_recall_reachable` | 0.25 | results/b6_rediscovery.csv | recall_reachable | arm=R, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.R.test_wide_gap.pooled_precision` | 0.001048 | results/b6_rediscovery.csv | precision | arm=R, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.R.test_wide_gap.pooled_enrichment` | 1.06 | results/b6_rediscovery.csv | enrichment | arm=R, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.R.test_wide_gap.per_run_hits_mean` | 14.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=R, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.R.test_low_hull.pooled_hits` | 10 | results/b6_rediscovery.csv | hits | arm=R, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.R.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=R, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.R.test_low_hull.pooled_recall` | 0.1111 | results/b6_rediscovery.csv | recall | arm=R, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.R.test_low_hull.pooled_recall_reachable` | 0.3704 | results/b6_rediscovery.csv | recall_reachable | arm=R, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.R.test_low_hull.pooled_precision` | 0.0004989 | results/b6_rediscovery.csv | precision | arm=R, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.R.test_low_hull.pooled_enrichment` | 0.5796 | results/b6_rediscovery.csv | enrichment | arm=R, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.R.test_low_hull.per_run_hits_mean` | 10 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=R, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.C.test_all.pooled_hits` | 93 | results/b6_rediscovery.csv | hits | arm=C, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=C, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C.test_all.pooled_recall` | 0.1219 | results/b6_rediscovery.csv | recall | arm=C, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C.test_all.pooled_recall_reachable` | 0.6327 | results/b6_rediscovery.csv | recall_reachable | arm=C, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C.test_all.pooled_precision` | 0.2274 | results/b6_rediscovery.csv | precision | arm=C, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C.test_all.pooled_enrichment` | 95.11 | results/b6_rediscovery.csv | enrichment | arm=C, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C.test_all.per_run_hits_mean` | 91.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.C.test_wide_gap.pooled_hits` | 43 | results/b6_rediscovery.csv | hits | arm=C, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=C, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C.test_wide_gap.pooled_recall` | 0.2402 | results/b6_rediscovery.csv | recall | arm=C, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C.test_wide_gap.pooled_recall_reachable` | 0.5119 | results/b6_rediscovery.csv | recall_reachable | arm=C, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C.test_wide_gap.pooled_precision` | 0.1051 | results/b6_rediscovery.csv | precision | arm=C, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C.test_wide_gap.pooled_enrichment` | 106.4 | results/b6_rediscovery.csv | enrichment | arm=C, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C.test_wide_gap.per_run_hits_mean` | 41.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.C.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=C, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=C, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=C, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=C, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C.test_low_hull.pooled_precision` | 0.06601 | results/b6_rediscovery.csv | precision | arm=C, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C.test_low_hull.pooled_enrichment` | 76.7 | results/b6_rediscovery.csv | enrichment | arm=C, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C.test_low_hull.per_run_hits_mean` | 25.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.D.test_all.pooled_hits` | 61 | results/b6_rediscovery.csv | hits | arm=D, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.D.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=D, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.D.test_all.pooled_recall` | 0.07995 | results/b6_rediscovery.csv | recall | arm=D, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.D.test_all.pooled_recall_reachable` | 0.415 | results/b6_rediscovery.csv | recall_reachable | arm=D, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.D.test_all.pooled_precision` | 0.006856 | results/b6_rediscovery.csv | precision | arm=D, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.D.test_all.pooled_enrichment` | 2.868 | results/b6_rediscovery.csv | enrichment | arm=D, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.D.test_all.per_run_hits_mean` | 36.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=D, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.D.test_wide_gap.pooled_hits` | 48 | results/b6_rediscovery.csv | hits | arm=D, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.D.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=D, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.D.test_wide_gap.pooled_recall` | 0.2682 | results/b6_rediscovery.csv | recall | arm=D, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.D.test_wide_gap.pooled_recall_reachable` | 0.5714 | results/b6_rediscovery.csv | recall_reachable | arm=D, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.D.test_wide_gap.pooled_precision` | 0.005395 | results/b6_rediscovery.csv | precision | arm=D, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.D.test_wide_gap.pooled_enrichment` | 5.46 | results/b6_rediscovery.csv | enrichment | arm=D, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.D.test_wide_gap.per_run_hits_mean` | 30.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=D, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.D.test_low_hull.pooled_hits` | 0 | results/b6_rediscovery.csv | hits | arm=D, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.D.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=D, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.D.test_low_hull.pooled_recall` | 0 | results/b6_rediscovery.csv | recall | arm=D, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.D.test_low_hull.pooled_recall_reachable` | 0 | results/b6_rediscovery.csv | recall_reachable | arm=D, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.D.test_low_hull.pooled_precision` | 0 | results/b6_rediscovery.csv | precision | arm=D, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.D.test_low_hull.pooled_enrichment` | 0 | results/b6_rediscovery.csv | enrichment | arm=D, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.D.test_low_hull.per_run_hits_mean` | 0 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=D, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dmasked.test_all.pooled_hits` | 78 | results/b6_rediscovery.csv | hits | arm=Dmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dmasked.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dmasked.test_all.pooled_recall` | 0.1022 | results/b6_rediscovery.csv | recall | arm=Dmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dmasked.test_all.pooled_recall_reachable` | 0.5306 | results/b6_rediscovery.csv | recall_reachable | arm=Dmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dmasked.test_all.pooled_precision` | 0.003651 | results/b6_rediscovery.csv | precision | arm=Dmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dmasked.test_all.pooled_enrichment` | 1.527 | results/b6_rediscovery.csv | enrichment | arm=Dmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dmasked.test_all.per_run_hits_mean` | 44 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dmasked, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dmasked.test_wide_gap.pooled_hits` | 57 | results/b6_rediscovery.csv | hits | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dmasked.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dmasked.test_wide_gap.pooled_recall` | 0.3184 | results/b6_rediscovery.csv | recall | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dmasked.test_wide_gap.pooled_recall_reachable` | 0.6786 | results/b6_rediscovery.csv | recall_reachable | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dmasked.test_wide_gap.pooled_precision` | 0.002668 | results/b6_rediscovery.csv | precision | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dmasked.test_wide_gap.pooled_enrichment` | 2.7 | results/b6_rediscovery.csv | enrichment | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dmasked.test_wide_gap.per_run_hits_mean` | 35.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dmasked, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dmasked.test_low_hull.pooled_hits` | 7 | results/b6_rediscovery.csv | hits | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dmasked.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dmasked.test_low_hull.pooled_recall` | 0.07778 | results/b6_rediscovery.csv | recall | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dmasked.test_low_hull.pooled_recall_reachable` | 0.2593 | results/b6_rediscovery.csv | recall_reachable | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dmasked.test_low_hull.pooled_precision` | 0.0003277 | results/b6_rediscovery.csv | precision | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dmasked.test_low_hull.pooled_enrichment` | 0.3807 | results/b6_rediscovery.csv | enrichment | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dmasked.test_low_hull.per_run_hits_mean` | 1.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dmasked, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dshort.test_all.pooled_hits` | 16 | results/b6_rediscovery.csv | hits | arm=Dshort, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshort.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dshort, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshort.test_all.pooled_recall` | 0.02097 | results/b6_rediscovery.csv | recall | arm=Dshort, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshort.test_all.pooled_recall_reachable` | 0.1088 | results/b6_rediscovery.csv | recall_reachable | arm=Dshort, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshort.test_all.pooled_precision` | 0.02488 | results/b6_rediscovery.csv | precision | arm=Dshort, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshort.test_all.pooled_enrichment` | 10.41 | results/b6_rediscovery.csv | enrichment | arm=Dshort, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshort.test_all.per_run_hits_mean` | 5.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshort, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dshort.test_wide_gap.pooled_hits` | 14 | results/b6_rediscovery.csv | hits | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshort.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshort.test_wide_gap.pooled_recall` | 0.07821 | results/b6_rediscovery.csv | recall | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshort.test_wide_gap.pooled_recall_reachable` | 0.1667 | results/b6_rediscovery.csv | recall_reachable | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshort.test_wide_gap.pooled_precision` | 0.02177 | results/b6_rediscovery.csv | precision | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshort.test_wide_gap.pooled_enrichment` | 22.03 | results/b6_rediscovery.csv | enrichment | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshort.test_wide_gap.per_run_hits_mean` | 5 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshort, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dshort.test_low_hull.pooled_hits` | 5 | results/b6_rediscovery.csv | hits | arm=Dshort, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshort.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dshort, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshort.test_low_hull.pooled_recall` | 0.05556 | results/b6_rediscovery.csv | recall | arm=Dshort, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshort.test_low_hull.pooled_recall_reachable` | 0.1852 | results/b6_rediscovery.csv | recall_reachable | arm=Dshort, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshort.test_low_hull.pooled_precision` | 0.007776 | results/b6_rediscovery.csv | precision | arm=Dshort, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshort.test_low_hull.pooled_enrichment` | 9.035 | results/b6_rediscovery.csv | enrichment | arm=Dshort, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshort.test_low_hull.per_run_hits_mean` | 1.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshort, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dshortmasked.test_all.pooled_hits` | 16 | results/b6_rediscovery.csv | hits | arm=Dshortmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortmasked.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortmasked.test_all.pooled_recall` | 0.02097 | results/b6_rediscovery.csv | recall | arm=Dshortmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortmasked.test_all.pooled_recall_reachable` | 0.1088 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortmasked.test_all.pooled_precision` | 0.02353 | results/b6_rediscovery.csv | precision | arm=Dshortmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortmasked.test_all.pooled_enrichment` | 9.842 | results/b6_rediscovery.csv | enrichment | arm=Dshortmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortmasked.test_all.per_run_hits_mean` | 5.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortmasked, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dshortmasked.test_wide_gap.pooled_hits` | 15 | results/b6_rediscovery.csv | hits | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortmasked.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortmasked.test_wide_gap.pooled_recall` | 0.0838 | results/b6_rediscovery.csv | recall | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortmasked.test_wide_gap.pooled_recall_reachable` | 0.1786 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortmasked.test_wide_gap.pooled_precision` | 0.02206 | results/b6_rediscovery.csv | precision | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortmasked.test_wide_gap.pooled_enrichment` | 22.32 | results/b6_rediscovery.csv | enrichment | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortmasked.test_wide_gap.per_run_hits_mean` | 5.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortmasked, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dshortmasked.test_low_hull.pooled_hits` | 5 | results/b6_rediscovery.csv | hits | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortmasked.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortmasked.test_low_hull.pooled_recall` | 0.05556 | results/b6_rediscovery.csv | recall | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortmasked.test_low_hull.pooled_recall_reachable` | 0.1852 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortmasked.test_low_hull.pooled_precision` | 0.007353 | results/b6_rediscovery.csv | precision | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortmasked.test_low_hull.pooled_enrichment` | 8.543 | results/b6_rediscovery.csv | enrichment | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortmasked.test_low_hull.per_run_hits_mean` | 1.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortmasked, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dfull.test_all.pooled_hits` | 41 | results/b6_rediscovery.csv | hits | arm=Dfull, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfull.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dfull, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfull.test_all.pooled_recall` | 0.05374 | results/b6_rediscovery.csv | recall | arm=Dfull, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfull.test_all.pooled_recall_reachable` | 0.2789 | results/b6_rediscovery.csv | recall_reachable | arm=Dfull, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfull.test_all.pooled_precision` | 0.007118 | results/b6_rediscovery.csv | precision | arm=Dfull, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfull.test_all.pooled_enrichment` | 2.977 | results/b6_rediscovery.csv | enrichment | arm=Dfull, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfull.test_all.per_run_hits_mean` | 15.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfull, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dfull.test_wide_gap.pooled_hits` | 34 | results/b6_rediscovery.csv | hits | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfull.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfull.test_wide_gap.pooled_recall` | 0.1899 | results/b6_rediscovery.csv | recall | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfull.test_wide_gap.pooled_recall_reachable` | 0.4048 | results/b6_rediscovery.csv | recall_reachable | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfull.test_wide_gap.pooled_precision` | 0.005903 | results/b6_rediscovery.csv | precision | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfull.test_wide_gap.pooled_enrichment` | 5.973 | results/b6_rediscovery.csv | enrichment | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfull.test_wide_gap.per_run_hits_mean` | 13.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfull, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dfull.test_low_hull.pooled_hits` | 0 | results/b6_rediscovery.csv | hits | arm=Dfull, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfull.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dfull, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfull.test_low_hull.pooled_recall` | 0 | results/b6_rediscovery.csv | recall | arm=Dfull, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfull.test_low_hull.pooled_recall_reachable` | 0 | results/b6_rediscovery.csv | recall_reachable | arm=Dfull, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfull.test_low_hull.pooled_precision` | 0 | results/b6_rediscovery.csv | precision | arm=Dfull, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfull.test_low_hull.pooled_enrichment` | 0 | results/b6_rediscovery.csv | enrichment | arm=Dfull, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfull.test_low_hull.per_run_hits_mean` | 0 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfull, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dfullmasked.test_all.pooled_hits` | 45 | results/b6_rediscovery.csv | hits | arm=Dfullmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfullmasked.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dfullmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfullmasked.test_all.pooled_recall` | 0.05898 | results/b6_rediscovery.csv | recall | arm=Dfullmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfullmasked.test_all.pooled_recall_reachable` | 0.3061 | results/b6_rediscovery.csv | recall_reachable | arm=Dfullmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfullmasked.test_all.pooled_precision` | 0.003933 | results/b6_rediscovery.csv | precision | arm=Dfullmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfullmasked.test_all.pooled_enrichment` | 1.645 | results/b6_rediscovery.csv | enrichment | arm=Dfullmasked, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dfullmasked.test_all.per_run_hits_mean` | 19 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfullmasked, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dfullmasked.test_wide_gap.pooled_hits` | 37 | results/b6_rediscovery.csv | hits | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfullmasked.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfullmasked.test_wide_gap.pooled_recall` | 0.2067 | results/b6_rediscovery.csv | recall | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfullmasked.test_wide_gap.pooled_recall_reachable` | 0.4405 | results/b6_rediscovery.csv | recall_reachable | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfullmasked.test_wide_gap.pooled_precision` | 0.003233 | results/b6_rediscovery.csv | precision | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfullmasked.test_wide_gap.pooled_enrichment` | 3.272 | results/b6_rediscovery.csv | enrichment | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dfullmasked.test_wide_gap.per_run_hits_mean` | 16.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfullmasked, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dfullmasked.test_low_hull.pooled_hits` | 1 | results/b6_rediscovery.csv | hits | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfullmasked.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfullmasked.test_low_hull.pooled_recall` | 0.01111 | results/b6_rediscovery.csv | recall | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfullmasked.test_low_hull.pooled_recall_reachable` | 0.03704 | results/b6_rediscovery.csv | recall_reachable | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfullmasked.test_low_hull.pooled_precision` | 8.739e-05 | results/b6_rediscovery.csv | precision | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfullmasked.test_low_hull.pooled_enrichment` | 0.1015 | results/b6_rediscovery.csv | enrichment | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dfullmasked.test_low_hull.per_run_hits_mean` | 0.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfullmasked, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.C_thr1e-2.test_all.pooled_hits` | 23 | results/b6_rediscovery.csv | hits | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_all.pooled_recall` | 0.03014 | results/b6_rediscovery.csv | recall | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_all.pooled_recall_reachable` | 0.1565 | results/b6_rediscovery.csv | recall_reachable | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_all.pooled_precision` | 0.2706 | results/b6_rediscovery.csv | precision | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_all.pooled_enrichment` | 113.2 | results/b6_rediscovery.csv | enrichment | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_all.per_run_hits_mean` | 23 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C_thr1e-2, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.pooled_hits` | 12 | results/b6_rediscovery.csv | hits | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.pooled_recall` | 0.06704 | results/b6_rediscovery.csv | recall | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.pooled_recall_reachable` | 0.1429 | results/b6_rediscovery.csv | recall_reachable | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.pooled_precision` | 0.1412 | results/b6_rediscovery.csv | precision | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.pooled_enrichment` | 142.9 | results/b6_rediscovery.csv | enrichment | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_wide_gap.per_run_hits_mean` | 12 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C_thr1e-2, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.C_thr1e-2.test_low_hull.pooled_hits` | 12 | results/b6_rediscovery.csv | hits | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_low_hull.pooled_recall` | 0.1333 | results/b6_rediscovery.csv | recall | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_low_hull.pooled_recall_reachable` | 0.4444 | results/b6_rediscovery.csv | recall_reachable | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_low_hull.pooled_precision` | 0.1412 | results/b6_rediscovery.csv | precision | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_low_hull.pooled_enrichment` | 164 | results/b6_rediscovery.csv | enrichment | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-2.test_low_hull.per_run_hits_mean` | 12 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C_thr1e-2, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.C_thr1e-4.test_all.pooled_hits` | 135 | results/b6_rediscovery.csv | hits | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_all.pooled_recall` | 0.1769 | results/b6_rediscovery.csv | recall | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_all.pooled_recall_reachable` | 0.9184 | results/b6_rediscovery.csv | recall_reachable | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_all.pooled_precision` | 0.04777 | results/b6_rediscovery.csv | precision | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_all.pooled_enrichment` | 19.98 | results/b6_rediscovery.csv | enrichment | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_all.per_run_hits_mean` | 128.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C_thr1e-4, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.pooled_hits` | 73 | results/b6_rediscovery.csv | hits | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.pooled_recall` | 0.4078 | results/b6_rediscovery.csv | recall | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.pooled_recall_reachable` | 0.869 | results/b6_rediscovery.csv | recall_reachable | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.pooled_precision` | 0.02583 | results/b6_rediscovery.csv | precision | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.pooled_enrichment` | 26.14 | results/b6_rediscovery.csv | enrichment | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_wide_gap.per_run_hits_mean` | 69 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C_thr1e-4, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.C_thr1e-4.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_low_hull.pooled_precision` | 0.009554 | results/b6_rediscovery.csv | precision | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_low_hull.pooled_enrichment` | 11.1 | results/b6_rediscovery.csv | enrichment | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.C_thr1e-4.test_low_hull.per_run_hits_mean` | 26.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C_thr1e-4, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dseed0.test_all.pooled_hits` | 51 | results/b6_rediscovery.csv | hits | arm=Dseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dseed0.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dseed0.test_all.pooled_recall` | 0.06684 | results/b6_rediscovery.csv | recall | arm=Dseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dseed0.test_all.pooled_recall_reachable` | 0.3469 | results/b6_rediscovery.csv | recall_reachable | arm=Dseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dseed0.test_all.pooled_precision` | 0.006629 | results/b6_rediscovery.csv | precision | arm=Dseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dseed0.test_all.pooled_enrichment` | 2.773 | results/b6_rediscovery.csv | enrichment | arm=Dseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dseed0.test_all.per_run_hits_mean` | 35.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dseed0, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dseed0.test_wide_gap.pooled_hits` | 40 | results/b6_rediscovery.csv | hits | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dseed0.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dseed0.test_wide_gap.pooled_recall` | 0.2235 | results/b6_rediscovery.csv | recall | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dseed0.test_wide_gap.pooled_recall_reachable` | 0.4762 | results/b6_rediscovery.csv | recall_reachable | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dseed0.test_wide_gap.pooled_precision` | 0.0052 | results/b6_rediscovery.csv | precision | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dseed0.test_wide_gap.pooled_enrichment` | 5.262 | results/b6_rediscovery.csv | enrichment | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dseed0.test_wide_gap.per_run_hits_mean` | 29.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dseed0, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dseed0.test_low_hull.pooled_hits` | 0 | results/b6_rediscovery.csv | hits | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dseed0.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dseed0.test_low_hull.pooled_recall` | 0 | results/b6_rediscovery.csv | recall | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dseed0.test_low_hull.pooled_recall_reachable` | 0 | results/b6_rediscovery.csv | recall_reachable | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dseed0.test_low_hull.pooled_precision` | 0 | results/b6_rediscovery.csv | precision | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dseed0.test_low_hull.pooled_enrichment` | 0 | results/b6_rediscovery.csv | enrichment | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dseed0.test_low_hull.per_run_hits_mean` | 0 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dseed0, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top4.rediscovery.Dshortseed0.test_all.pooled_hits` | 6 | results/b6_rediscovery.csv | hits | arm=Dshortseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortseed0.test_all.pooled_reachable_targets` | 147 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortseed0.test_all.pooled_recall` | 0.007864 | results/b6_rediscovery.csv | recall | arm=Dshortseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortseed0.test_all.pooled_recall_reachable` | 0.04082 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortseed0.test_all.pooled_precision` | 0.01508 | results/b6_rediscovery.csv | precision | arm=Dshortseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortseed0.test_all.pooled_enrichment` | 6.306 | results/b6_rediscovery.csv | enrichment | arm=Dshortseed0, top_cations=4, target_set=test_all, run=pooled |
| `top4.rediscovery.Dshortseed0.test_all.per_run_hits_mean` | 4.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortseed0, top_cations=4, target_set=test_all, run=0..4 |
| `top4.rediscovery.Dshortseed0.test_wide_gap.pooled_hits` | 5 | results/b6_rediscovery.csv | hits | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortseed0.test_wide_gap.pooled_reachable_targets` | 84 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortseed0.test_wide_gap.pooled_recall` | 0.02793 | results/b6_rediscovery.csv | recall | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortseed0.test_wide_gap.pooled_recall_reachable` | 0.05952 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortseed0.test_wide_gap.pooled_precision` | 0.01256 | results/b6_rediscovery.csv | precision | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortseed0.test_wide_gap.pooled_enrichment` | 12.71 | results/b6_rediscovery.csv | enrichment | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=pooled |
| `top4.rediscovery.Dshortseed0.test_wide_gap.per_run_hits_mean` | 3.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortseed0, top_cations=4, target_set=test_wide_gap, run=0..4 |
| `top4.rediscovery.Dshortseed0.test_low_hull.pooled_hits` | 2 | results/b6_rediscovery.csv | hits | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortseed0.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortseed0.test_low_hull.pooled_recall` | 0.02222 | results/b6_rediscovery.csv | recall | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortseed0.test_low_hull.pooled_recall_reachable` | 0.07407 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortseed0.test_low_hull.pooled_precision` | 0.005025 | results/b6_rediscovery.csv | precision | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortseed0.test_low_hull.pooled_enrichment` | 5.839 | results/b6_rediscovery.csv | enrichment | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=pooled |
| `top4.rediscovery.Dshortseed0.test_low_hull.per_run_hits_mean` | 1.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortseed0, top_cations=4, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.A.test_all.pooled_hits` | 77 | results/b6_rediscovery.csv | hits | arm=A, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.A.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=A, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.A.test_all.pooled_recall` | 0.1009 | results/b6_rediscovery.csv | recall | arm=A, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.A.test_all.pooled_recall_reachable` | 0.9059 | results/b6_rediscovery.csv | recall_reachable | arm=A, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.A.test_all.pooled_precision` | 0.003022 | results/b6_rediscovery.csv | precision | arm=A, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.A.test_all.pooled_enrichment` | 1 | results/b6_rediscovery.csv | enrichment | arm=A, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.A.test_all.per_run_hits_mean` | 62.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=A, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.A.test_wide_gap.pooled_hits` | 33 | results/b6_rediscovery.csv | hits | arm=A, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.A.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=A, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.A.test_wide_gap.pooled_recall` | 0.1844 | results/b6_rediscovery.csv | recall | arm=A, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.A.test_wide_gap.pooled_recall_reachable` | 0.8684 | results/b6_rediscovery.csv | recall_reachable | arm=A, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.A.test_wide_gap.pooled_precision` | 0.001295 | results/b6_rediscovery.csv | precision | arm=A, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.A.test_wide_gap.pooled_enrichment` | 1 | results/b6_rediscovery.csv | enrichment | arm=A, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.A.test_wide_gap.per_run_hits_mean` | 26.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=A, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.A.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=A, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.A.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=A, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.A.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=A, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.A.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=A, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.A.test_low_hull.pooled_precision` | 0.00106 | results/b6_rediscovery.csv | precision | arm=A, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.A.test_low_hull.pooled_enrichment` | 1 | results/b6_rediscovery.csv | enrichment | arm=A, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.A.test_low_hull.per_run_hits_mean` | 22.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=A, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.B.test_all.pooled_hits` | 82 | results/b6_rediscovery.csv | hits | arm=B, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.B.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=B, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.B.test_all.pooled_recall` | 0.1075 | results/b6_rediscovery.csv | recall | arm=B, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.B.test_all.pooled_recall_reachable` | 0.9647 | results/b6_rediscovery.csv | recall_reachable | arm=B, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.B.test_all.pooled_precision` | 0.005831 | results/b6_rediscovery.csv | precision | arm=B, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.B.test_all.pooled_enrichment` | 1.929 | results/b6_rediscovery.csv | enrichment | arm=B, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.B.test_all.per_run_hits_mean` | 56.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=B, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.B.test_wide_gap.pooled_hits` | 36 | results/b6_rediscovery.csv | hits | arm=B, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.B.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=B, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.B.test_wide_gap.pooled_recall` | 0.2011 | results/b6_rediscovery.csv | recall | arm=B, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.B.test_wide_gap.pooled_recall_reachable` | 0.9474 | results/b6_rediscovery.csv | recall_reachable | arm=B, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.B.test_wide_gap.pooled_precision` | 0.00256 | results/b6_rediscovery.csv | precision | arm=B, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.B.test_wide_gap.pooled_enrichment` | 1.976 | results/b6_rediscovery.csv | enrichment | arm=B, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.B.test_wide_gap.per_run_hits_mean` | 27 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=B, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.B.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=B, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.B.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=B, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.B.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=B, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.B.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=B, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.B.test_low_hull.pooled_precision` | 0.00192 | results/b6_rediscovery.csv | precision | arm=B, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.B.test_low_hull.pooled_enrichment` | 1.812 | results/b6_rediscovery.csv | enrichment | arm=B, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.B.test_low_hull.per_run_hits_mean` | 22 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=B, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.Bgap.test_all.pooled_hits` | 51 | results/b6_rediscovery.csv | hits | arm=Bgap, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Bgap.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=Bgap, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Bgap.test_all.pooled_recall` | 0.06684 | results/b6_rediscovery.csv | recall | arm=Bgap, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Bgap.test_all.pooled_recall_reachable` | 0.6 | results/b6_rediscovery.csv | recall_reachable | arm=Bgap, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Bgap.test_all.pooled_precision` | 0.003803 | results/b6_rediscovery.csv | precision | arm=Bgap, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Bgap.test_all.pooled_enrichment` | 1.258 | results/b6_rediscovery.csv | enrichment | arm=Bgap, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Bgap.test_all.per_run_hits_mean` | 31.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Bgap, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.Bgap.test_wide_gap.pooled_hits` | 31 | results/b6_rediscovery.csv | hits | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Bgap.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Bgap.test_wide_gap.pooled_recall` | 0.1732 | results/b6_rediscovery.csv | recall | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Bgap.test_wide_gap.pooled_recall_reachable` | 0.8158 | results/b6_rediscovery.csv | recall_reachable | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Bgap.test_wide_gap.pooled_precision` | 0.002312 | results/b6_rediscovery.csv | precision | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Bgap.test_wide_gap.pooled_enrichment` | 1.785 | results/b6_rediscovery.csv | enrichment | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Bgap.test_wide_gap.per_run_hits_mean` | 20.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Bgap, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.Bgap.test_low_hull.pooled_hits` | 17 | results/b6_rediscovery.csv | hits | arm=Bgap, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Bgap.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Bgap, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Bgap.test_low_hull.pooled_recall` | 0.1889 | results/b6_rediscovery.csv | recall | arm=Bgap, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Bgap.test_low_hull.pooled_recall_reachable` | 0.6296 | results/b6_rediscovery.csv | recall_reachable | arm=Bgap, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Bgap.test_low_hull.pooled_precision` | 0.001268 | results/b6_rediscovery.csv | precision | arm=Bgap, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Bgap.test_low_hull.pooled_enrichment` | 1.196 | results/b6_rediscovery.csv | enrichment | arm=Bgap, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Bgap.test_low_hull.per_run_hits_mean` | 12.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Bgap, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.R.test_all.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=R, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.R.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=R, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.R.test_all.pooled_recall` | 0.03539 | results/b6_rediscovery.csv | recall | arm=R, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.R.test_all.pooled_recall_reachable` | 0.3176 | results/b6_rediscovery.csv | recall_reachable | arm=R, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.R.test_all.pooled_precision` | 0.002062 | results/b6_rediscovery.csv | precision | arm=R, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.R.test_all.pooled_enrichment` | 0.6822 | results/b6_rediscovery.csv | enrichment | arm=R, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.R.test_all.per_run_hits_mean` | 20.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=R, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.R.test_wide_gap.pooled_hits` | 20 | results/b6_rediscovery.csv | hits | arm=R, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.R.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=R, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.R.test_wide_gap.pooled_recall` | 0.1117 | results/b6_rediscovery.csv | recall | arm=R, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.R.test_wide_gap.pooled_recall_reachable` | 0.5263 | results/b6_rediscovery.csv | recall_reachable | arm=R, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.R.test_wide_gap.pooled_precision` | 0.001527 | results/b6_rediscovery.csv | precision | arm=R, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.R.test_wide_gap.pooled_enrichment` | 1.179 | results/b6_rediscovery.csv | enrichment | arm=R, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.R.test_wide_gap.per_run_hits_mean` | 14.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=R, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.R.test_low_hull.pooled_hits` | 10 | results/b6_rediscovery.csv | hits | arm=R, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.R.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=R, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.R.test_low_hull.pooled_recall` | 0.1111 | results/b6_rediscovery.csv | recall | arm=R, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.R.test_low_hull.pooled_recall_reachable` | 0.3704 | results/b6_rediscovery.csv | recall_reachable | arm=R, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.R.test_low_hull.pooled_precision` | 0.0007636 | results/b6_rediscovery.csv | precision | arm=R, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.R.test_low_hull.pooled_enrichment` | 0.7205 | results/b6_rediscovery.csv | enrichment | arm=R, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.R.test_low_hull.per_run_hits_mean` | 9.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=R, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.C.test_all.pooled_hits` | 82 | results/b6_rediscovery.csv | hits | arm=C, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.C.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=C, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.C.test_all.pooled_recall` | 0.1075 | results/b6_rediscovery.csv | recall | arm=C, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.C.test_all.pooled_recall_reachable` | 0.9647 | results/b6_rediscovery.csv | recall_reachable | arm=C, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.C.test_all.pooled_precision` | 0.2 | results/b6_rediscovery.csv | precision | arm=C, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.C.test_all.pooled_enrichment` | 66.17 | results/b6_rediscovery.csv | enrichment | arm=C, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.C.test_all.per_run_hits_mean` | 80.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.C.test_wide_gap.pooled_hits` | 36 | results/b6_rediscovery.csv | hits | arm=C, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.C.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=C, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.C.test_wide_gap.pooled_recall` | 0.2011 | results/b6_rediscovery.csv | recall | arm=C, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.C.test_wide_gap.pooled_recall_reachable` | 0.9474 | results/b6_rediscovery.csv | recall_reachable | arm=C, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.C.test_wide_gap.pooled_precision` | 0.0878 | results/b6_rediscovery.csv | precision | arm=C, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.C.test_wide_gap.pooled_enrichment` | 67.79 | results/b6_rediscovery.csv | enrichment | arm=C, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.C.test_wide_gap.per_run_hits_mean` | 34.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.C.test_low_hull.pooled_hits` | 27 | results/b6_rediscovery.csv | hits | arm=C, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.C.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=C, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.C.test_low_hull.pooled_recall` | 0.3 | results/b6_rediscovery.csv | recall | arm=C, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.C.test_low_hull.pooled_recall_reachable` | 1 | results/b6_rediscovery.csv | recall_reachable | arm=C, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.C.test_low_hull.pooled_precision` | 0.06585 | results/b6_rediscovery.csv | precision | arm=C, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.C.test_low_hull.pooled_enrichment` | 62.14 | results/b6_rediscovery.csv | enrichment | arm=C, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.C.test_low_hull.per_run_hits_mean` | 25.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=C, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.D.test_all.pooled_hits` | 12 | results/b6_rediscovery.csv | hits | arm=D, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.D.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=D, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.D.test_all.pooled_recall` | 0.01573 | results/b6_rediscovery.csv | recall | arm=D, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.D.test_all.pooled_recall_reachable` | 0.1412 | results/b6_rediscovery.csv | recall_reachable | arm=D, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.D.test_all.pooled_precision` | 0.001929 | results/b6_rediscovery.csv | precision | arm=D, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.D.test_all.pooled_enrichment` | 0.6383 | results/b6_rediscovery.csv | enrichment | arm=D, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.D.test_all.per_run_hits_mean` | 10.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=D, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.D.test_wide_gap.pooled_hits` | 9 | results/b6_rediscovery.csv | hits | arm=D, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.D.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=D, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.D.test_wide_gap.pooled_recall` | 0.05028 | results/b6_rediscovery.csv | recall | arm=D, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.D.test_wide_gap.pooled_recall_reachable` | 0.2368 | results/b6_rediscovery.csv | recall_reachable | arm=D, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.D.test_wide_gap.pooled_precision` | 0.001447 | results/b6_rediscovery.csv | precision | arm=D, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.D.test_wide_gap.pooled_enrichment` | 1.117 | results/b6_rediscovery.csv | enrichment | arm=D, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.D.test_wide_gap.per_run_hits_mean` | 8.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=D, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.D.test_low_hull.pooled_hits` | 0 | results/b6_rediscovery.csv | hits | arm=D, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.D.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=D, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.D.test_low_hull.pooled_recall` | 0 | results/b6_rediscovery.csv | recall | arm=D, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.D.test_low_hull.pooled_recall_reachable` | 0 | results/b6_rediscovery.csv | recall_reachable | arm=D, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.D.test_low_hull.pooled_precision` | 0 | results/b6_rediscovery.csv | precision | arm=D, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.D.test_low_hull.pooled_enrichment` | 0 | results/b6_rediscovery.csv | enrichment | arm=D, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.D.test_low_hull.per_run_hits_mean` | 0 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=D, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.Dmasked.test_all.pooled_hits` | 30 | results/b6_rediscovery.csv | hits | arm=Dmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dmasked.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=Dmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dmasked.test_all.pooled_recall` | 0.03932 | results/b6_rediscovery.csv | recall | arm=Dmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dmasked.test_all.pooled_recall_reachable` | 0.3529 | results/b6_rediscovery.csv | recall_reachable | arm=Dmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dmasked.test_all.pooled_precision` | 0.002626 | results/b6_rediscovery.csv | precision | arm=Dmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dmasked.test_all.pooled_enrichment` | 0.869 | results/b6_rediscovery.csv | enrichment | arm=Dmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dmasked.test_all.per_run_hits_mean` | 15.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dmasked, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.Dmasked.test_wide_gap.pooled_hits` | 17 | results/b6_rediscovery.csv | hits | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dmasked.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dmasked.test_wide_gap.pooled_recall` | 0.09497 | results/b6_rediscovery.csv | recall | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dmasked.test_wide_gap.pooled_recall_reachable` | 0.4474 | results/b6_rediscovery.csv | recall_reachable | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dmasked.test_wide_gap.pooled_precision` | 0.001488 | results/b6_rediscovery.csv | precision | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dmasked.test_wide_gap.pooled_enrichment` | 1.149 | results/b6_rediscovery.csv | enrichment | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dmasked.test_wide_gap.per_run_hits_mean` | 10.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dmasked, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.Dmasked.test_low_hull.pooled_hits` | 7 | results/b6_rediscovery.csv | hits | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dmasked.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dmasked.test_low_hull.pooled_recall` | 0.07778 | results/b6_rediscovery.csv | recall | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dmasked.test_low_hull.pooled_recall_reachable` | 0.2593 | results/b6_rediscovery.csv | recall_reachable | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dmasked.test_low_hull.pooled_precision` | 0.0006128 | results/b6_rediscovery.csv | precision | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dmasked.test_low_hull.pooled_enrichment` | 0.5782 | results/b6_rediscovery.csv | enrichment | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dmasked.test_low_hull.per_run_hits_mean` | 1.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dmasked, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.Dshort.test_all.pooled_hits` | 11 | results/b6_rediscovery.csv | hits | arm=Dshort, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshort.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=Dshort, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshort.test_all.pooled_recall` | 0.01442 | results/b6_rediscovery.csv | recall | arm=Dshort, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshort.test_all.pooled_recall_reachable` | 0.1294 | results/b6_rediscovery.csv | recall_reachable | arm=Dshort, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshort.test_all.pooled_precision` | 0.02472 | results/b6_rediscovery.csv | precision | arm=Dshort, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshort.test_all.pooled_enrichment` | 8.179 | results/b6_rediscovery.csv | enrichment | arm=Dshort, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshort.test_all.per_run_hits_mean` | 3.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshort, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.Dshort.test_wide_gap.pooled_hits` | 10 | results/b6_rediscovery.csv | hits | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshort.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshort.test_wide_gap.pooled_recall` | 0.05587 | results/b6_rediscovery.csv | recall | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshort.test_wide_gap.pooled_recall_reachable` | 0.2632 | results/b6_rediscovery.csv | recall_reachable | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshort.test_wide_gap.pooled_precision` | 0.02247 | results/b6_rediscovery.csv | precision | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshort.test_wide_gap.pooled_enrichment` | 17.35 | results/b6_rediscovery.csv | enrichment | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshort.test_wide_gap.per_run_hits_mean` | 3.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshort, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.Dshort.test_low_hull.pooled_hits` | 5 | results/b6_rediscovery.csv | hits | arm=Dshort, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshort.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dshort, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshort.test_low_hull.pooled_recall` | 0.05556 | results/b6_rediscovery.csv | recall | arm=Dshort, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshort.test_low_hull.pooled_recall_reachable` | 0.1852 | results/b6_rediscovery.csv | recall_reachable | arm=Dshort, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshort.test_low_hull.pooled_precision` | 0.01124 | results/b6_rediscovery.csv | precision | arm=Dshort, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshort.test_low_hull.pooled_enrichment` | 10.6 | results/b6_rediscovery.csv | enrichment | arm=Dshort, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshort.test_low_hull.per_run_hits_mean` | 1.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshort, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.Dshortmasked.test_all.pooled_hits` | 11 | results/b6_rediscovery.csv | hits | arm=Dshortmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshortmasked.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshortmasked.test_all.pooled_recall` | 0.01442 | results/b6_rediscovery.csv | recall | arm=Dshortmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshortmasked.test_all.pooled_recall_reachable` | 0.1294 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshortmasked.test_all.pooled_precision` | 0.02418 | results/b6_rediscovery.csv | precision | arm=Dshortmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshortmasked.test_all.pooled_enrichment` | 7.999 | results/b6_rediscovery.csv | enrichment | arm=Dshortmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dshortmasked.test_all.per_run_hits_mean` | 3.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortmasked, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.Dshortmasked.test_wide_gap.pooled_hits` | 10 | results/b6_rediscovery.csv | hits | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshortmasked.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshortmasked.test_wide_gap.pooled_recall` | 0.05587 | results/b6_rediscovery.csv | recall | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshortmasked.test_wide_gap.pooled_recall_reachable` | 0.2632 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshortmasked.test_wide_gap.pooled_precision` | 0.02198 | results/b6_rediscovery.csv | precision | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshortmasked.test_wide_gap.pooled_enrichment` | 16.97 | results/b6_rediscovery.csv | enrichment | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dshortmasked.test_wide_gap.per_run_hits_mean` | 3.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortmasked, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.Dshortmasked.test_low_hull.pooled_hits` | 5 | results/b6_rediscovery.csv | hits | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshortmasked.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshortmasked.test_low_hull.pooled_recall` | 0.05556 | results/b6_rediscovery.csv | recall | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshortmasked.test_low_hull.pooled_recall_reachable` | 0.1852 | results/b6_rediscovery.csv | recall_reachable | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshortmasked.test_low_hull.pooled_precision` | 0.01099 | results/b6_rediscovery.csv | precision | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshortmasked.test_low_hull.pooled_enrichment` | 10.37 | results/b6_rediscovery.csv | enrichment | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dshortmasked.test_low_hull.per_run_hits_mean` | 1.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dshortmasked, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.Dfull.test_all.pooled_hits` | 11 | results/b6_rediscovery.csv | hits | arm=Dfull, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfull.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=Dfull, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfull.test_all.pooled_recall` | 0.01442 | results/b6_rediscovery.csv | recall | arm=Dfull, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfull.test_all.pooled_recall_reachable` | 0.1294 | results/b6_rediscovery.csv | recall_reachable | arm=Dfull, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfull.test_all.pooled_precision` | 0.003062 | results/b6_rediscovery.csv | precision | arm=Dfull, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfull.test_all.pooled_enrichment` | 1.013 | results/b6_rediscovery.csv | enrichment | arm=Dfull, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfull.test_all.per_run_hits_mean` | 8.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfull, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.Dfull.test_wide_gap.pooled_hits` | 8 | results/b6_rediscovery.csv | hits | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfull.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfull.test_wide_gap.pooled_recall` | 0.04469 | results/b6_rediscovery.csv | recall | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfull.test_wide_gap.pooled_recall_reachable` | 0.2105 | results/b6_rediscovery.csv | recall_reachable | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfull.test_wide_gap.pooled_precision` | 0.002227 | results/b6_rediscovery.csv | precision | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfull.test_wide_gap.pooled_enrichment` | 1.719 | results/b6_rediscovery.csv | enrichment | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfull.test_wide_gap.per_run_hits_mean` | 6.8 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfull, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.Dfull.test_low_hull.pooled_hits` | 0 | results/b6_rediscovery.csv | hits | arm=Dfull, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfull.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dfull, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfull.test_low_hull.pooled_recall` | 0 | results/b6_rediscovery.csv | recall | arm=Dfull, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfull.test_low_hull.pooled_recall_reachable` | 0 | results/b6_rediscovery.csv | recall_reachable | arm=Dfull, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfull.test_low_hull.pooled_precision` | 0 | results/b6_rediscovery.csv | precision | arm=Dfull, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfull.test_low_hull.pooled_enrichment` | 0 | results/b6_rediscovery.csv | enrichment | arm=Dfull, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfull.test_low_hull.per_run_hits_mean` | 0 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfull, top_cations=3, target_set=test_low_hull, run=0..4 |
| `top3.rediscovery.Dfullmasked.test_all.pooled_hits` | 12 | results/b6_rediscovery.csv | hits | arm=Dfullmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfullmasked.test_all.pooled_reachable_targets` | 85 | results/b6_rediscovery.csv | reachable_targets | arm=Dfullmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfullmasked.test_all.pooled_recall` | 0.01573 | results/b6_rediscovery.csv | recall | arm=Dfullmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfullmasked.test_all.pooled_recall_reachable` | 0.1412 | results/b6_rediscovery.csv | recall_reachable | arm=Dfullmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfullmasked.test_all.pooled_precision` | 0.001915 | results/b6_rediscovery.csv | precision | arm=Dfullmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfullmasked.test_all.pooled_enrichment` | 0.6337 | results/b6_rediscovery.csv | enrichment | arm=Dfullmasked, top_cations=3, target_set=test_all, run=pooled |
| `top3.rediscovery.Dfullmasked.test_all.per_run_hits_mean` | 9.4 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfullmasked, top_cations=3, target_set=test_all, run=0..4 |
| `top3.rediscovery.Dfullmasked.test_wide_gap.pooled_hits` | 9 | results/b6_rediscovery.csv | hits | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfullmasked.test_wide_gap.pooled_reachable_targets` | 38 | results/b6_rediscovery.csv | reachable_targets | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfullmasked.test_wide_gap.pooled_recall` | 0.05028 | results/b6_rediscovery.csv | recall | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfullmasked.test_wide_gap.pooled_recall_reachable` | 0.2368 | results/b6_rediscovery.csv | recall_reachable | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfullmasked.test_wide_gap.pooled_precision` | 0.001437 | results/b6_rediscovery.csv | precision | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfullmasked.test_wide_gap.pooled_enrichment` | 1.109 | results/b6_rediscovery.csv | enrichment | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=pooled |
| `top3.rediscovery.Dfullmasked.test_wide_gap.per_run_hits_mean` | 7.6 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfullmasked, top_cations=3, target_set=test_wide_gap, run=0..4 |
| `top3.rediscovery.Dfullmasked.test_low_hull.pooled_hits` | 1 | results/b6_rediscovery.csv | hits | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfullmasked.test_low_hull.pooled_reachable_targets` | 27 | results/b6_rediscovery.csv | reachable_targets | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfullmasked.test_low_hull.pooled_recall` | 0.01111 | results/b6_rediscovery.csv | recall | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfullmasked.test_low_hull.pooled_recall_reachable` | 0.03704 | results/b6_rediscovery.csv | recall_reachable | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfullmasked.test_low_hull.pooled_precision` | 0.0001596 | results/b6_rediscovery.csv | precision | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfullmasked.test_low_hull.pooled_enrichment` | 0.1506 | results/b6_rediscovery.csv | enrichment | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=pooled |
| `top3.rediscovery.Dfullmasked.test_low_hull.per_run_hits_mean` | 0.2 | results/b6_rediscovery.csv | hits (mean over runs 0-4) | arm=Dfullmasked, top_cations=3, target_set=test_low_hull, run=0..4 |
| `conditioning.D.mean_u_g_dev_rows.spearman_seed_level` | 0.8537 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.ci_lo` | 0.7474 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.ci_hi` | 0.9765 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.spearman_request_means` | 0.9909 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.value_at_req_0` | 0.582 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.value_at_req_1` | 0.915 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.Bgap_mean` | 0.6267 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_dev_rows.B_mean` | 0.4402 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=mean_u_g_dev_rows |
| `conditioning.D.mean_u_g_test_rows.spearman_seed_level` | 0.7157 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.ci_lo` | 0.5397 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.ci_hi` | 0.9079 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.spearman_request_means` | 0.9273 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.value_at_req_0` | 0.4174 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.value_at_req_1` | 0.8876 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.Bgap_mean` | 0.7459 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_test_rows.B_mean` | 0.5958 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=mean_u_g_test_rows |
| `conditioning.D.mean_u_g_dev_distinct.spearman_seed_level` | 0.8667 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.ci_lo` | 0.7652 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.ci_hi` | 0.983 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.spearman_request_means` | 0.9909 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.value_at_req_0` | 0.582 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.value_at_req_1` | 0.8777 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.Bgap_mean` | 0.6154 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_dev_distinct.B_mean` | 0.4081 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=mean_u_g_dev_distinct |
| `conditioning.D.mean_u_g_test_distinct.spearman_seed_level` | 0.6502 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.ci_lo` | 0.424 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.ci_hi` | 0.8751 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.spearman_request_means` | 0.9273 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.value_at_req_0` | 0.4174 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.value_at_req_1` | 0.8499 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.Bgap_mean` | 0.6951 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.mean_u_g_test_distinct.B_mean` | 0.4718 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=mean_u_g_test_distinct |
| `conditioning.D.widegap_hits.spearman_seed_level` | 0.889 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.ci_lo` | 0.8687 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.ci_hi` | 0.9081 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.spearman_request_means` | 0.9157 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.value_at_req_0` | 0.2 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.value_at_req_1` | 14.2 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.Bgap_mean` | 14.4 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hits.B_mean` | 12.8 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=widegap_hits |
| `conditioning.D.widegap_hit_rate_per_valid.spearman_seed_level` | 0.8913 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.ci_lo` | 0.8339 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.ci_hi` | 0.948 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.spearman_request_means` | 0.9273 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.value_at_req_0` | 0.001527 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.value_at_req_1` | 0.03394 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.Bgap_mean` | 0.0128 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.widegap_hit_rate_per_valid.B_mean` | 0.01334 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=widegap_hit_rate_per_valid |
| `conditioning.D.hfzral_share.spearman_seed_level` | 0.9565 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.ci_lo` | 0.9437 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.ci_hi` | 0.9845 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.spearman_request_means` | 1 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.value_at_req_0` | 0.2483 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.value_at_req_1` | 0.6149 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.Bgap_mean` | 0.4802 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=hfzral_share |
| `conditioning.D.hfzral_share.B_mean` | 0.2754 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=hfzral_share |
| `conditioning.D.share_4_cations.spearman_seed_level` | 0.6512 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.ci_lo` | 0.5535 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.ci_hi` | 0.7275 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.spearman_request_means` | 0.6909 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.value_at_req_0` | 0.9317 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.value_at_req_1` | 0.9884 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.Bgap_mean` | 0.514 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=share_4_cations |
| `conditioning.D.share_4_cations.B_mean` | 0.2926 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=share_4_cations |
| `conditioning.D.validity.spearman_seed_level` | 0.9457 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=validity |
| `conditioning.D.validity.ci_lo` | 0.9203 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=validity |
| `conditioning.D.validity.ci_hi` | 0.9838 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=validity |
| `conditioning.D.validity.spearman_request_means` | 1 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=validity |
| `conditioning.D.validity.value_at_req_0` | 0.061 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=validity |
| `conditioning.D.validity.value_at_req_1` | 0.4088 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=validity |
| `conditioning.D.validity.Bgap_mean` | 0.5706 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=validity |
| `conditioning.D.validity.B_mean` | 0.608 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=validity |
| `conditioning.D.distinct_valid.spearman_seed_level` | 0.8767 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.ci_lo` | 0.8454 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.ci_hi` | 0.9471 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.spearman_request_means` | 0.9727 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.value_at_req_0` | 239.2 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.value_at_req_1` | 841 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.Bgap_mean` | 1869 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=distinct_valid |
| `conditioning.D.distinct_valid.B_mean` | 1665 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=distinct_valid |
| `conditioning.D.selectivity.spearman_seed_level` | 0.92 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=selectivity |
| `conditioning.D.selectivity.ci_lo` | 0.8792 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=selectivity |
| `conditioning.D.selectivity.ci_hi` | 0.976 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=selectivity |
| `conditioning.D.selectivity.spearman_request_means` | 1 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=selectivity |
| `conditioning.D.selectivity.value_at_req_0` | 0.2219 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=selectivity |
| `conditioning.D.selectivity.value_at_req_1` | 0.7585 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=selectivity |
| `conditioning.D.selectivity.Bgap_mean` | 0.5612 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=selectivity |
| `conditioning.D.selectivity.B_mean` | 0.4116 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=selectivity |
| `conditioning.D.yield.spearman_seed_level` | 0.9633 | results/b6_conditioning_tests.csv | spearman_seed_level | arm=D, response=yield |
| `conditioning.D.yield.ci_lo` | 0.9451 | results/b6_conditioning_tests.csv | ci_lo | arm=D, response=yield |
| `conditioning.D.yield.ci_hi` | 0.991 | results/b6_conditioning_tests.csv | ci_hi | arm=D, response=yield |
| `conditioning.D.yield.spearman_request_means` | 1 | results/b6_conditioning_tests.csv | spearman_request_means | arm=D, response=yield |
| `conditioning.D.yield.value_at_req_0` | 43.6 | results/b6_conditioning_tests.csv | value_at_req_0 | arm=D, response=yield |
| `conditioning.D.yield.value_at_req_1` | 540 | results/b6_conditioning_tests.csv | value_at_req_1 | arm=D, response=yield |
| `conditioning.D.yield.Bgap_mean` | 998.2 | results/b6_conditioning_tests.csv | Bgap_mean | arm=D, response=yield |
| `conditioning.D.yield.B_mean` | 633.4 | results/b6_conditioning_tests.csv | B_mean | arm=D, response=yield |
| `top4.saturation.A.yield.cum_after_runs0_4` | 5054 | results/b6_saturation.csv | cum_after_runs0_4 | arm=A, top_cations=4, metric=yield |
| `top4.saturation.A.yield.new_in_run4` | 813 | results/b6_saturation.csv | new_in_run4 | arm=A, top_cations=4, metric=yield |
| `top4.saturation.A.yield.share_of_run4_new` | 0.5519 | results/b6_saturation.csv | share_of_run4_new | arm=A, top_cations=4, metric=yield |
| `top4.saturation.A.yield.growth_1_to_5_runs` | 3.417 | results/b6_saturation.csv | growth_1_to_5_runs | arm=A, top_cations=4, metric=yield |
| `top4.saturation.A.distinct_valid.cum_after_runs0_4` | 31663 | results/b6_saturation.csv | cum_after_runs0_4 | arm=A, top_cations=4, metric=distinct_valid |
| `top4.saturation.A.distinct_valid.new_in_run4` | 5487 | results/b6_saturation.csv | new_in_run4 | arm=A, top_cations=4, metric=distinct_valid |
| `top4.saturation.A.distinct_valid.share_of_run4_new` | 0.6803 | results/b6_saturation.csv | share_of_run4_new | arm=A, top_cations=4, metric=distinct_valid |
| `top4.saturation.A.distinct_valid.growth_1_to_5_runs` | 3.922 | results/b6_saturation.csv | growth_1_to_5_runs | arm=A, top_cations=4, metric=distinct_valid |
| `top4.saturation.B.yield.cum_after_runs0_4` | 6414 | results/b6_saturation.csv | cum_after_runs0_4 | arm=B, top_cations=4, metric=yield |
| `top4.saturation.B.yield.new_in_run4` | 1001 | results/b6_saturation.csv | new_in_run4 | arm=B, top_cations=4, metric=yield |
| `top4.saturation.B.yield.share_of_run4_new` | 0.5263 | results/b6_saturation.csv | share_of_run4_new | arm=B, top_cations=4, metric=yield |
| `top4.saturation.B.yield.growth_1_to_5_runs` | 3.267 | results/b6_saturation.csv | growth_1_to_5_runs | arm=B, top_cations=4, metric=yield |
| `top4.saturation.B.distinct_valid.cum_after_runs0_4` | 20097 | results/b6_saturation.csv | cum_after_runs0_4 | arm=B, top_cations=4, metric=distinct_valid |
| `top4.saturation.B.distinct_valid.new_in_run4` | 3298 | results/b6_saturation.csv | new_in_run4 | arm=B, top_cations=4, metric=distinct_valid |
| `top4.saturation.B.distinct_valid.share_of_run4_new` | 0.5823 | results/b6_saturation.csv | share_of_run4_new | arm=B, top_cations=4, metric=distinct_valid |
| `top4.saturation.B.distinct_valid.growth_1_to_5_runs` | 3.488 | results/b6_saturation.csv | growth_1_to_5_runs | arm=B, top_cations=4, metric=distinct_valid |
| `top4.saturation.Bgap.yield.cum_after_runs0_4` | 12174 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Bgap, top_cations=4, metric=yield |
| `top4.saturation.Bgap.yield.new_in_run4` | 1620 | results/b6_saturation.csv | new_in_run4 | arm=Bgap, top_cations=4, metric=yield |
| `top4.saturation.Bgap.yield.share_of_run4_new` | 0.4287 | results/b6_saturation.csv | share_of_run4_new | arm=Bgap, top_cations=4, metric=yield |
| `top4.saturation.Bgap.yield.growth_1_to_5_runs` | 3.251 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Bgap, top_cations=4, metric=yield |
| `top4.saturation.Bgap.distinct_valid.cum_after_runs0_4` | 26667 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Bgap, top_cations=4, metric=distinct_valid |
| `top4.saturation.Bgap.distinct_valid.new_in_run4` | 4004 | results/b6_saturation.csv | new_in_run4 | arm=Bgap, top_cations=4, metric=distinct_valid |
| `top4.saturation.Bgap.distinct_valid.share_of_run4_new` | 0.5301 | results/b6_saturation.csv | share_of_run4_new | arm=Bgap, top_cations=4, metric=distinct_valid |
| `top4.saturation.Bgap.distinct_valid.growth_1_to_5_runs` | 3.588 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Bgap, top_cations=4, metric=distinct_valid |
| `top4.saturation.R.yield.cum_after_runs0_4` | 12981 | results/b6_saturation.csv | cum_after_runs0_4 | arm=R, top_cations=4, metric=yield |
| `top4.saturation.R.yield.new_in_run4` | 1976 | results/b6_saturation.csv | new_in_run4 | arm=R, top_cations=4, metric=yield |
| `top4.saturation.R.yield.share_of_run4_new` | 0.5377 | results/b6_saturation.csv | share_of_run4_new | arm=R, top_cations=4, metric=yield |
| `top4.saturation.R.yield.growth_1_to_5_runs` | 3.655 | results/b6_saturation.csv | growth_1_to_5_runs | arm=R, top_cations=4, metric=yield |
| `top4.saturation.R.distinct_valid.cum_after_runs0_4` | 20193 | results/b6_saturation.csv | cum_after_runs0_4 | arm=R, top_cations=4, metric=distinct_valid |
| `top4.saturation.R.distinct_valid.new_in_run4` | 3111 | results/b6_saturation.csv | new_in_run4 | arm=R, top_cations=4, metric=distinct_valid |
| `top4.saturation.R.distinct_valid.share_of_run4_new` | 0.5626 | results/b6_saturation.csv | share_of_run4_new | arm=R, top_cations=4, metric=distinct_valid |
| `top4.saturation.R.distinct_valid.growth_1_to_5_runs` | 3.717 | results/b6_saturation.csv | growth_1_to_5_runs | arm=R, top_cations=4, metric=distinct_valid |
| `top4.saturation.C.yield.cum_after_runs0_4` | 171 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C, top_cations=4, metric=yield |
| `top4.saturation.C.yield.new_in_run4` | 1 | results/b6_saturation.csv | new_in_run4 | arm=C, top_cations=4, metric=yield |
| `top4.saturation.C.yield.share_of_run4_new` | 0.006711 | results/b6_saturation.csv | share_of_run4_new | arm=C, top_cations=4, metric=yield |
| `top4.saturation.C.yield.growth_1_to_5_runs` | 1.204 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C, top_cations=4, metric=yield |
| `top4.saturation.C.distinct_valid.cum_after_runs0_4` | 778 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C, top_cations=4, metric=distinct_valid |
| `top4.saturation.C.distinct_valid.new_in_run4` | 4 | results/b6_saturation.csv | new_in_run4 | arm=C, top_cations=4, metric=distinct_valid |
| `top4.saturation.C.distinct_valid.share_of_run4_new` | 0.005698 | results/b6_saturation.csv | share_of_run4_new | arm=C, top_cations=4, metric=distinct_valid |
| `top4.saturation.C.distinct_valid.growth_1_to_5_runs` | 1.094 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C, top_cations=4, metric=distinct_valid |
| `top4.saturation.D.yield.cum_after_runs0_4` | 4415 | results/b6_saturation.csv | cum_after_runs0_4 | arm=D, top_cations=4, metric=yield |
| `top4.saturation.D.yield.new_in_run4` | 547 | results/b6_saturation.csv | new_in_run4 | arm=D, top_cations=4, metric=yield |
| `top4.saturation.D.yield.share_of_run4_new` | 0.3557 | results/b6_saturation.csv | share_of_run4_new | arm=D, top_cations=4, metric=yield |
| `top4.saturation.D.yield.growth_1_to_5_runs` | 3.337 | results/b6_saturation.csv | growth_1_to_5_runs | arm=D, top_cations=4, metric=yield |
| `top4.saturation.D.distinct_valid.cum_after_runs0_4` | 9163 | results/b6_saturation.csv | cum_after_runs0_4 | arm=D, top_cations=4, metric=distinct_valid |
| `top4.saturation.D.distinct_valid.new_in_run4` | 1140 | results/b6_saturation.csv | new_in_run4 | arm=D, top_cations=4, metric=distinct_valid |
| `top4.saturation.D.distinct_valid.share_of_run4_new` | 0.4308 | results/b6_saturation.csv | share_of_run4_new | arm=D, top_cations=4, metric=distinct_valid |
| `top4.saturation.D.distinct_valid.growth_1_to_5_runs` | 3.195 | results/b6_saturation.csv | growth_1_to_5_runs | arm=D, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dmasked.yield.cum_after_runs0_4` | 8481 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dmasked, top_cations=4, metric=yield |
| `top4.saturation.Dmasked.yield.new_in_run4` | 1108 | results/b6_saturation.csv | new_in_run4 | arm=Dmasked, top_cations=4, metric=yield |
| `top4.saturation.Dmasked.yield.share_of_run4_new` | 0.3877 | results/b6_saturation.csv | share_of_run4_new | arm=Dmasked, top_cations=4, metric=yield |
| `top4.saturation.Dmasked.yield.growth_1_to_5_runs` | 3.205 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dmasked, top_cations=4, metric=yield |
| `top4.saturation.Dmasked.distinct_valid.cum_after_runs0_4` | 21715 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dmasked.distinct_valid.new_in_run4` | 3339 | results/b6_saturation.csv | new_in_run4 | arm=Dmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dmasked.distinct_valid.share_of_run4_new` | 0.5597 | results/b6_saturation.csv | share_of_run4_new | arm=Dmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dmasked.distinct_valid.growth_1_to_5_runs` | 3.249 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshort.yield.cum_after_runs0_4` | 507 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshort, top_cations=4, metric=yield |
| `top4.saturation.Dshort.yield.new_in_run4` | 36 | results/b6_saturation.csv | new_in_run4 | arm=Dshort, top_cations=4, metric=yield |
| `top4.saturation.Dshort.yield.share_of_run4_new` | 0.1946 | results/b6_saturation.csv | share_of_run4_new | arm=Dshort, top_cations=4, metric=yield |
| `top4.saturation.Dshort.yield.growth_1_to_5_runs` | 2.627 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshort, top_cations=4, metric=yield |
| `top4.saturation.Dshort.distinct_valid.cum_after_runs0_4` | 684 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshort, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshort.distinct_valid.new_in_run4` | 50 | results/b6_saturation.csv | new_in_run4 | arm=Dshort, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshort.distinct_valid.share_of_run4_new` | 0.2033 | results/b6_saturation.csv | share_of_run4_new | arm=Dshort, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshort.distinct_valid.growth_1_to_5_runs` | 2.426 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshort, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortmasked.yield.cum_after_runs0_4` | 541 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshortmasked, top_cations=4, metric=yield |
| `top4.saturation.Dshortmasked.yield.new_in_run4` | 41 | results/b6_saturation.csv | new_in_run4 | arm=Dshortmasked, top_cations=4, metric=yield |
| `top4.saturation.Dshortmasked.yield.share_of_run4_new` | 0.2103 | results/b6_saturation.csv | share_of_run4_new | arm=Dshortmasked, top_cations=4, metric=yield |
| `top4.saturation.Dshortmasked.yield.growth_1_to_5_runs` | 2.692 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshortmasked, top_cations=4, metric=yield |
| `top4.saturation.Dshortmasked.distinct_valid.cum_after_runs0_4` | 724 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshortmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortmasked.distinct_valid.new_in_run4` | 59 | results/b6_saturation.csv | new_in_run4 | arm=Dshortmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortmasked.distinct_valid.share_of_run4_new` | 0.2296 | results/b6_saturation.csv | share_of_run4_new | arm=Dshortmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortmasked.distinct_valid.growth_1_to_5_runs` | 2.523 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshortmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfull.yield.cum_after_runs0_4` | 3627 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfull, top_cations=4, metric=yield |
| `top4.saturation.Dfull.yield.new_in_run4` | 401 | results/b6_saturation.csv | new_in_run4 | arm=Dfull, top_cations=4, metric=yield |
| `top4.saturation.Dfull.yield.share_of_run4_new` | 0.4109 | results/b6_saturation.csv | share_of_run4_new | arm=Dfull, top_cations=4, metric=yield |
| `top4.saturation.Dfull.yield.growth_1_to_5_runs` | 2.567 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfull, top_cations=4, metric=yield |
| `top4.saturation.Dfull.distinct_valid.cum_after_runs0_4` | 5950 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfull, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfull.distinct_valid.new_in_run4` | 589 | results/b6_saturation.csv | new_in_run4 | arm=Dfull, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfull.distinct_valid.share_of_run4_new` | 0.4076 | results/b6_saturation.csv | share_of_run4_new | arm=Dfull, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfull.distinct_valid.growth_1_to_5_runs` | 2.627 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfull, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfullmasked.yield.cum_after_runs0_4` | 5970 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfullmasked, top_cations=4, metric=yield |
| `top4.saturation.Dfullmasked.yield.new_in_run4` | 953 | results/b6_saturation.csv | new_in_run4 | arm=Dfullmasked, top_cations=4, metric=yield |
| `top4.saturation.Dfullmasked.yield.share_of_run4_new` | 0.4852 | results/b6_saturation.csv | share_of_run4_new | arm=Dfullmasked, top_cations=4, metric=yield |
| `top4.saturation.Dfullmasked.yield.growth_1_to_5_runs` | 2.764 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfullmasked, top_cations=4, metric=yield |
| `top4.saturation.Dfullmasked.distinct_valid.cum_after_runs0_4` | 11655 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfullmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfullmasked.distinct_valid.new_in_run4` | 2046 | results/b6_saturation.csv | new_in_run4 | arm=Dfullmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfullmasked.distinct_valid.share_of_run4_new` | 0.5639 | results/b6_saturation.csv | share_of_run4_new | arm=Dfullmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dfullmasked.distinct_valid.growth_1_to_5_runs` | 3.019 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfullmasked, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-2.yield.cum_after_runs0_4` | 29 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C_thr1e-2, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-2.yield.new_in_run4` | 0 | results/b6_saturation.csv | new_in_run4 | arm=C_thr1e-2, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-2.yield.share_of_run4_new` | 0 | results/b6_saturation.csv | share_of_run4_new | arm=C_thr1e-2, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-2.yield.growth_1_to_5_runs` | 1 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C_thr1e-2, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-2.distinct_valid.cum_after_runs0_4` | 167 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C_thr1e-2, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-2.distinct_valid.new_in_run4` | 0 | results/b6_saturation.csv | new_in_run4 | arm=C_thr1e-2, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-2.distinct_valid.share_of_run4_new` | 0 | results/b6_saturation.csv | share_of_run4_new | arm=C_thr1e-2, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-2.distinct_valid.growth_1_to_5_runs` | 1 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C_thr1e-2, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-4.yield.cum_after_runs0_4` | 948 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C_thr1e-4, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-4.yield.new_in_run4` | 49 | results/b6_saturation.csv | new_in_run4 | arm=C_thr1e-4, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-4.yield.share_of_run4_new` | 0.1027 | results/b6_saturation.csv | share_of_run4_new | arm=C_thr1e-4, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-4.yield.growth_1_to_5_runs` | 1.82 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C_thr1e-4, top_cations=4, metric=yield |
| `top4.saturation.C_thr1e-4.distinct_valid.cum_after_runs0_4` | 3383 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C_thr1e-4, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-4.distinct_valid.new_in_run4` | 201 | results/b6_saturation.csv | new_in_run4 | arm=C_thr1e-4, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-4.distinct_valid.share_of_run4_new` | 0.1055 | results/b6_saturation.csv | share_of_run4_new | arm=C_thr1e-4, top_cations=4, metric=distinct_valid |
| `top4.saturation.C_thr1e-4.distinct_valid.growth_1_to_5_runs` | 1.748 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C_thr1e-4, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dseed0.yield.cum_after_runs0_4` | 3186 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dseed0, top_cations=4, metric=yield |
| `top4.saturation.Dseed0.yield.new_in_run4` | 329 | results/b6_saturation.csv | new_in_run4 | arm=Dseed0, top_cations=4, metric=yield |
| `top4.saturation.Dseed0.yield.share_of_run4_new` | 0.2521 | results/b6_saturation.csv | share_of_run4_new | arm=Dseed0, top_cations=4, metric=yield |
| `top4.saturation.Dseed0.yield.growth_1_to_5_runs` | 2.408 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dseed0, top_cations=4, metric=yield |
| `top4.saturation.Dseed0.distinct_valid.cum_after_runs0_4` | 7940 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dseed0.distinct_valid.new_in_run4` | 973 | results/b6_saturation.csv | new_in_run4 | arm=Dseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dseed0.distinct_valid.share_of_run4_new` | 0.3367 | results/b6_saturation.csv | share_of_run4_new | arm=Dseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dseed0.distinct_valid.growth_1_to_5_runs` | 2.768 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortseed0.yield.cum_after_runs0_4` | 297 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshortseed0, top_cations=4, metric=yield |
| `top4.saturation.Dshortseed0.yield.new_in_run4` | 16 | results/b6_saturation.csv | new_in_run4 | arm=Dshortseed0, top_cations=4, metric=yield |
| `top4.saturation.Dshortseed0.yield.share_of_run4_new` | 0.07619 | results/b6_saturation.csv | share_of_run4_new | arm=Dshortseed0, top_cations=4, metric=yield |
| `top4.saturation.Dshortseed0.yield.growth_1_to_5_runs` | 1.539 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshortseed0, top_cations=4, metric=yield |
| `top4.saturation.Dshortseed0.distinct_valid.cum_after_runs0_4` | 430 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshortseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortseed0.distinct_valid.new_in_run4` | 22 | results/b6_saturation.csv | new_in_run4 | arm=Dshortseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortseed0.distinct_valid.share_of_run4_new` | 0.07358 | results/b6_saturation.csv | share_of_run4_new | arm=Dshortseed0, top_cations=4, metric=distinct_valid |
| `top4.saturation.Dshortseed0.distinct_valid.growth_1_to_5_runs` | 1.525 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshortseed0, top_cations=4, metric=distinct_valid |
| `top3.saturation.A.yield.cum_after_runs0_4` | 5006 | results/b6_saturation.csv | cum_after_runs0_4 | arm=A, top_cations=3, metric=yield |
| `top3.saturation.A.yield.new_in_run4` | 749 | results/b6_saturation.csv | new_in_run4 | arm=A, top_cations=3, metric=yield |
| `top3.saturation.A.yield.share_of_run4_new` | 0.4792 | results/b6_saturation.csv | share_of_run4_new | arm=A, top_cations=3, metric=yield |
| `top3.saturation.A.yield.growth_1_to_5_runs` | 3.274 | results/b6_saturation.csv | growth_1_to_5_runs | arm=A, top_cations=3, metric=yield |
| `top3.saturation.A.distinct_valid.cum_after_runs0_4` | 25770 | results/b6_saturation.csv | cum_after_runs0_4 | arm=A, top_cations=3, metric=distinct_valid |
| `top3.saturation.A.distinct_valid.new_in_run4` | 4018 | results/b6_saturation.csv | new_in_run4 | arm=A, top_cations=3, metric=distinct_valid |
| `top3.saturation.A.distinct_valid.share_of_run4_new` | 0.5474 | results/b6_saturation.csv | share_of_run4_new | arm=A, top_cations=3, metric=distinct_valid |
| `top3.saturation.A.distinct_valid.growth_1_to_5_runs` | 3.566 | results/b6_saturation.csv | growth_1_to_5_runs | arm=A, top_cations=3, metric=distinct_valid |
| `top3.saturation.B.yield.cum_after_runs0_4` | 4878 | results/b6_saturation.csv | cum_after_runs0_4 | arm=B, top_cations=3, metric=yield |
| `top3.saturation.B.yield.new_in_run4` | 600 | results/b6_saturation.csv | new_in_run4 | arm=B, top_cations=3, metric=yield |
| `top3.saturation.B.yield.share_of_run4_new` | 0.3326 | results/b6_saturation.csv | share_of_run4_new | arm=B, top_cations=3, metric=yield |
| `top3.saturation.B.yield.growth_1_to_5_runs` | 2.731 | results/b6_saturation.csv | growth_1_to_5_runs | arm=B, top_cations=3, metric=yield |
| `top3.saturation.B.distinct_valid.cum_after_runs0_4` | 14382 | results/b6_saturation.csv | cum_after_runs0_4 | arm=B, top_cations=3, metric=distinct_valid |
| `top3.saturation.B.distinct_valid.new_in_run4` | 1966 | results/b6_saturation.csv | new_in_run4 | arm=B, top_cations=3, metric=distinct_valid |
| `top3.saturation.B.distinct_valid.share_of_run4_new` | 0.4011 | results/b6_saturation.csv | share_of_run4_new | arm=B, top_cations=3, metric=distinct_valid |
| `top3.saturation.B.distinct_valid.growth_1_to_5_runs` | 2.926 | results/b6_saturation.csv | growth_1_to_5_runs | arm=B, top_cations=3, metric=distinct_valid |
| `top3.saturation.Bgap.yield.cum_after_runs0_4` | 6046 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Bgap, top_cations=3, metric=yield |
| `top3.saturation.Bgap.yield.new_in_run4` | 516 | results/b6_saturation.csv | new_in_run4 | arm=Bgap, top_cations=3, metric=yield |
| `top3.saturation.Bgap.yield.share_of_run4_new` | 0.1809 | results/b6_saturation.csv | share_of_run4_new | arm=Bgap, top_cations=3, metric=yield |
| `top3.saturation.Bgap.yield.growth_1_to_5_runs` | 2.18 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Bgap, top_cations=3, metric=yield |
| `top3.saturation.Bgap.distinct_valid.cum_after_runs0_4` | 13645 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Bgap, top_cations=3, metric=distinct_valid |
| `top3.saturation.Bgap.distinct_valid.new_in_run4` | 1463 | results/b6_saturation.csv | new_in_run4 | arm=Bgap, top_cations=3, metric=distinct_valid |
| `top3.saturation.Bgap.distinct_valid.share_of_run4_new` | 0.2752 | results/b6_saturation.csv | share_of_run4_new | arm=Bgap, top_cations=3, metric=distinct_valid |
| `top3.saturation.Bgap.distinct_valid.growth_1_to_5_runs` | 2.561 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Bgap, top_cations=3, metric=distinct_valid |
| `top3.saturation.R.yield.cum_after_runs0_4` | 8986 | results/b6_saturation.csv | cum_after_runs0_4 | arm=R, top_cations=3, metric=yield |
| `top3.saturation.R.yield.new_in_run4` | 913 | results/b6_saturation.csv | new_in_run4 | arm=R, top_cations=3, metric=yield |
| `top3.saturation.R.yield.share_of_run4_new` | 0.2833 | results/b6_saturation.csv | share_of_run4_new | arm=R, top_cations=3, metric=yield |
| `top3.saturation.R.yield.growth_1_to_5_runs` | 2.717 | results/b6_saturation.csv | growth_1_to_5_runs | arm=R, top_cations=3, metric=yield |
| `top3.saturation.R.distinct_valid.cum_after_runs0_4` | 13216 | results/b6_saturation.csv | cum_after_runs0_4 | arm=R, top_cations=3, metric=distinct_valid |
| `top3.saturation.R.distinct_valid.new_in_run4` | 1367 | results/b6_saturation.csv | new_in_run4 | arm=R, top_cations=3, metric=distinct_valid |
| `top3.saturation.R.distinct_valid.share_of_run4_new` | 0.2894 | results/b6_saturation.csv | share_of_run4_new | arm=R, top_cations=3, metric=distinct_valid |
| `top3.saturation.R.distinct_valid.growth_1_to_5_runs` | 2.76 | results/b6_saturation.csv | growth_1_to_5_runs | arm=R, top_cations=3, metric=distinct_valid |
| `top3.saturation.C.yield.cum_after_runs0_4` | 175 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C, top_cations=3, metric=yield |
| `top3.saturation.C.yield.new_in_run4` | 1 | results/b6_saturation.csv | new_in_run4 | arm=C, top_cations=3, metric=yield |
| `top3.saturation.C.yield.share_of_run4_new` | 0.006452 | results/b6_saturation.csv | share_of_run4_new | arm=C, top_cations=3, metric=yield |
| `top3.saturation.C.yield.growth_1_to_5_runs` | 1.151 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C, top_cations=3, metric=yield |
| `top3.saturation.C.distinct_valid.cum_after_runs0_4` | 726 | results/b6_saturation.csv | cum_after_runs0_4 | arm=C, top_cations=3, metric=distinct_valid |
| `top3.saturation.C.distinct_valid.new_in_run4` | 4 | results/b6_saturation.csv | new_in_run4 | arm=C, top_cations=3, metric=distinct_valid |
| `top3.saturation.C.distinct_valid.share_of_run4_new` | 0.006107 | results/b6_saturation.csv | share_of_run4_new | arm=C, top_cations=3, metric=distinct_valid |
| `top3.saturation.C.distinct_valid.growth_1_to_5_runs` | 1.087 | results/b6_saturation.csv | growth_1_to_5_runs | arm=C, top_cations=3, metric=distinct_valid |
| `top3.saturation.D.yield.cum_after_runs0_4` | 2962 | results/b6_saturation.csv | cum_after_runs0_4 | arm=D, top_cations=3, metric=yield |
| `top3.saturation.D.yield.new_in_run4` | 270 | results/b6_saturation.csv | new_in_run4 | arm=D, top_cations=3, metric=yield |
| `top3.saturation.D.yield.share_of_run4_new` | 0.1996 | results/b6_saturation.csv | share_of_run4_new | arm=D, top_cations=3, metric=yield |
| `top3.saturation.D.yield.growth_1_to_5_runs` | 2.4 | results/b6_saturation.csv | growth_1_to_5_runs | arm=D, top_cations=3, metric=yield |
| `top3.saturation.D.distinct_valid.cum_after_runs0_4` | 6290 | results/b6_saturation.csv | cum_after_runs0_4 | arm=D, top_cations=3, metric=distinct_valid |
| `top3.saturation.D.distinct_valid.new_in_run4` | 698 | results/b6_saturation.csv | new_in_run4 | arm=D, top_cations=3, metric=distinct_valid |
| `top3.saturation.D.distinct_valid.share_of_run4_new` | 0.3179 | results/b6_saturation.csv | share_of_run4_new | arm=D, top_cations=3, metric=distinct_valid |
| `top3.saturation.D.distinct_valid.growth_1_to_5_runs` | 2.56 | results/b6_saturation.csv | growth_1_to_5_runs | arm=D, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dmasked.yield.cum_after_runs0_4` | 4424 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dmasked, top_cations=3, metric=yield |
| `top3.saturation.Dmasked.yield.new_in_run4` | 414 | results/b6_saturation.csv | new_in_run4 | arm=Dmasked, top_cations=3, metric=yield |
| `top3.saturation.Dmasked.yield.share_of_run4_new` | 0.208 | results/b6_saturation.csv | share_of_run4_new | arm=Dmasked, top_cations=3, metric=yield |
| `top3.saturation.Dmasked.yield.growth_1_to_5_runs` | 2.365 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dmasked, top_cations=3, metric=yield |
| `top3.saturation.Dmasked.distinct_valid.cum_after_runs0_4` | 11555 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dmasked.distinct_valid.new_in_run4` | 1520 | results/b6_saturation.csv | new_in_run4 | arm=Dmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dmasked.distinct_valid.share_of_run4_new` | 0.389 | results/b6_saturation.csv | share_of_run4_new | arm=Dmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dmasked.distinct_valid.growth_1_to_5_runs` | 2.688 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshort.yield.cum_after_runs0_4` | 360 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshort, top_cations=3, metric=yield |
| `top3.saturation.Dshort.yield.new_in_run4` | 24 | results/b6_saturation.csv | new_in_run4 | arm=Dshort, top_cations=3, metric=yield |
| `top3.saturation.Dshort.yield.share_of_run4_new` | 0.1714 | results/b6_saturation.csv | share_of_run4_new | arm=Dshort, top_cations=3, metric=yield |
| `top3.saturation.Dshort.yield.growth_1_to_5_runs` | 2.432 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshort, top_cations=3, metric=yield |
| `top3.saturation.Dshort.distinct_valid.cum_after_runs0_4` | 475 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshort, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshort.distinct_valid.new_in_run4` | 31 | results/b6_saturation.csv | new_in_run4 | arm=Dshort, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshort.distinct_valid.share_of_run4_new` | 0.1732 | results/b6_saturation.csv | share_of_run4_new | arm=Dshort, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshort.distinct_valid.growth_1_to_5_runs` | 2.209 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshort, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshortmasked.yield.cum_after_runs0_4` | 376 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshortmasked, top_cations=3, metric=yield |
| `top3.saturation.Dshortmasked.yield.new_in_run4` | 27 | results/b6_saturation.csv | new_in_run4 | arm=Dshortmasked, top_cations=3, metric=yield |
| `top3.saturation.Dshortmasked.yield.share_of_run4_new` | 0.1788 | results/b6_saturation.csv | share_of_run4_new | arm=Dshortmasked, top_cations=3, metric=yield |
| `top3.saturation.Dshortmasked.yield.growth_1_to_5_runs` | 2.458 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshortmasked, top_cations=3, metric=yield |
| `top3.saturation.Dshortmasked.distinct_valid.cum_after_runs0_4` | 485 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dshortmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshortmasked.distinct_valid.new_in_run4` | 35 | results/b6_saturation.csv | new_in_run4 | arm=Dshortmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshortmasked.distinct_valid.share_of_run4_new` | 0.1842 | results/b6_saturation.csv | share_of_run4_new | arm=Dshortmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dshortmasked.distinct_valid.growth_1_to_5_runs` | 2.299 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dshortmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfull.yield.cum_after_runs0_4` | 2403 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfull, top_cations=3, metric=yield |
| `top3.saturation.Dfull.yield.new_in_run4` | 201 | results/b6_saturation.csv | new_in_run4 | arm=Dfull, top_cations=3, metric=yield |
| `top3.saturation.Dfull.yield.share_of_run4_new` | 0.239 | results/b6_saturation.csv | share_of_run4_new | arm=Dfull, top_cations=3, metric=yield |
| `top3.saturation.Dfull.yield.growth_1_to_5_runs` | 2.059 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfull, top_cations=3, metric=yield |
| `top3.saturation.Dfull.distinct_valid.cum_after_runs0_4` | 3657 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfull, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfull.distinct_valid.new_in_run4` | 324 | results/b6_saturation.csv | new_in_run4 | arm=Dfull, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfull.distinct_valid.share_of_run4_new` | 0.2716 | results/b6_saturation.csv | share_of_run4_new | arm=Dfull, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfull.distinct_valid.growth_1_to_5_runs` | 2.223 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfull, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfullmasked.yield.cum_after_runs0_4` | 3480 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfullmasked, top_cations=3, metric=yield |
| `top3.saturation.Dfullmasked.yield.new_in_run4` | 420 | results/b6_saturation.csv | new_in_run4 | arm=Dfullmasked, top_cations=3, metric=yield |
| `top3.saturation.Dfullmasked.yield.share_of_run4_new` | 0.2939 | results/b6_saturation.csv | share_of_run4_new | arm=Dfullmasked, top_cations=3, metric=yield |
| `top3.saturation.Dfullmasked.yield.growth_1_to_5_runs` | 2.176 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfullmasked, top_cations=3, metric=yield |
| `top3.saturation.Dfullmasked.distinct_valid.cum_after_runs0_4` | 6335 | results/b6_saturation.csv | cum_after_runs0_4 | arm=Dfullmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfullmasked.distinct_valid.new_in_run4` | 942 | results/b6_saturation.csv | new_in_run4 | arm=Dfullmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfullmasked.distinct_valid.share_of_run4_new` | 0.393 | results/b6_saturation.csv | share_of_run4_new | arm=Dfullmasked, top_cations=3, metric=distinct_valid |
| `top3.saturation.Dfullmasked.distinct_valid.growth_1_to_5_runs` | 2.524 | results/b6_saturation.csv | growth_1_to_5_runs | arm=Dfullmasked, top_cations=3, metric=distinct_valid |
| `variance_split.D.validity.sd_training_and_sampling_seeds` | 0.02013 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=D, metric=validity |
| `variance_split.D.validity.sd_sampling_seed_only` | 0.002334 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=D, metric=validity |
| `variance_split.D.validity.variance_ratio` | 74.4 | results/b6_variance_split.csv | variance_ratio | arm=D, metric=validity |
| `variance_split.D.distinct_valid.sd_training_and_sampling_seeds` | 137.3 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=D, metric=distinct_valid |
| `variance_split.D.distinct_valid.sd_sampling_seed_only` | 34.1 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=D, metric=distinct_valid |
| `variance_split.D.distinct_valid.variance_ratio` | 16.22 | results/b6_variance_split.csv | variance_ratio | arm=D, metric=distinct_valid |
| `variance_split.D.selectivity.sd_training_and_sampling_seeds` | 0.052 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=D, metric=selectivity |
| `variance_split.D.selectivity.sd_sampling_seed_only` | 0.005453 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=D, metric=selectivity |
| `variance_split.D.selectivity.variance_ratio` | 90.95 | results/b6_variance_split.csv | variance_ratio | arm=D, metric=selectivity |
| `variance_split.D.yield.sd_training_and_sampling_seeds` | 110.6 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=D, metric=yield |
| `variance_split.D.yield.sd_sampling_seed_only` | 14.06 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=D, metric=yield |
| `variance_split.D.yield.variance_ratio` | 61.82 | results/b6_variance_split.csv | variance_ratio | arm=D, metric=yield |
| `variance_split.D.families.sd_training_and_sampling_seeds` | 28.47 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=D, metric=families |
| `variance_split.D.families.sd_sampling_seed_only` | 19.15 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=D, metric=families |
| `variance_split.D.families.variance_ratio` | 2.21 | results/b6_variance_split.csv | variance_ratio | arm=D, metric=families |
| `variance_split.Dshort.validity.sd_training_and_sampling_seeds` | 0.06213 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=Dshort, metric=validity |
| `variance_split.Dshort.validity.sd_sampling_seed_only` | 0.003861 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=Dshort, metric=validity |
| `variance_split.Dshort.validity.variance_ratio` | 259 | results/b6_variance_split.csv | variance_ratio | arm=Dshort, metric=validity |
| `variance_split.Dshort.distinct_valid.sd_training_and_sampling_seeds` | 62.25 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=Dshort, metric=distinct_valid |
| `variance_split.Dshort.distinct_valid.sd_sampling_seed_only` | 6.189 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=Dshort, metric=distinct_valid |
| `variance_split.Dshort.distinct_valid.variance_ratio` | 101.2 | results/b6_variance_split.csv | variance_ratio | arm=Dshort, metric=distinct_valid |
| `variance_split.Dshort.selectivity.sd_training_and_sampling_seeds` | 0.08053 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=Dshort, metric=selectivity |
| `variance_split.Dshort.selectivity.sd_sampling_seed_only` | 0.008646 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=Dshort, metric=selectivity |
| `variance_split.Dshort.selectivity.variance_ratio` | 86.76 | results/b6_variance_split.csv | variance_ratio | arm=Dshort, metric=selectivity |
| `variance_split.Dshort.yield.sd_training_and_sampling_seeds` | 55.17 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=Dshort, metric=yield |
| `variance_split.Dshort.yield.sd_sampling_seed_only` | 6.686 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=Dshort, metric=yield |
| `variance_split.Dshort.yield.variance_ratio` | 68.08 | results/b6_variance_split.csv | variance_ratio | arm=Dshort, metric=yield |
| `variance_split.Dshort.families.sd_training_and_sampling_seeds` | 30.85 | results/b6_variance_split.csv | sd_training_and_sampling_seeds | arm=Dshort, metric=families |
| `variance_split.Dshort.families.sd_sampling_seed_only` | 3.286 | results/b6_variance_split.csv | sd_sampling_seed_only | arm=Dshort, metric=families |
| `variance_split.Dshort.families.variance_ratio` | 88.15 | results/b6_variance_split.csv | variance_ratio | arm=Dshort, metric=families |
| `top4.overlap.A-B.distinct_valid` | 0.08582 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=B, set=distinct_valid |
| `top4.overlap.A-B.yield` | 0.1344 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=B, set=yield |
| `top4.overlap.A-Bgap.distinct_valid` | 0.06068 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=Bgap, set=distinct_valid |
| `top4.overlap.A-Bgap.yield` | 0.09516 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=Bgap, set=yield |
| `top4.overlap.A-R.distinct_valid` | 0.06393 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=R, set=distinct_valid |
| `top4.overlap.A-R.yield` | 0.1381 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=R, set=yield |
| `top4.overlap.A-C.distinct_valid` | 0.01591 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=C, set=distinct_valid |
| `top4.overlap.A-C.yield` | 0.0122 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=C, set=yield |
| `top4.overlap.A-D.distinct_valid` | 0.006285 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=D, set=distinct_valid |
| `top4.overlap.A-D.yield` | 0.01284 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=A, arm_2=D, set=yield |
| `top4.overlap.B-Bgap.distinct_valid` | 0.1253 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=Bgap, set=distinct_valid |
| `top4.overlap.B-Bgap.yield` | 0.1714 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=Bgap, set=yield |
| `top4.overlap.B-R.distinct_valid` | 0.08739 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=R, set=distinct_valid |
| `top4.overlap.B-R.yield` | 0.1328 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=R, set=yield |
| `top4.overlap.B-C.distinct_valid` | 0.0265 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=C, set=distinct_valid |
| `top4.overlap.B-C.yield` | 0.01214 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=C, set=yield |
| `top4.overlap.B-D.distinct_valid` | 0.04299 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=D, set=distinct_valid |
| `top4.overlap.B-D.yield` | 0.07527 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=B, arm_2=D, set=yield |
| `top4.overlap.Bgap-R.distinct_valid` | 0.1103 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=Bgap, arm_2=R, set=distinct_valid |
| `top4.overlap.Bgap-R.yield` | 0.1558 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=Bgap, arm_2=R, set=yield |
| `top4.overlap.Bgap-C.distinct_valid` | 0.01528 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=Bgap, arm_2=C, set=distinct_valid |
| `top4.overlap.Bgap-C.yield` | 0.006851 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=Bgap, arm_2=C, set=yield |
| `top4.overlap.Bgap-D.distinct_valid` | 0.09844 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=Bgap, arm_2=D, set=distinct_valid |
| `top4.overlap.Bgap-D.yield` | 0.1453 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=Bgap, arm_2=D, set=yield |
| `top4.overlap.R-C.distinct_valid` | 0.01138 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=R, arm_2=C, set=distinct_valid |
| `top4.overlap.R-C.yield` | 0.006428 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=R, arm_2=C, set=yield |
| `top4.overlap.R-D.distinct_valid` | 0.02769 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=R, arm_2=D, set=distinct_valid |
| `top4.overlap.R-D.yield` | 0.03498 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=R, arm_2=D, set=yield |
| `top4.overlap.C-D.distinct_valid` | 0.01057 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=C, arm_2=D, set=distinct_valid |
| `top4.overlap.C-D.yield` | 0.005261 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=C, arm_2=D, set=yield |
| `top4.overlap.D-Dmasked.distinct_valid` | 0.4073 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dmasked, set=distinct_valid |
| `top4.overlap.D-Dmasked.yield` | 0.5188 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dmasked, set=yield |
| `top4.overlap.D-Dshort.distinct_valid` | 0.0237 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dshort, set=distinct_valid |
| `top4.overlap.D-Dshort.yield` | 0.03252 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dshort, set=yield |
| `top4.overlap.D-Dshortmasked.distinct_valid` | 0.02424 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dshortmasked, set=distinct_valid |
| `top4.overlap.D-Dshortmasked.yield` | 0.03336 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dshortmasked, set=yield |
| `top4.overlap.D-Dfull.distinct_valid` | 0.1777 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dfull, set=distinct_valid |
| `top4.overlap.D-Dfull.yield` | 0.2329 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dfull, set=yield |
| `top4.overlap.D-Dfullmasked.distinct_valid` | 0.1536 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dfullmasked, set=distinct_valid |
| `top4.overlap.D-Dfullmasked.yield` | 0.2143 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dfullmasked, set=yield |
| `top4.overlap.D-C_thr1e-2.distinct_valid` | 0.0007508 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=C_thr1e-2, set=distinct_valid |
| `top4.overlap.D-C_thr1e-2.yield` | 0 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=C_thr1e-2, set=yield |
| `top4.overlap.D-C_thr1e-4.distinct_valid` | 0.04341 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=C_thr1e-4, set=distinct_valid |
| `top4.overlap.D-C_thr1e-4.yield` | 0.02838 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=C_thr1e-4, set=yield |
| `top4.overlap.D-Dseed0.distinct_valid` | 0.307 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dseed0, set=distinct_valid |
| `top4.overlap.D-Dseed0.yield` | 0.374 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dseed0, set=yield |
| `top4.overlap.D-Dshortseed0.distinct_valid` | 0.01599 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dshortseed0, set=distinct_valid |
| `top4.overlap.D-Dshortseed0.yield` | 0.02036 | results/b6_overlap.csv | jaccard | top_cations=4, arm_1=D, arm_2=Dshortseed0, set=yield |
| `conditioning.profile_matched.D.cations.req0.0.matching_bin` | zero | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.0 |
| `conditioning.profile_matched.D.cations.req0.0.cosine_matching` | 0.9116 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.0 |
| `conditioning.profile_matched.D.cations.req0.0.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.0 |
| `conditioning.profile_matched.D.cations.req0.0.best_bin` | zero | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.0 |
| `conditioning.profile_matched.D.cations.req0.0.Bgap_cosine_matching` | 0.5027 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.0 |
| `conditioning.profile_matched.D.cations.req0.0.B_cosine_matching` | 0.5941 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.0 |
| `conditioning.profile_matched.D.with_O.req0.0.matching_bin` | zero | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.0 |
| `conditioning.profile_matched.D.with_O.req0.0.cosine_matching` | 0.9994 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.0 |
| `conditioning.profile_matched.D.with_O.req0.0.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.0 |
| `conditioning.profile_matched.D.with_O.req0.0.best_bin` | zero | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.0 |
| `conditioning.profile_matched.D.with_O.req0.0.Bgap_cosine_matching` | 0.9818 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.0 |
| `conditioning.profile_matched.D.with_O.req0.0.B_cosine_matching` | 0.9879 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.0 |
| `conditioning.profile_matched.D.cations.req0.1.matching_bin` | (0,0.2) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.1 |
| `conditioning.profile_matched.D.cations.req0.1.cosine_matching` | 0.8015 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.1 |
| `conditioning.profile_matched.D.cations.req0.1.rank_of_matching_bin` | 3 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.1 |
| `conditioning.profile_matched.D.cations.req0.1.best_bin` | zero | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.1 |
| `conditioning.profile_matched.D.cations.req0.1.Bgap_cosine_matching` | 0.631 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.1 |
| `conditioning.profile_matched.D.cations.req0.1.B_cosine_matching` | 0.7314 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.1 |
| `conditioning.profile_matched.D.with_O.req0.1.matching_bin` | (0,0.2) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.1 |
| `conditioning.profile_matched.D.with_O.req0.1.cosine_matching` | 0.9969 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.1 |
| `conditioning.profile_matched.D.with_O.req0.1.rank_of_matching_bin` | 3 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.1 |
| `conditioning.profile_matched.D.with_O.req0.1.best_bin` | zero | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.1 |
| `conditioning.profile_matched.D.with_O.req0.1.Bgap_cosine_matching` | 0.9856 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.1 |
| `conditioning.profile_matched.D.with_O.req0.1.B_cosine_matching` | 0.9916 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.1 |
| `conditioning.profile_matched.D.cations.req0.2.matching_bin` | [0.2,0.4) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.2 |
| `conditioning.profile_matched.D.cations.req0.2.cosine_matching` | 0.8644 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.2 |
| `conditioning.profile_matched.D.cations.req0.2.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.2 |
| `conditioning.profile_matched.D.cations.req0.2.best_bin` | [0.2,0.4) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.2 |
| `conditioning.profile_matched.D.cations.req0.2.Bgap_cosine_matching` | 0.7385 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.2 |
| `conditioning.profile_matched.D.cations.req0.2.B_cosine_matching` | 0.8236 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.2 |
| `conditioning.profile_matched.D.with_O.req0.2.matching_bin` | [0.2,0.4) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.2 |
| `conditioning.profile_matched.D.with_O.req0.2.cosine_matching` | 0.9978 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.2 |
| `conditioning.profile_matched.D.with_O.req0.2.rank_of_matching_bin` | 3 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.2 |
| `conditioning.profile_matched.D.with_O.req0.2.best_bin` | zero | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.2 |
| `conditioning.profile_matched.D.with_O.req0.2.Bgap_cosine_matching` | 0.9884 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.2 |
| `conditioning.profile_matched.D.with_O.req0.2.B_cosine_matching` | 0.9936 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.2 |
| `conditioning.profile_matched.D.cations.req0.3.matching_bin` | [0.2,0.4) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.3 |
| `conditioning.profile_matched.D.cations.req0.3.cosine_matching` | 0.8861 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.3 |
| `conditioning.profile_matched.D.cations.req0.3.rank_of_matching_bin` | 2 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.3 |
| `conditioning.profile_matched.D.cations.req0.3.best_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.3 |
| `conditioning.profile_matched.D.cations.req0.3.Bgap_cosine_matching` | 0.7385 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.3 |
| `conditioning.profile_matched.D.cations.req0.3.B_cosine_matching` | 0.8236 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.3 |
| `conditioning.profile_matched.D.with_O.req0.3.matching_bin` | [0.2,0.4) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.3 |
| `conditioning.profile_matched.D.with_O.req0.3.cosine_matching` | 0.9982 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.3 |
| `conditioning.profile_matched.D.with_O.req0.3.rank_of_matching_bin` | 3 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.3 |
| `conditioning.profile_matched.D.with_O.req0.3.best_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.3 |
| `conditioning.profile_matched.D.with_O.req0.3.Bgap_cosine_matching` | 0.9884 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.3 |
| `conditioning.profile_matched.D.with_O.req0.3.B_cosine_matching` | 0.9936 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.3 |
| `conditioning.profile_matched.D.cations.req0.4.matching_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.4 |
| `conditioning.profile_matched.D.cations.req0.4.cosine_matching` | 0.9303 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.4 |
| `conditioning.profile_matched.D.cations.req0.4.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.4 |
| `conditioning.profile_matched.D.cations.req0.4.best_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.4 |
| `conditioning.profile_matched.D.cations.req0.4.Bgap_cosine_matching` | 0.809 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.4 |
| `conditioning.profile_matched.D.cations.req0.4.B_cosine_matching` | 0.8617 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.4 |
| `conditioning.profile_matched.D.with_O.req0.4.matching_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.4 |
| `conditioning.profile_matched.D.with_O.req0.4.cosine_matching` | 0.9988 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.4 |
| `conditioning.profile_matched.D.with_O.req0.4.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.4 |
| `conditioning.profile_matched.D.with_O.req0.4.best_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.4 |
| `conditioning.profile_matched.D.with_O.req0.4.Bgap_cosine_matching` | 0.9902 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.4 |
| `conditioning.profile_matched.D.with_O.req0.4.B_cosine_matching` | 0.9945 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.4 |
| `conditioning.profile_matched.D.cations.req0.5.matching_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.5 |
| `conditioning.profile_matched.D.cations.req0.5.cosine_matching` | 0.9381 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.5 |
| `conditioning.profile_matched.D.cations.req0.5.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.5 |
| `conditioning.profile_matched.D.cations.req0.5.best_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.5 |
| `conditioning.profile_matched.D.cations.req0.5.Bgap_cosine_matching` | 0.809 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.5 |
| `conditioning.profile_matched.D.cations.req0.5.B_cosine_matching` | 0.8617 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.5 |
| `conditioning.profile_matched.D.with_O.req0.5.matching_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.5 |
| `conditioning.profile_matched.D.with_O.req0.5.cosine_matching` | 0.999 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.5 |
| `conditioning.profile_matched.D.with_O.req0.5.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.5 |
| `conditioning.profile_matched.D.with_O.req0.5.best_bin` | [0.4,0.6) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.5 |
| `conditioning.profile_matched.D.with_O.req0.5.Bgap_cosine_matching` | 0.9902 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.5 |
| `conditioning.profile_matched.D.with_O.req0.5.B_cosine_matching` | 0.9945 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.5 |
| `conditioning.profile_matched.D.cations.req0.6.matching_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.6 |
| `conditioning.profile_matched.D.cations.req0.6.cosine_matching` | 0.9465 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.6 |
| `conditioning.profile_matched.D.cations.req0.6.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.6 |
| `conditioning.profile_matched.D.cations.req0.6.best_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.6 |
| `conditioning.profile_matched.D.cations.req0.6.Bgap_cosine_matching` | 0.9318 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.6 |
| `conditioning.profile_matched.D.cations.req0.6.B_cosine_matching` | 0.9224 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.6 |
| `conditioning.profile_matched.D.with_O.req0.6.matching_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.6 |
| `conditioning.profile_matched.D.with_O.req0.6.cosine_matching` | 0.9991 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.6 |
| `conditioning.profile_matched.D.with_O.req0.6.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.6 |
| `conditioning.profile_matched.D.with_O.req0.6.best_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.6 |
| `conditioning.profile_matched.D.with_O.req0.6.Bgap_cosine_matching` | 0.9937 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.6 |
| `conditioning.profile_matched.D.with_O.req0.6.B_cosine_matching` | 0.996 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.6 |
| `conditioning.profile_matched.D.cations.req0.7.matching_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.7 |
| `conditioning.profile_matched.D.cations.req0.7.cosine_matching` | 0.9527 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.7 |
| `conditioning.profile_matched.D.cations.req0.7.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.7 |
| `conditioning.profile_matched.D.cations.req0.7.best_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.7 |
| `conditioning.profile_matched.D.cations.req0.7.Bgap_cosine_matching` | 0.9318 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.7 |
| `conditioning.profile_matched.D.cations.req0.7.B_cosine_matching` | 0.9224 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.7 |
| `conditioning.profile_matched.D.with_O.req0.7.matching_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.7 |
| `conditioning.profile_matched.D.with_O.req0.7.cosine_matching` | 0.9992 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.7 |
| `conditioning.profile_matched.D.with_O.req0.7.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.7 |
| `conditioning.profile_matched.D.with_O.req0.7.best_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.7 |
| `conditioning.profile_matched.D.with_O.req0.7.Bgap_cosine_matching` | 0.9937 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.7 |
| `conditioning.profile_matched.D.with_O.req0.7.B_cosine_matching` | 0.996 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.7 |
| `conditioning.profile_matched.D.cations.req0.8.matching_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.8 |
| `conditioning.profile_matched.D.cations.req0.8.cosine_matching` | 0.9199 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.8 |
| `conditioning.profile_matched.D.cations.req0.8.rank_of_matching_bin` | 2 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.8 |
| `conditioning.profile_matched.D.cations.req0.8.best_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.8 |
| `conditioning.profile_matched.D.cations.req0.8.Bgap_cosine_matching` | 0.8998 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.8 |
| `conditioning.profile_matched.D.cations.req0.8.B_cosine_matching` | 0.8007 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.8 |
| `conditioning.profile_matched.D.with_O.req0.8.matching_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.8 |
| `conditioning.profile_matched.D.with_O.req0.8.cosine_matching` | 0.9985 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.8 |
| `conditioning.profile_matched.D.with_O.req0.8.rank_of_matching_bin` | 2 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.8 |
| `conditioning.profile_matched.D.with_O.req0.8.best_bin` | [0.6,0.8) | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.8 |
| `conditioning.profile_matched.D.with_O.req0.8.Bgap_cosine_matching` | 0.9937 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.8 |
| `conditioning.profile_matched.D.with_O.req0.8.B_cosine_matching` | 0.9935 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.8 |
| `conditioning.profile_matched.D.cations.req0.9.matching_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=0.9 |
| `conditioning.profile_matched.D.cations.req0.9.cosine_matching` | 0.9501 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=0.9 |
| `conditioning.profile_matched.D.cations.req0.9.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=0.9 |
| `conditioning.profile_matched.D.cations.req0.9.best_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=0.9 |
| `conditioning.profile_matched.D.cations.req0.9.Bgap_cosine_matching` | 0.8998 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=0.9 |
| `conditioning.profile_matched.D.cations.req0.9.B_cosine_matching` | 0.8007 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=0.9 |
| `conditioning.profile_matched.D.with_O.req0.9.matching_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=0.9 |
| `conditioning.profile_matched.D.with_O.req0.9.cosine_matching` | 0.999 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=0.9 |
| `conditioning.profile_matched.D.with_O.req0.9.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=0.9 |
| `conditioning.profile_matched.D.with_O.req0.9.best_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=0.9 |
| `conditioning.profile_matched.D.with_O.req0.9.Bgap_cosine_matching` | 0.9937 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=0.9 |
| `conditioning.profile_matched.D.with_O.req0.9.B_cosine_matching` | 0.9935 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=0.9 |
| `conditioning.profile_matched.D.cations.req1.0.matching_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=cations, req_u_g=1.0 |
| `conditioning.profile_matched.D.cations.req1.0.cosine_matching` | 0.9548 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=cations, req_u_g=1.0 |
| `conditioning.profile_matched.D.cations.req1.0.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=cations, req_u_g=1.0 |
| `conditioning.profile_matched.D.cations.req1.0.best_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=cations, req_u_g=1.0 |
| `conditioning.profile_matched.D.cations.req1.0.Bgap_cosine_matching` | 0.8998 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=cations, req_u_g=1.0 |
| `conditioning.profile_matched.D.cations.req1.0.B_cosine_matching` | 0.8007 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=cations, req_u_g=1.0 |
| `conditioning.profile_matched.D.with_O.req1.0.matching_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | matching_bin | arm=D, profile=with_O, req_u_g=1.0 |
| `conditioning.profile_matched.D.with_O.req1.0.cosine_matching` | 0.9992 | results/b6_conditioning_profile_matched.csv | cosine_matching | arm=D, profile=with_O, req_u_g=1.0 |
| `conditioning.profile_matched.D.with_O.req1.0.rank_of_matching_bin` | 1 | results/b6_conditioning_profile_matched.csv | rank_of_matching_bin | arm=D, profile=with_O, req_u_g=1.0 |
| `conditioning.profile_matched.D.with_O.req1.0.best_bin` | [0.8,1.0] | results/b6_conditioning_profile_matched.csv | best_bin | arm=D, profile=with_O, req_u_g=1.0 |
| `conditioning.profile_matched.D.with_O.req1.0.Bgap_cosine_matching` | 0.9937 | results/b6_conditioning_profile_matched.csv | Bgap_cosine_matching | arm=D, profile=with_O, req_u_g=1.0 |
| `conditioning.profile_matched.D.with_O.req1.0.B_cosine_matching` | 0.9935 | results/b6_conditioning_profile_matched.csv | B_cosine_matching | arm=D, profile=with_O, req_u_g=1.0 |
| `filter_sensitivity.order_changes` | 19 | results/b6_filter_sensitivity_order.csv | same_as_reference (count of False) | all rows |
| `meta.reference_arm` | D | results/b6_pairwise.csv | reference_arm | comparison=vs_learned |
| `meta.reference_is_placeholder` | False | results/b6_pairwise.csv | reference_is_placeholder | comparison=vs_learned |
