# Reproducing the comparisons

Run `python reproduce.py --out ../pv_results` from the repository root with the [pinned dependencies](../requirements-analysis.txt). The runner verifies both sets of inputs, uses a new working directory and records completion in `verification.json`. The [results map](RESULTS_MAP.md) links each analysis to its scientific question.

## Original cohort comparisons

`python run_review.py --out ../pv_review_check` restores the original data matrices, checks the reference values and renders the earlier plots. Use a fresh directory. The inputs come from the three `reviewer_data_*.zip` files. The output includes `REVIEW_VERIFICATION.json`.

| Question | Source under the restored materials directory | Check |
|---|---|---|
| How do readout, position, gap timing and transfer affect error? | `analysis/readout_study/` | 432 contrasts covering the original diagnostics and three-site PVDAQ evaluation |
| Does matching vector lengths or changing the filling rule alter the comparison? | `analysis/additional_controls/` | 288 contrasts and independent coefficient checks |
| How does the training readout affect newly fitted heads? | `analysis/review_addendum/` | Six interaction estimates for two datasets and three block lengths |
| How do the models compare with persistence? | Daily baseline errors in the restored materials | Paired errors on matched daylight outcomes |

The statistical summaries condition on fitted models and observed sites. The four Holm families are defined in Supplementary Table S1. Estimates derived from overlapping sites and periods share observations.

## Additional comparisons

The repository includes the [public statistical archive](../PV_Revision_Analysis_public.zip). To recalculate only these results, extract it to a fresh directory and run `python -I -B run_all.py` from inside that directory using Python 3.12 and NumPy 2.3.5. The script verifies hashes, reruns the analyses and compares the regenerated CSV values with the supplied versions. Keep the archive intact for repeat runs.

The archive includes the seven expanding windows, the transfer between the two PVDAQ periods, comparisons with complete forecasters, both daylight gap populations, the later test at site 9068 and the recorded timing samples. The stored implementation excerpts depend on the training environment and are included for inspection.

## Rebuilding the article figures separately

After restoring the original materials with `run_review.py`, extract the additional archive next to `pv_review_check`. In that extracted directory, using the same plotting environment, run

```bash
python render_readout.py --materials ../pv_review_check/materials --out ../pv_article_plots
```

The root `reproduce.py` command already performs these steps. The two schematic figures are provided with the manuscript source.
