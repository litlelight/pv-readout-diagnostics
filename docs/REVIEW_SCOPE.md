# Reviewer scope and entry points

| Paper evidence | Input | Reproduction/check |
|---|---|---|
| E1–E4 and matched external E5 effects | analysis/readout_study/matrices and matrix_index.json | recompute_statistics.py; 432 rows |
| Norm and common-fill controls | analysis/additional_controls/reference | recompute_controls.py + semantic.py; 288 rows |
| Parent interaction and descriptive diagnostics | Original daily matrices | analyze_addendum.py + verify_addendum.py |
| Persistence baseline absolute scores | baseline_daily_errors.parquet | verify_addendum.py |
| Current empirical figures | Reference contrasts, daily matrices, figure CSV | present_current.py |

The root run_review.py performs these steps in order with a new output directory. Individual command lines are in its short source. It keeps stdout/stderr and verification records. A failed comparison must be investigated, not silently tolerated.

Counts, masks, seeds, sites and pairing remain as originally encoded. Bootstrap intervals condition on fitted models/sites and observed dates; they are not geographical-population intervals. Separate families and post-observed amendments are disclosed in docs/CLAIMS_AND_LIMITATIONS.md. Plan files under revision are explanatory provenance only, not runnable training entry points in this distribution.

Earlier results/tables and results/figure_data CSVs are unchanged reference exports. Their presence enables inspection and Figure 3 reconstruction but is not a claim that this compact runner recreates their original raw-prediction audit. Likewise a supplied acceptance record may refer to excluded full evidence; PACKAGE.json alone defines the included file set.

The manuscript's earlier full compact supplement ZIP and its SHA remain a separate artifact. Do not replace that submission attachment with this GitHub transport while retaining its old SHA.
