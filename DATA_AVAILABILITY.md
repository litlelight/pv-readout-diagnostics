# Data and evidence availability

This release redistributes code, metadata, daily sufficient statistics and reference numerical results for reviewer inspection. It does not redistribute complete provider raw sensor records. See `docs/DATASETS.md` for UNISOLAR and BR-PVGen sources and their terms. PVDAQ public records are distributed through NREL/Open Energy Data Initiative: https://data.openei.org/submissions/4568 (DOI https://doi.org/10.25984/1846021). Original acquisition URLs and SHA256 records accompany the PVDAQ metadata.

The reconstructed `analysis/readout_study/` folder permits CPU-only recomputation of all 432 numerical new contrast rows, including invalid-draw handling and Holm adjustments. The unavailable original global BR-PVGen domain effect remains in the reference record. Daily sums are sufficient for these metrics; they do not recreate individual-window predictions or allow new model training by themselves.

## Separate full experiment evidence archive

- Filename: `PV_Direction2_Full_Evidence_20261014.zip`
- SHA256: `0ea8d46d823b3fc61f7264d46fd291f7194956131ee2322bba9de4c32bc9e8eb`
- Size: 8,803,230,553 bytes; 3,477 members.
- Original independent acceptance: `revision/artifacts/mechanism_direction2_delivery_20261014/independent_package_acceptance.json`.

The archive includes original model weights, per-window predictions, daily artifacts, failed attempts, diagnostic evidence and frozen implementation sources. It is retained by the authors and is not included in this compact GitHub upload or asserted to have a public archival DOI. It does not contain a complete redistribution of provider raw training data. Requests for those larger experiment outputs can be directed to the corresponding author listed in `AUTHORS.md`.

In-package original acceptance reports retain hashes for both included and excluded evidence. An included acceptance report is not a claim that every file it references is present; `PACKAGE.json` in the upload distribution defines the actual compact payload.

## Additional-control evidence archive

- Filename: `PV_Additional_Controls_Corrected_20261015.zip`
- SHA256: `2260bf65a6c003954f94924b1748e59072a30f253d4afe27039cc73ce9c72d13`
- Size: 9,371,176,190 bytes; 2,498 scientific members independently checked against original-file SHA256, CRC and size.
- Acceptance: `revision/artifacts/mechanism_controls_statistics_v4_20261015/delivery/independent_package_acceptance.json`.

This separately retained archive contains the forty new normalized heads, twenty fixed-model control evaluations, required original comparisons, prediction/daily evidence, source and acceptance records. Canonical statistics are under `mechanism_controls_statistics_v4_20261015/statistics`. Earlier incorrect control statistics are retained only as explicitly superseded provenance. The compact release supplies the corrected 288-row reference and its sufficient-statistic matrices, not this 9.37 GB archive or complete provider data. The earlier direction-two archive above remains a separate accepted evidence collection.
