---
title: "E11 — verification of assumptions of the platonic kernel of items (local)"
type: synthesis
status: draft
author: llm
created: 2026-12-05
sources: ["e11_platonic_kernel.py", "e11-platonic-kernel.json", "input/ideas/text-vs-cohort-plan-v3.8.md"]
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Verification of assumptions (E11, subcommand `local`)

| Verification | Expectation | Obtained | Result |
|---|---|---|---|
| A1: item texts load_ipip(offset 0) = load_ipip(offset 10800) = `work/t5/inputs.npz` | match | match (sha256 9d853b7f…) | yes |
| A1: sha256 `work/r7/emb-*.npy` = records in adapter-identity-r7-ipip4.json | match | nli and qwen match | yes |
| A1: embedding rows follow the order of load_ipip (domain block structure versus 1,000 permutations) | z ≫ 0 | nli z = 5.8, qwen z = 16.6, p = 0.001 | yes |
| A2: IPIP‑4 (training people) and IPIP‑1 (test) do not overlap | ranges [10800, 14400) and [0, 3600) of one permutation | do not overlap (by construction) | yes |
| A4: zero calibration of mutual‑kNN | k/49 (0.061; 0.102; 0.204) | 0.061; 0.101; 0.203 | yes |
| K_people, K_ref: undefined correlations | 0 | 0 / 0 | yes |
| CKA on |K_ref| (not necessarily PSD) | min. eigenvalue ≥ 0 | 0.183 (K_ref: 0.217) | yes, both PSD |
| A5: E11b, undefined r at N = 5 | — | on average 20.7 pairs per subsample → 0; at N ≥ 10 — 0 | accounted for (replaced with 0) |
| A3: percentile bootstrap of people | CI contains the point | at the RSA/CKA ceiling the point is above the CI: bootstrap with repeats shifts similarity downward | assumption violated for the ceiling: CI of the ceiling is only descriptive |

Not tested by code: homogeneity of the IPIP‑1 and IPIP‑4 population (one random permutation of one archive — accepted by construction).
