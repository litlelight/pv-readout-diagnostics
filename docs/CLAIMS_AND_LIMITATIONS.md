# Interpreting the results

The study separates the effect of the readout used to train an encoder from the effect of fitting a new head to the frozen representation. The comparisons use the same target outcomes within each condition. All differences below are in normalized root mean squared error unless stated otherwise.

## Representation and position

On BR-PVGen the short-band Last-minus-Mean difference was −0.00614 after end-to-end training. Newly fitted heads gave −0.03039 on a Last-trained encoder and −0.00040 on a Mean-trained encoder. The paired interaction was −0.02999. The UNISOLAR interaction was −0.02842. The intervals measure uncertainty in the signed interaction. Changes in the size of each head's error are descriptive.

Matching branch vector norms left three of four intervals below zero. On BR-PVGen, Last had no clear advantage over the average score of five fixed position configurations after adjustment. The analysis averages errors across configurations. It does not combine their predictions.

## Missing observations and forecast lead

Removing the latest hour changed the average ranking of Last and Mean in both cohorts. In the subset with four readings in each daylight window, the contrast moved from −0.03320 to +0.02030 on UNISOLAR and from −0.00645 to +0.01816 on BR-PVGen. Four of five training seeds reversed in each cohort. A previous-day gap leaves different observations available for reconstruction. These comparisons cannot identify a physical cause of the power changes.

Model rankings depend on the forecast lead. In November–December 2021 on UNISOLAR, Last minus persistence was +0.01016 at the first step and −0.02488 across the first four steps. On BR-PVGen, a 12.00 kW difference between Last and Mean measures the change in plant-averaged forecast error. Estimating financial savings would require a decision rule and cost data.

## Sites, seasons and uncertainty

The initial representation and input analyses followed inspection of the UNISOLAR and BR-PVGen results. For the four statistical families, Holm adjustment covers the specified comparisons within each block length. It does not account for choosing follow-up questions after inspecting outcomes.

On BR-PVGen, no date covered all source and target sites. In the subsequent pairwise analysis, 724 of 9,999 seven-day draws lacked the required coverage. The interval and test were withheld.

The rolling evaluation uses seven retrospective origins and 19 distinct target sites. It includes 105 model fits for evaluation plus 33 tuning fits. For April–June 2025 in Brazil, 9,854 draws met the coverage rule, below the 9,900 threshold. The point estimate remains available. In May–June 2019 Last trailed persistence and Pathformer at all three PVDAQ sites.

The 2020 evaluation at site 9068 tests one comparison specified locally before scoring that period. It includes 17,605 matched daylight target times. The site was part of the earlier cohort. This result concerns temporal transfer at that site. The other analyses remain exploratory.

## Inference cost

Summaries of 11,200 timed calls describe a particular GPU, workload and implementation. The runner recomputes the statistics from recorded samples. Repeating the hardware measurements requires the models and the benchmark environment.
