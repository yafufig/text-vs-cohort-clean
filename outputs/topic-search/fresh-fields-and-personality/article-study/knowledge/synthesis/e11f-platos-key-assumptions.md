---
title: "E11f — assumptions of "Plato's key" for people (code; real data not yet obtained)"
type: synthesis
status: draft
author: llm
created: 2026-12-05
sources: ["e11f_platos_key.py", "e11f_text_states_gpu.py", "input/ideas/text-vs-cohort-plan-v3.15.md"]
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# E11f Assumptions (tested only on dummy data)

| Check | Expectation | Obtained (dummy data / tiny models) | Result |
|---|---|---|---|
| Matrix diagonal: key R→R = identity, share = 1 | |share − 1| ≈ 0 | 8·10⁻¹⁵ (C), 3·10⁻¹⁶ (history) | confirmed |
| Zero donor (noise without people signal) → share ≈ 0 | ≈ 0 | 0.00 (C, last layer) | confirmed |
| Key on shuffled correspondence of fitting people | share ≤ 0 | −0.13 … −0.06 | confirmed |
| Recipient without signal: denominator (MSE_P1 − MSE_own) ≈ 0 | share undefined | share 10⁴, CI contains 0 → marked "n/a" | confirmed (flag works) |
| PCA "up to 256" with 200 fitting people | k = min(256, rank) | k = 199 (rank of centered matrix ≤ 199) | accounted for; key estimated on 200 points in 199 dimensions — risk of overfitting (see key_resid_fit vs key_resid_eval, sensitivity k = 64, 16) |
| Adapter with zero lora_B | error, file not written | RuntimeError, no npz | confirmed |
| Adapter with keys `.language_model.` | loader AutoModelForImageTextToText | chosen as such; sum|lora_B| = 68.0 > 0 | confirmed |
| Text states e11f = e11e for one model | match | on machine: comparison e11f‑Qwen3.5‑9B with e11e‑Qwen3.5‑9B (section checks) | not tested (no torchvision locally; tested on real data) |
| Independence of units | people independent | one random permutation of IPIP archive | accepted by construction |

Not tested by code: normality not required (people bootstrap); share is a ratio, unstable with small denominator — therefore group share is calculated as a combined ratio of sums, and median is derived over 20 splits.
