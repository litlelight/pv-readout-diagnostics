# Data and code availability

The repository supplies the daily error sums, counts, calendar indices, masks, comparison information and reference results needed for statistical reproduction. See [dataset sources](docs/DATASETS.md), [the analysis guide](docs/REVIEW_SCOPE.md) and [the results map](docs/RESULTS_MAP.md).

## Original analyses

The [October snapshot](https://github.com/litlelight/pv-readout-diagnostics/tree/737f5c4e5a69698201bc2967669a58c401b5fd68) is the original version cited in the article. The three ZIP files are the same as in that snapshot. The root metadata and documentation describe the current study. `PACKAGE.json` supplies file sizes and SHA-256 values.

## Additional analyses

[PV_Revision_Analysis_public.zip](PV_Revision_Analysis_public.zip) contains the public counterpart of the supplementary analysis archive. Its README maps the statistical inputs and code to Sections S12–S15. The public archive removes the journal tracking identifier from the rolling-origin protocol and updates the accompanying documentation and checksums. The original parent hash remains in the historical record. The archived numerical files, analysis scripts and temporal holdout protocol are unchanged.

The supplement and public archive therefore have different file hashes. The public file's SHA-256 is `3ca26700af6b2a0332ce96e5691fee4e9fcacac548a3b4d1ab79cb41b0b61ca5`. The SHA-256 of the supplementary analysis archive is `0e5148a99eba49a226361d487cb9b7f607e40748862d1ef07b3a3f186df6b2c0`.

## Access to additional research materials

The released summaries support paired resampling and recalculation of the reported statistics. They do not permit reconstruction of individual forecasts or training new models. Raw sensor series are available from their providers under the applicable terms. The full training environment, trained weights and individual forecast traces are outside this distribution. Requests for these materials can be directed to the [corresponding author](AUTHORS.md), subject to the relevant data agreements.

The authors retain the two original evidence archives described in the [earlier availability statement](https://github.com/litlelight/pv-readout-diagnostics/blob/737f5c4e5a69698201bc2967669a58c401b5fd68/DATA_AVAILABILITY.md). Historical hashes can identify excluded research files. The current distribution includes only the files listed in its manifest.
