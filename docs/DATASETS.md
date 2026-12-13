# Dataset Access, Layout, Licenses, and Checksums

## 1. UNISOLAR

**Canonical download used for the study**  
https://www.kaggle.com/datasets/cdaclab/unisolar

**Dataset project page**  
https://github.com/CDAC-lab/UNISOLAR

**Dataset paper**  
S. Wimalaratne et al., “UNISOLAR: An Open Dataset of Photovoltaic Solar Energy Generation in a Large Multi-Campus University Setting,” HSI 2022. DOI: https://doi.org/10.1109/HSI55341.2022.9869474

**License shown by the dataset distributor**  
CC BY-NC-SA 4.0. Do not copy the raw dataset into this repository.

### Files required by the paper experiments

Only these three UNISOLAR files are required:

| File | Expected SHA-256 |
|---|---|
| `Solar_Energy_Generation.csv` | `F3D7101A39D6E754E1312708916CE62676DE643AD2BF257430FF2FBB6934A183` |
| `Solar_Site_Details.csv` | `6D7691DF83245D054EECEAB4E1BC749E8C30B2790B7CECD32091BF923CAA0B05` |
| `Monthly_Summary_Solar.csv` | `6DC0BABA85ADDC1B8F1393DDD4702E140CD6321C779C52F5D35BBA87163A8BCB` |

The weather CSV is **not used** by the historical-PV-only forecasting experiments.

### Expected local layout

```text
experiments/unisolar/raw/unisolar/unisolar/
├── Solar_Energy_Generation.csv
├── Solar_Site_Details.csv
└── Monthly_Summary_Solar.csv
```

---

## 2. BR-PVGen

**Canonical record**  
https://doi.org/10.5281/zenodo.21511487

**Zenodo page**  
https://zenodo.org/records/21511487

The Zenodo record describes 51 PV plants at 15-min resolution and distributes metadata, inverter, and meteorological archives. The paper uses only the metadata file and inverter active-power archive.

**License on Zenodo**  
CC BY 4.0.

### Files required by the paper experiments

| File | Expected SHA-256 in the frozen protocol |
|---|---|
| `BR-PVGen_inverter.zip` | `58EC09C4DA8E8D61659BDA5DD9DB5FE27EBAEA7BC547117464E910B7AAF902C6` |
| `BR-PVGen_metadata.csv` | `BA45F4DFB557BBFCA37C3EE16C8B7D2A5F0AEC9FAD4E6B6774BE760C4852237C` |

The canonical Zenodo record additionally reports MD5 checksums. If the upstream record is versioned in the future, use the manuscript-associated record/version and verify against the SHA-256 values above before reproducing the frozen study.

### Expected local layout

```text
experiments/br_pvgen/raw/br_pvgen/
├── BR-PVGen_metadata.csv
└── BR-PVGen_inverter/
    ├── PS_001.csv
    ├── ...
    └── PS_051.csv
```

The study uses the version 1 inverter field `total_active_power_w` in watts, excluding provider-flagged interpolations. The time grid does not establish when an aggregate reached an operator. See the [dataset paper](https://doi.org/10.1109/ACCESS.2026.3744444).

## 3. PVDAQ

The US Photovoltaic Data Acquisition records are distributed through the [Open Energy Data Initiative](https://data.openei.org/submissions/4568), [DOI 10.25984/1846021](https://doi.org/10.25984/1846021). The analysis uses the seven eligible systems described in Supplementary Table S2. Four provide fitting and validation data. Three serve as targets.

For the 2020 analysis at site 9068, the archive supplies the channel, capacity, eligibility criteria, source fingerprint and timing conventions in `records/holdout/protocol.json`. The date-block calculations use daily aggregate statistics.

## Using the data

Provider access terms apply to the original datasets. The layouts above document the source data used for training. The statistical reproduction commands require only the files already in this repository.
