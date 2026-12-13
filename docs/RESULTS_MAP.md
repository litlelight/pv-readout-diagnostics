# Figures and tables

The current article uses the figures in `pv_results/figures/` created by [the main runner](../reproduce.py). For the original cohort results, paths below are relative to `pv_results/original/materials/`. For the additional analyses, they are relative to `pv_results/additional/`. The archived scripts and data retain their file names and keys.

## Figures

| Figure | Scientific content | Source |
|---|---|---|
| 1–2 | Forecasting protocol and multi-resolution architecture | Schematics in the manuscript source |
| 3 | Error over forecast leads and bands | `results/figure_data/Figure7_horizon_and_backbone_readout.csv` |
| 4 | Head comparisons on frozen encoders, their interaction and five sets of token positions | `analysis/readout_study/` and `analysis/review_addendum/reference/parent_interaction.csv` |
| 5 | Vector-norm matching | `analysis/additional_controls/reference/` |
| 6 | Location of missing inputs under three normalization rules | `analysis/readout_study/reference.json` |
| 7 | Sensitivity to gap location under forward filling | `analysis/additional_controls/reference/` |
| 8 | PVDAQ differences by site and training seed | `analysis/review_addendum/reference/pvdaq_site_seed_effects.csv` |

## Tables

| Article | Supplement | Evidence |
|---|---|---|
| 1–2 | S1–S2 | Cohort definitions, study design and scope of multiple testing |
| 3–4 | S3–S11, S15–S16, S19 | Readout, horizon, position and masking comparisons from the original archive. `short_band_sd.csv` gives variation across fits |
| 5 | S25–S26 | `prior/E7_exploratory.csv` and `daylight_results.csv` with `daylight_coverage.csv` and `daylight_seeds.csv` |
| 6 | S29–S30 | `prior/E9_equal_leads.csv`, `prior/br_midday.npz` and `prior/reported.json` |
| 7 | S12–S14, S17–S18 | Source and target comparisons and the original PVDAQ evaluation in the restored materials |
| 8 | S20–S24 | `prior/E6_folds.csv`, `rolling_first_output.csv`, `rolling_detail.csv`, `paired.csv` and `decomposition.csv` |
| 9 | Section S15 | `latency_raw.csv`, `latency.csv` and `ratios.csv` |
| Sections IV-A and V-B | S27–S28 | `prior/*_E89.npz`, `br_intervals.csv` and `br_leave_site_out.csv` |
| Section IV-H | S31 and Section S14 | `records/holdout/` and `prior/E10.npz` |

## Calendar key for the archived arrays

| Dataset | Test periods | Array keys, in the same order |
|---|---|---|
| UNISOLAR | November–December 2021 and January–February 2022 | `U1`, `U2` |
| BR-PVGen | February 2025, March 2025 and 1 April–9 June 2025 | `B1`, `B2`, `B3` |
| PVDAQ | May–June 2019 and July–August 2019 | `P1`, `P2` |

The original horizon analysis uses 1,000 paired draws and noncircular blocks for three and seven days. The later diagnostics use 9,999 circular draws per block length. Table S19 gives the original horizon intervals. The later tests have different definitions and calendars.
