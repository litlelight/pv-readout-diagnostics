# Claim-to-evidence map

| Question | Evidence | Permitted interpretation |
|---|---|---|
| Does Last improve on Mean at short horizons? | Original paired analyses and PVDAQ MR/Patch comparisons | Direction recurs within tested configurations; no universal model ranking. |
| Does a contrast persist without encoder retraining? | E1, 60 fresh heads on 20 frozen parents | Conditional readout effects; BR-PVGen Mean-parent contrast crosses zero. Different significance labels do not test a parent interaction. |
| Is the latest encoded location uniquely best? | E2, five fixed Random configurations | Not established on BR-PVGen. Random performance is averaged; predictions are not ensembled. |
| Is there differential recent-input sensitivity? | E3, operational/fixed-statistics/statistics-only interventions | Positive recent-minus-previous-day sensitivity contrast for Last relative to Mean. Mask changes, endpoint filling and distribution shift preclude exclusive causal attribution. |
| Does cross-site transfer amplify the readout effect? | E4 source-target interaction | Not established. BR-PVGen global common dates are absent; its exploratory pairwise seven-day CI/p are withheld (724/9999 invalid draws). |
| Does external evidence recur? | E5 PVDAQ, 40 formal fits | Four MR/Patch primary contrasts retain direction under 1/3/7-day blocks with Holm4. Only three target sites and one chronological split. |

E1–E4 are exploratory on previously examined datasets. E5 is an additional quality-informed external cohort, not a claim of retrospective preregistration. Temporal intervals condition on fixed sites, seeds, masks and periods; they do not infer a geographic population or predict individual future power intervals.

PVDAQ quality eligibility uses availability in train/validation/test, not target model errors. Its one-bin input embargo makes the newest retained input-bin end 30 minutes before the first predicted-bin end. Post-change legacy unit interpretation is supported by channel equations and raw magnitudes, not explicit dated provider calibration records.

## Disclosed amendments

1. E4 adds a pairwise common-date estimator after the global BR-PVGen calendar was found empty. Original non-estimability is retained.
2. One Pathformer source-tuning LR 0.001 attempt diverged and was classified ineligible after observation. It contributes no partial score and remains excluded.
3. Formal Pathformer seed 7 failed because expert-combination float32 exponentiation overflowed. An overflow-only stable weighted log-sum-exp fallback was validated. Two earlier finite formal fits remain; three required fresh attempts use the guarded implementation. LR, seed, architecture and data are unchanged. Post-overflow trajectory equality is not claimed, and the full tuning grid was not rerun under the repair.
4. Independent CPU/GPU prediction verification adds a same-GPU reload and non-fastpath cross-device comparison while retaining the original checks. Training predictions were not replaced.

Source files and reports under the historical directories document each amendment. Synthetic test fixtures are excluded from scientific result counts.


## Additional controls in this distribution
The 40 norm-matched heads and 20 common-one-sided-fill fixed-model evaluations are complete. See `analysis/additional_controls/README.md` and its reference results. Figure `figure07_additional_controls` and tables `controls_unisolar`, `controls_br_pvgen`, `norm_absolute`, `matched_fill_absolute` are rebuilt by `present_controls.py`. The original analyses remain unchanged; the 12 new short-band contrasts form their own exploratory family per block setting.

## Findings from the accepted controls

At seven-day blocks, normalized short-band Last-minus-Mean nRMSE is -0.04955 and -0.02188 for UNISOLAR Last/Mean parents, -0.02894 and -0.00065 for BR-PVGen Last/Mean parents. The first three effects remain negative with Holm12 p=0.0012 across all three block lengths; BR-PVGen's Mean-parent contrast remains inconclusive (seven-day Holm12 p=0.4816). Norm-minus-raw interactions are not universally zero: both BR-PVGen interactions are distinguishable at seven-day blocks. UNISOLAR's Mean-parent interaction has Holm12 p=0.0366, 0.1140 and 0.1194 at one-, three- and seven-day blocks, respectively; it is not robust across block settings.

Under common one-sided filling, differential recent-minus-previous-day sensitivity (Last minus Mean) is +0.05617/+0.22960 for UNISOLAR and +0.02923/+0.05406 for BR-PVGen (one-/four-hour gaps). All four operational effects remain positive at all block settings, with Holm12 p=0.0012. These are common-fill effects, not the smaller new-minus-old fill-rule interactions.

The controls weaken post-readout vector norm and reconstruction-rule asymmetry as sole explanations. They do not establish universal Last optimality, equalized feature geometry, a physical causal mechanism or general robustness to missing input. The aggregate Last error exceeds Mean after recent gaps; the reversal is not uniform across fitting seeds. The current presentation script exports all seed-level absolute differences. All additional tests remain exploratory and conditional on the observed sites, dates and fitted seeds.

## Essential-distribution scope
Historical implementation directories and old presentation helpers mentioned above are retained in the full R4 archive, not this essential subset. The current executable entry point here is run_review.py; Figures 3–8 use present_current.py.
