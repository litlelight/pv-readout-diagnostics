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

You can use:

```bash
python scripts/download_unisolar.py
```

The script requires a working Kaggle CLI account/credential setup and will copy the three required files into the exact frozen-code layout.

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

Use:

```bash
python scripts/download_brpvgen.py
```

The script downloads the two required files from the Zenodo record, verifies SHA-256, and extracts the inverter archive.

---

## 3. Why raw data are omitted from GitHub

- Dataset licensing remains with the original providers.
- The raw archives are large and unnecessary for source-code distribution.
- Reproducibility is improved by recording canonical download locations plus frozen checksums rather than silently redistributing copies.
