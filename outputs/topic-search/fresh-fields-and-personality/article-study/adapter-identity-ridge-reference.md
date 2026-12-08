<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R1. How much "item — response" association a simple competitor extracts

Version 1.0, fixed on December 4, 2026 before any calculation of this value on test people. This is a separate version of analysis on top of the [frozen confirmation](adapter-identity-confirmation.md). Test responses for Twin, HEXACO, IPIP and 100NP were already reviewed during confirmation. Therefore, R1 is a re-analysis of already open data, not an independent confirmation.

## Why

Aggregation cross-check showed that ridge on response history wins in centered assignment over ridge on histograms of scales and directions. On IPIP‑1 0.135 versus 0.054, on 100NP 0.145 versus 0.061. The LoRA increment over permutation there is 0.041 and 0.055. The primary metric of the article answers the question of whether the adapter preserves the association of the response with the item. The reader needs a reference point: how much such association is available in the same history of a linear model trained on other people. The validation pilot already gave such a value for ridge on Twin (0.126 before centering, [protocol](adapter-identity-protocol.md)), but the confirmation report does not contain it.

## Definitions

Corpora and models from confirmation: Twin (97 pairs), HEXACO T1→T2 (52 pairs), IPIP‑1 and IPIP‑2 (800 pairs each), 100NP T1→T2 (122 pairs). People, histories, target items, pairs and bootstrap samples are reproduced by the code `evaluate` from [adapter_identity_lora.py](adapter_identity_lora.py) with the same seeds.

- **R1a, primary metric.** Ridge (`alpha=30`, feature standardization) is trained on true histories and target responses of training people. We apply the same trained ridge to the true history of a test person and to their eight permutations within scale and direction. The permutations match the LoRA permutations because generator `1974` undergoes the same call order. The metric is the centered assignment gain for the true history minus the same metric for the mean prediction over permutations. This is a direct analog of the LoRA increment: the trainable part remains unchanged; only the pairing of the response to the item in the input is corrupted.
- **R1b, secondary metric.** Ridge is trained and applied in a world without pairing: training and test histories are shuffled within scale and direction. Eight independent permutations are used, and predictions are averaged. The metric is the centered gain of the true ridge minus this metric.
- **R1c, pairwise comparison with LoRA.** We re-run the frozen Qwen3‑0.6B code on IPIP‑1, IPIP‑2, and 100NP and save the pairwise values locally in `work/`. First, we verify reproduction of the published aggregates: the centered increment must match the saved value within 1e‑3. Then we compute the pairwise difference "ridge increment (R1a) minus LoRA increment" using the same bootstrap of 10,000 sample pairs.

Intervals, as in confirmation, are conditional on trained models, histories, and matching. For Twin and HEXACO, we perform only R1a and R1b: their LoRA results were not included in the confirmation.

## How to read the result

- If in R1c the lower bound of the pairwise interval is above zero in at least two of the three corpora (IPIP‑1, IPIP‑2, 100NP), and the point estimates in all three are positive: in the manuscript we write that the adapter extracts less from genuine pairings than ridge on the same items with access to other people.
- If R1c intervals include zero: we write that the difference in extraction of pairings between LoRA and ridge is not distinguished with this precision, and we report which differences the intervals allow.
- If the upper bound is below zero in at least two corpora: the adapter extracts more pairings than ridge. In the manuscript, this is presented as an observation on already unsealed data requiring a new test.
- If reproduction in R1c does not match the published aggregate by more than 1e‑3: we stop, record the discrepancy, and do not use R1c until the cause is determined.

No outcome of R1 changes the decision of the frozen confirmation. R1 changes only the interpretation: what exactly a positive LoRA increment means relative to information already available in the data.
