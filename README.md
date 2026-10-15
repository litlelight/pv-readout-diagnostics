# PV readout diagnostics: essential reviewer materials

**Temporal Readout and Recent-Context Sensitivity in Photovoltaic Forecasting: A Controlled Cross-Site Study**

Scientific version: PV-READOUT-20261015-R4. Distribution scope: essential analysis reproduction.
Project: https://github.com/litlelight/pv-readout-diagnostics

## Quick start

At the downloaded repository root, install the four pinned analysis dependencies in an isolated Python environment and run:

```sh
python -m pip install -r requirements-analysis.txt
python run_review.py --out ../pv_review_check
```

Choose a new output directory. This command verifies and extracts the three data ZIPs, recomputes the statistics, checks them against reference records, and renders Figures 3–8. No GPU, model fitting, external download, or access to authors' local folders is used. Completion is reported in `../pv_review_check/REVIEW_VERIFICATION.json`.

For a standard-library integrity check without installing analysis dependencies:

```sh
python restore_materials.py --verify-only
```

Keep the three data ZIPs compressed when uploading to GitHub. They are ordinary archives, not multipart fragments. The visible scripts and documents plus archives form one small reviewer distribution; do not upload the outer delivery ZIP itself. There is no requirement to pad the repository to 99 files.

## What can be independently reproduced

* 432 diagnostic/external contrast rows, 45 daily matrices, 9,999 paired circular block draws at each of 1, 3 and 7 days; separate Holm10/Holm4 families.
* 288 additional-control contrast rows, independent scientific coefficient checks and exploratory Holm12 families.
* Six parent-interaction rows, their fitted-seed effects, absolute input-intervention metrics, PVDAQ site/seed and leave-one-site-out summaries, and persistence baseline summaries from daily errors.
* Manuscript Figures 3–8 and the descriptive seed-ordering table. Existing earlier figure/table CSVs are provided for inspection; the new-analysis runner does not re-audit every legacy table from raw predictions.

All selected scientific scripts, matrices and numerical references are byte-identical to the preceding R4 distribution. `SOURCE_PROVENANCE.json` records those identities. Statistical precision and acceptance tolerances are unchanged. Generated output is separate from immutable supplied references.

## Scope and limitations

This is **analysis-level reproduction**, not an end-to-end raw-sensor-to-trained-model package. It includes daily squared-error sums, counts, masks/calendar identities and comparison coefficients required by the supplied statistical estimators. It excludes model weights, per-window predictions, complete provider raw datasets, historical queue/recovery scripts, redundant logs, environments, and manuscript/PPT/PDF files. Figures 1–2 are conceptual diagrams supplied with the paper, not empirical arrays to regenerate here.

The source-validation selection and scientific plans are supplied for interpretation. Historical paths and hashes inside original plans/reports remain provenance; referenced large files are not claimed to be included. Full training and prediction audit evidence is retained separately by the authors; contact details are in AUTHORS.md. See DATA_AVAILABILITY.md and docs/REVIEW_SCOPE.md.

These conditional, exploratory findings do not establish universal Last optimality or a physical causal mechanism. The original unavailable BR-PVGen global-domain effect and invalid-draw handling remain in the reference record. No negative or inconclusive results have been removed to reduce this package.

Local verification does not establish remote publication. Record the actual GitHub commit only after a successful upload.
