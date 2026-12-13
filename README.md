# Temporal Readout in Cross-Site Photovoltaic Forecasting Under Changes in Horizon and Input Availability

How does the choice of readout during training affect a new prediction head, and how does that comparison change when recent measurements are missing? This repository provides the analysis code, daily error summaries and reference results for UNISOLAR, BR-PVGen and PVDAQ.

[Analysis guide](docs/REVIEW_SCOPE.md) · [Figures and tables](docs/RESULTS_MAP.md) · [Results and limitations](docs/CLAIMS_AND_LIMITATIONS.md) · [Data sources](docs/DATASETS.md) · [Authors](AUTHORS.md)

## Reproduce the study

Download the complete repository. Keep the four ZIP files compressed in the repository root. In an isolated Python 3.12 environment, run the following commands from that root. Choose an output directory that does not already exist.

```bash
python -m pip install -r requirements-analysis.txt
python reproduce.py --out ../pv_results
```

After dependency installation the analysis runs offline on the CPU. Leave Python assertions enabled. A successful run writes `../pv_results/verification.json`.

| Output | Contents |
|---|---|
| `pv_results/figures/` | Six PDF files for Figures 3–8, directly in this directory |
| `pv_results/original/` | Original statistical comparisons, restored materials and earlier plots |
| `pv_results/additional/` | Rolling-origin estimates, paired daylight gaps, plant-level errors in kW, temporal holdout and inference timing summaries |

For a fast integrity check using the Python standard library, run `python reproduce.py --verify-only`. The check validates the original materials and [additional analysis archive](PV_Revision_Analysis_public.zip) without recalculating the estimates.

## Reading the comparisons

Last selects the final encoded position. Mean averages the encoded sequence. The short band pools the first four quarter-hourly forecast steps. For Last minus Mean, negative differences in normalized root mean squared error favor Last.

- Across seven retrospective rolling origins, Last had lower short-band error than Mean. The same sites recur across periods.
- When both masking windows contained four observed daylight values, the mean ranking reversed after removing the latest hour on UNISOLAR and BR-PVGen. Removing the corresponding hour one day earlier preserved the ranking.
- At PVDAQ site 9068 in 2020, the prespecified short-band difference was −0.06072 with a seven-day block interval of [−0.06712, −0.05426]. This test concerns a later period at one previously studied site.
- Across complete models, Pathformer had lower short-band point estimates than MR Last in the three original cohorts.

## Versions and scope

The [October snapshot](https://github.com/litlelight/pv-readout-diagnostics/tree/737f5c4e5a69698201bc2967669a58c401b5fd68) contains the original analyses cited in the paper. The current version adds the analyses in Supplementary Sections S12–S15, the current figure renderer and updated paper metadata. The three original data ZIPs and numerical scripts are unchanged. The original entry point `python run_review.py --out ../pv_review_check` remains available for the earlier analysis alone.

The public copy of the additional archive omits the journal tracking identifier. The [availability statement](DATA_AVAILABILITY.md) explains how the two versions relate. The supplied summaries support statistical recalculation. Model training, recovery of individual forecasts and new GPU measurements require resources outside the repository.

Please cite the study and the original data providers when using these results. See [citation metadata](CITATION.cff), [funding](FUNDING.md) and [third-party notices](THIRD_PARTY_NOTICES.md).
