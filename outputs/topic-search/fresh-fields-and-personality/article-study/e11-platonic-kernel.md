---
title: "E11 — Platonic core of items (exploration by amendment v3.8)"
type: analysis
generated: 2026-12-05 01:53:48
status: exploratory
author: llm
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# E11 — Platonic core of items

Amendment: `input/ideas/text-vs-cohort-plan-v3.8.md` (registered before calculations). Script: `e11_platonic_kernel.py`; aggregates: `e11-platonic-kernel.json`; figure: `figures/e11-alignment.png`. Everything is descriptive, no verdicts; IPIP‑5 is not used.

## Connection with the Platonic Representation Hypothesis (PRH)

Huh, Cheung, Wang, Isola (2024) claim that representations of different models converge to a common statistical model of reality, and measure kernel similarity via mutual‑kNN. Here "reality" is the kernel of joint responses of people to 50 IPIP‑50 items (K_ref, 1,600 test IPIP‑1), model — cosine kernel of item texts. The mutual‑kNN metric repeats `platonic-rep/metrics.py` (k nearest neighbors by each kernel excluding the object itself, mean |intersection|/k). Null — 1,000 permutations of item labels (seed 1111), CI — bootstrap of people K_ref (1,000, seed 4242). Expected value of mutual‑kNN under random labels = k/49 (k = 5: 0.102; observed null mean 0.101).

Families: **signed** — comparison with K_ref as is; **|r|** — with |K_ref| (for correlation-estimate kernels — people and R5 — the modulus is taken; cosine kernels without changes). The cosine kernel of texts does not know the item key ("I am the life of the party" and "I talk little" are close in meaning and opposite in responses), therefore the signed family for texts is a priori more difficult; |r| is their fair comparison.

## Assumption checks

| Check | Result |
|---|---|
| IPIP‑1 item texts = IPIP‑4 = `work/t5/inputs.npz` | True / True |
| sha256 of embeddings = r7 records | nli: True, qwen: True |
| Order of embedding rows (domain block structure vs permutations) | nli-roberta-large: z = 5.8, p = 0.000999, qwen3-embedding-0.6b: z = 16.6, p = 0.000999 |
| Undefined correlations in K_people / K_ref | 0 / 0 |
| Min. eigenvalue K_ref / |K_ref| (CKA on non‑PSD kernel — descriptive) | 0.217 / 0.183 |
| E11b: undefined r on subsample (N = 5, 10) | 20.70, 0.00 (replaced with 0) |

## E11a/E11b — similarity with K_ref and N‑equivalent (embeddings; registered variant — raw cosine)

| Kernel | Family | mutual‑kNN k=5 [95% CI people] | null q95 | RSA [CI] | null q95 | CKA [CI] | null q95 | N_eq (kNN5 / RSA / CKA) |
|---|---|---|---|---|---|---|---|---|
| **K_people (2,000) — ceiling** | signed | 0.896 [0.836, 0.896] | — | 0.964 [0.914, 0.945] | — | 0.990 [0.976, 0.983] | — | 2000 / 2000 / 2000 |
| **K_people (2,000) — ceiling** | abs | 0.892 [0.812, 0.880] | — | 0.888 [0.788, 0.846] | — | 0.986 [0.969, 0.977] | — | 2000 / 2000 / 2000 |
| nli-roberta-large | signed | 0.468 [0.440, 0.480] | 0.140 | 0.520 [0.486, 0.534] | 0.052 | 0.671 [0.655, 0.679] | 0.310 | 50 (≈20) / 20 (≈17) / 20 (≈16) |
| nli-roberta-large | abs | 0.304 [0.276, 0.320] | 0.140 | 0.156 [0.128, 0.172] | 0.049 | 0.484 [0.473, 0.491] | 0.348 | 20 (≈11) / 10 (≈9) / 20 (≈10) |
| qwen3-embedding-0.6b | signed | 0.456 [0.432, 0.468] | 0.140 | 0.225 [0.204, 0.238] | 0.047 | 0.593 [0.581, 0.598] | 0.437 | 20 (≈19) / <=5 / 20 (≈11) |
| qwen3-embedding-0.6b | abs | 0.464 [0.428, 0.468] | 0.140 | 0.347 [0.307, 0.365] | 0.060 | 0.771 [0.760, 0.775] | 0.495 | 50 (≈27) / 50 (≈27) / 50 (≈39) |
| nli-roberta-large|centered | signed | 0.488 [0.460, 0.500] | 0.140 | 0.527 [0.494, 0.541] | 0.051 | 0.671 [0.656, 0.679] | 0.309 | 50 (≈23) / 20 (≈17) / 20 (≈16) |
| nli-roberta-large|centered | abs | 0.312 [0.292, 0.332] | 0.144 | 0.167 [0.142, 0.186] | 0.047 | 0.495 [0.484, 0.502] | 0.348 | 20 (≈11) / 10 (≈10) / 20 (≈11) |
| qwen3-embedding-0.6b|centered | signed | 0.464 [0.440, 0.480] | 0.140 | 0.257 [0.237, 0.269] | 0.049 | 0.596 [0.584, 0.601] | 0.437 | 20 (≈20) / <=5 / 20 (≈11) |
| qwen3-embedding-0.6b|centered | abs | 0.492 [0.452, 0.496] | 0.140 | 0.375 [0.337, 0.394] | 0.046 | 0.770 [0.757, 0.774] | 0.494 | 50 (≈31) / 50 (≈31) / 50 (≈39) |

CI ceiling — bootstrap of both cohorts. Bootstrap similarity intervals are shifted downward (repeated people add noise and weaken similarity), so the point estimate of the ceiling may lie at the upper bound or above the CI — this is an artifact of the percentile interval, not an error. N_eq — the smallest grid N where the median K_N ≥ model similarity; in parentheses — descriptive log-linear interpolation between grid points. `|centered` — descriptive variant (centering features across 50 items before cosine; removes anisotropy).

### N-equivalent curve (median similarity K_N with K_ref across 200 subsamples, signed family)

| N | mknn3 | mknn5 | mknn10 | rsa | cka |
|---|---|---|---|---|---|
| 5 | 0.200 [0.100, 0.300] | 0.256 [0.156, 0.360] | 0.350 [0.248, 0.474] | 0.301 [0.108, 0.515] | 0.419 [0.265, 0.575] |
| 10 | 0.300 [0.200, 0.414] | 0.348 [0.236, 0.496] | 0.428 [0.316, 0.542] | 0.417 [0.244, 0.593] | 0.569 [0.440, 0.690] |
| 20 | 0.427 [0.327, 0.540] | 0.464 [0.372, 0.568] | 0.510 [0.436, 0.610] | 0.556 [0.421, 0.689] | 0.715 [0.630, 0.781] |
| 50 | 0.587 [0.487, 0.673] | 0.620 [0.544, 0.692] | 0.624 [0.560, 0.686] | 0.707 [0.602, 0.786] | 0.850 [0.805, 0.880] |
| 100 | 0.687 [0.613, 0.753] | 0.716 [0.660, 0.776] | 0.702 [0.650, 0.742] | 0.795 [0.722, 0.843] | 0.914 [0.892, 0.930] |
| 200 | 0.767 [0.707, 0.813] | 0.796 [0.740, 0.832] | 0.766 [0.728, 0.800] | 0.867 [0.825, 0.895] | 0.952 [0.941, 0.960] |
| 500 | 0.827 [0.787, 0.860] | 0.856 [0.824, 0.884] | 0.828 [0.802, 0.852] | 0.925 [0.907, 0.938] | 0.977 [0.972, 0.981] |
| 2000 | 0.867 [0.867, 0.867] | 0.896 [0.896, 0.896] | 0.884 [0.884, 0.884] | 0.964 [0.964, 0.964] | 0.990 [0.990, 0.990] |

The same, family |r|:

| N | mknn3 | mknn5 | mknn10 | rsa | cka |
|---|---|---|---|---|---|
| 5 | 0.140 | 0.192 | 0.284 | 0.095 | 0.294 |
| 10 | 0.233 | 0.292 | 0.368 | 0.172 | 0.477 |
| 20 | 0.353 | 0.408 | 0.470 | 0.292 | 0.645 |
| 50 | 0.513 | 0.580 | 0.637 | 0.467 | 0.819 |
| 100 | 0.627 | 0.688 | 0.748 | 0.588 | 0.896 |
| 200 | 0.707 | 0.764 | 0.826 | 0.699 | 0.940 |
| 500 | 0.800 | 0.842 | 0.890 | 0.805 | 0.970 |
| 2000 | 0.893 | 0.892 | 0.934 | 0.888 | 0.986 |

### Inter-model similarity (PRH kernel)

nli‑roberta‑large ↔ Qwen3‑Embedding‑0.6B: mutual‑kNN k=5 = 0.452 (null q95 0.140), RSA = 0.414 (null q95 0.067), CKA = 0.686 (null q95 0.350).

## E11d — kernel similarity and behavior (CSN target)

| X | kernel | kNN5 | RSA | CKA | C̃ | Δ to P4 |
|---|---|---|---|---|---|---|
| T0_text_ridge | qwen3-embedding-0.6b | 0.456 | 0.225 | 0.593 | -0.0025 | +0.073 |
| H9a_text_rule | qwen3-embedding-0.6b | 0.456 | 0.225 | 0.593 | -0.0022 | +0.271 |
| H9b_abdurahman | nli-roberta-large | 0.468 | 0.520 | 0.671 | +0.0179 | +0.302 |
| r3-4b-base | r3-4b-base|last | 0.196 | -0.014 | 0.310 | +0.0234 | +0.057 |
| t5-27b-perm | t5-27b-perm|last | 0.228 | 0.042 | 0.365 | +0.0169 | +0.040 |
| t5-27b-real | t5-27b-real|last | 0.220 | 0.043 | 0.366 | +0.0816 | +0.006 |
| t5-2b-perm | t5-2b-perm|last | 0.260 | 0.022 | 0.422 | +0.0026 | +0.053 |
| t5-2b-real | t5-2b-real|last | 0.260 | 0.022 | 0.422 | +0.0550 | +0.023 |
| t5-4b-perm | t5-4b-perm|last | 0.228 | 0.020 | 0.412 | +0.0003 | +0.053 |
| t5-4b-real | t5-4b-real|last | 0.228 | 0.020 | 0.412 | +0.0457 | +0.026 |
| t5-9b-perm | t5-9b-perm|last | 0.236 | 0.031 | 0.412 | +0.0021 | +0.049 |
| t5-9b-real | t5-9b-real|last | 0.232 | 0.031 | 0.411 | +0.0584 | +0.021 |
| t5-9b-rep | t5-9b-rep|last | 0.232 | 0.032 | 0.411 | +0.0570 | +0.028 |
| t5-hp-9b | t5-hp-9b|last | 0.224 | 0.029 | 0.411 | +0.0667 | +0.073 |

Spearman(kNN5, C̃) = -0.54, Spearman(kNN5, Δ to P4) = 0.37; n = 14, distinct kernels 13. descriptive; with < 6 points or < 4 distinct kernels rank correlation is not informative (T0 and H9-a use one kernel).

## Hidden states of LLM (GPU)

| Model | layer | kNN5 sign. [CI] | null q95 | RSA sign. | CKA sign. | kNN5 |r| | N_eq kNN5 / RSA / CKA |
|---|---|---|---|---|---|---|---|
| base-Qwen3-4B-Base | last | 0.192 [0.172, 0.204] | 0.140 | -0.013 | 0.312 | 0.204 | <=5 / <=5 / <=5 |
| base-Qwen3-4B-Base | mid | 0.264 [0.240, 0.272] | 0.136 | 0.079 | 0.319 | 0.260 | 10 (≈5) / <=5 / <=5 |
| base-Qwen3.5-2B | last | 0.256 [0.236, 0.268] | 0.140 | 0.021 | 0.420 | 0.268 | <=5 (≈5) / <=5 / 10 (≈5) |
| base-Qwen3.5-2B | mid | 0.368 [0.340, 0.376] | 0.140 | 0.112 | 0.512 | 0.340 | 20 (≈11) / <=5 / 10 (≈8) |
| base-Qwen3.5-4B | last | 0.228 [0.204, 0.240] | 0.140 | 0.020 | 0.410 | 0.248 | <=5 / <=5 / <=5 |
| base-Qwen3.5-4B | mid | 0.360 [0.336, 0.372] | 0.140 | 0.113 | 0.508 | 0.308 | 20 (≈11) / <=5 / 10 (≈8) |
| base-Qwen3.5-9B | last | 0.240 [0.220, 0.252] | 0.140 | 0.032 | 0.412 | 0.244 | <=5 / <=5 / <=5 |
| base-Qwen3.5-9B | mid | 0.372 [0.344, 0.380] | 0.140 | 0.124 | 0.490 | 0.312 | 20 (≈12) / <=5 / 10 (≈7) |
| base-Qwen3.6-27B | last | 0.220 [0.200, 0.236] | 0.136 | 0.043 | 0.365 | 0.212 | <=5 / <=5 / <=5 |
| base-Qwen3.6-27B | mid | 0.344 [0.316, 0.348] | 0.140 | 0.118 | 0.508 | 0.308 | 10 (≈10) / <=5 / 10 (≈8) |
| base-gemma-3-4b-pt | last | 0.220 [0.200, 0.232] | 0.140 | 0.045 | 0.451 | 0.232 | <=5 / <=5 / 10 (≈6) |
| base-gemma-3-4b-pt | mid | 0.288 [0.264, 0.296] | 0.136 | 0.080 | 0.335 | 0.252 | 10 (≈6) / <=5 / <=5 |
| r3-4b-base | last | 0.196 [0.176, 0.208] | 0.140 | -0.014 | 0.310 | 0.208 | <=5 / <=5 / <=5 |
| r3-4b-base | mid | 0.272 [0.244, 0.276] | 0.136 | 0.078 | 0.320 | 0.256 | 10 (≈6) / <=5 / <=5 |
| t5-27b-perm | last | 0.228 [0.208, 0.240] | 0.136 | 0.042 | 0.365 | 0.216 | <=5 / <=5 / <=5 |
| t5-27b-perm | mid | 0.348 [0.320, 0.356] | 0.140 | 0.117 | 0.510 | 0.316 | 10 (≈10) / <=5 / 10 (≈8) |
| t5-27b-real | last | 0.220 [0.200, 0.236] | 0.136 | 0.043 | 0.366 | 0.208 | <=5 / <=5 / <=5 |
| t5-27b-real | mid | 0.348 [0.320, 0.356] | 0.136 | 0.119 | 0.510 | 0.312 | 10 (≈10) / <=5 / 10 (≈8) |
| t5-2b-perm | last | 0.260 [0.236, 0.268] | 0.140 | 0.022 | 0.422 | 0.272 | 10 (≈5) / <=5 / 10 (≈5) |
| t5-2b-perm | mid | 0.368 [0.340, 0.376] | 0.136 | 0.120 | 0.518 | 0.336 | 20 (≈11) / <=5 / 10 (≈8) |
| t5-2b-real | last | 0.260 [0.236, 0.268] | 0.140 | 0.022 | 0.422 | 0.272 | 10 (≈5) / <=5 / 10 (≈5) |
| t5-2b-real | mid | 0.368 [0.340, 0.376] | 0.140 | 0.117 | 0.517 | 0.336 | 20 (≈11) / <=5 / 10 (≈8) |
| t5-4b-perm | last | 0.228 [0.208, 0.240] | 0.140 | 0.020 | 0.412 | 0.256 | <=5 / <=5 / <=5 |
| t5-4b-perm | mid | 0.364 [0.336, 0.376] | 0.140 | 0.115 | 0.511 | 0.304 | 20 (≈11) / <=5 / 10 (≈8) |
| t5-4b-real | last | 0.228 [0.208, 0.240] | 0.140 | 0.020 | 0.412 | 0.256 | <=5 / <=5 / <=5 |
| t5-4b-real | mid | 0.376 [0.348, 0.388] | 0.140 | 0.117 | 0.512 | 0.308 | 20 (≈12) / <=5 / 10 (≈8) |
| t5-4b-rep | last | 0.224 [0.204, 0.236] | 0.140 | 0.022 | 0.414 | 0.248 | <=5 / <=5 / <=5 |
| t5-4b-rep | mid | 0.376 [0.348, 0.388] | 0.140 | 0.116 | 0.512 | 0.312 | 20 (≈12) / <=5 / 10 (≈8) |
| t5-9b-perm | last | 0.236 [0.216, 0.248] | 0.140 | 0.031 | 0.412 | 0.240 | <=5 / <=5 / <=5 |
| t5-9b-perm | mid | 0.372 [0.344, 0.380] | 0.140 | 0.124 | 0.491 | 0.312 | 20 (≈12) / <=5 / 10 (≈7) |
| t5-9b-real | last | 0.232 [0.212, 0.248] | 0.140 | 0.031 | 0.411 | 0.240 | <=5 / <=5 / <=5 |
| t5-9b-real | mid | 0.376 [0.348, 0.384] | 0.136 | 0.123 | 0.490 | 0.312 | 20 (≈12) / <=5 / 10 (≈7) |
| t5-9b-rep | last | 0.232 [0.212, 0.248] | 0.140 | 0.032 | 0.411 | 0.240 | <=5 / <=5 / <=5 |
| t5-9b-rep | mid | 0.372 [0.344, 0.380] | 0.136 | 0.121 | 0.490 | 0.312 | 20 (≈12) / <=5 / 10 (≈7) |
| t5-hp-9b | last | 0.224 [0.204, 0.236] | 0.140 | 0.029 | 0.411 | 0.228 | <=5 / <=5 / <=5 |
| t5-hp-9b | mid | 0.360 [0.332, 0.368] | 0.136 | 0.127 | 0.496 | 0.304 | 20 (≈11) / <=5 / 10 (≈7) |
| R5:deepseek-v4-flash | — | 0.788 [0.744, 0.792] | 0.140 | 0.803 | 0.917 | 0.680 | 200 (≈187) / 200 (≈108) / 200 (≈105) |
| R5:gemma-4-31b-it | — | 0.784 [0.752, 0.796] | 0.140 | 0.855 | 0.909 | 0.708 | 200 (≈180) / 200 (≈178) / 100 (≈94) |
| R5:glm-5.2 | — | 0.788 [0.748, 0.804] | 0.140 | 0.843 | 0.920 | 0.696 | 200 (≈187) / 200 (≈158) / 200 (≈112) |
| R5:qwen3.5-397b | — | 0.784 [0.748, 0.796] | 0.140 | 0.831 | 0.928 | 0.692 | 200 (≈180) / 200 (≈141) / 200 (≈129) |

### E11c — shift toward the core of people from training (last layer, signed, 1,000 bootstrap items)

| Pair | metric | base | Δreal [CI] | Δperm [CI] | real − perm [CI] |
|---|---|---|---|---|---|
| t5-2b | mknn5 | 0.256 | +0.004 [-0.020, +0.024] | +0.004 [-0.024, +0.024] | +0.000 [-0.016, +0.016] |
| t5-2b | rsa | 0.021 | +0.002 [-0.006, +0.008] | +0.001 [-0.004, +0.007] | +0.001 [-0.004, +0.006] |
| t5-2b | cka | 0.420 | +0.002 [-0.002, +0.006] | +0.002 [-0.001, +0.005] | +0.000 [-0.003, +0.004] |
| t5-4b | mknn5 | 0.228 | +0.000 [-0.016, +0.020] | +0.000 [-0.012, +0.020] | +0.000 [-0.020, +0.012] |
| t5-4b | rsa | 0.020 | +0.000 [-0.009, +0.009] | +0.000 [-0.007, +0.008] | -0.000 [-0.004, +0.004] |
| t5-4b | cka | 0.410 | +0.002 [-0.003, +0.011] | +0.002 [-0.002, +0.010] | +0.000 [-0.002, +0.002] |
| t5-9b | mknn5 | 0.240 | -0.008 [-0.020, +0.020] | -0.004 [-0.016, +0.016] | -0.004 [-0.020, +0.016] |
| t5-9b | rsa | 0.032 | -0.002 [-0.007, +0.003] | -0.001 [-0.005, +0.003] | -0.001 [-0.004, +0.003] |
| t5-9b | cka | 0.412 | -0.001 [-0.003, +0.002] | -0.000 [-0.002, +0.002] | -0.000 [-0.002, +0.001] |
| t5-27b | mknn5 | 0.220 | +0.000 [-0.012, +0.012] | +0.008 [-0.016, +0.012] | -0.008 [-0.016, +0.020] |
| t5-27b | rsa | 0.043 | +0.000 [-0.003, +0.003] | -0.001 [-0.005, +0.003] | +0.001 [-0.003, +0.005] |
| t5-27b | cka | 0.365 | +0.000 [-0.001, +0.002] | -0.000 [-0.002, +0.002] | +0.001 [-0.001, +0.003] |
| t5-hp-9b | mknn5 | 0.240 | -0.016 [-0.060, +0.040] | — | — |
| t5-hp-9b | rsa | 0.032 | -0.003 [-0.021, +0.014] | — | — |
| t5-hp-9b | cka | 0.412 | -0.001 [-0.011, +0.012] | — | — |
| r3-4b-base | mknn5 | 0.192 | +0.004 [-0.024, +0.028] | — | — |
| r3-4b-base | rsa | -0.013 | -0.001 [-0.008, +0.007] | — | — |
| r3-4b-base | cka | 0.312 | -0.002 [-0.007, +0.003] | — | — |

## "Scale key" base K_key (v3.19 §5; descriptive)

K_key: +1 one domain and one key sign; −1 one domain, different sign; 0 different domains; diagonal 1 (key IPIP-50 = adapter_identity_ipip.POSITIVE); family |r| — |K_key|. "knowledge beyond key" if the lower bound of the 95 % CI of the difference (model − K_key) > 0 by CKA and by RSA. CI — people K_ref, 1000, seed 4242 (same resamples as bootstrap E11). K_key has massive value collisions; mutual-kNN breaks them by the smaller item index.

Checks: symmetric True, diagonal 1 True, values ∈ {−1, 0, 1} True; match of K_key sign with sign of r people within domains: K_people 1.000, K_ref 1.000; bootstrap stream = bootstrap E11 (max |Δ| 1.1e-16).

| Family | kNN3 | kNN5 | kNN10 | kNN20 | RSA | CKA | N_eq kNN5 / RSA / CKA |
|---|---|---|---|---|---|---|---|
| signed | 0.620 [0.580, 0.640] | 0.724 [0.700, 0.740] | 0.562 [0.542, 0.570] | 0.516 [0.503, 0.526] | 0.661 [0.655, 0.662] | 0.813 [0.800, 0.817] | 200 (≈107) / 50 (≈38) / 50 (≈39) |
| abs | 0.287 [0.247, 0.320] | 0.548 [0.528, 0.576] | 0.840 [0.808, 0.840] | 0.647 [0.619, 0.661] | 0.640 [0.627, 0.642] | 0.778 [0.762, 0.784] | 50 (≈42) / 200 (≈138) / 50 (≈40) |

Kernel gain beyond key (signed family; difference model − K_key [95 % CI of people K_ref bootstrap]; partial RSA with fixed K_key):

| Kernel | kNN5: model − key | RSA: model − key | CKA: model − key | partial RSA | RSA(model, key) | beyond key |
|---|---|---|---|---|---|---|
| base-Qwen3-4B-Base|last | -0.532 [-0.556, -0.504] | -0.674 [-0.682, -0.660] | -0.501 [-0.509, -0.487] | -0.012 [-0.023, +0.003] | -0.007 | no |
| base-Qwen3.5-2B|last | -0.468 [-0.496, -0.444] | -0.640 [-0.650, -0.625] | -0.393 [-0.402, -0.379] | -0.007 [-0.021, +0.010] | 0.039 | no |
| base-Qwen3.5-4B|last | -0.496 [-0.524, -0.472] | -0.641 [-0.650, -0.627] | -0.403 [-0.412, -0.389] | -0.008 [-0.022, +0.008] | 0.039 | no |
| base-Qwen3.5-9B|last | -0.484 [-0.512, -0.456] | -0.629 [-0.638, -0.615] | -0.401 [-0.410, -0.387] | +0.003 [-0.011, +0.018] | 0.046 | no |
| base-Qwen3.6-27B|last | -0.504 [-0.528, -0.476] | -0.618 [-0.628, -0.606] | -0.448 [-0.457, -0.434] | +0.025 [+0.010, +0.039] | 0.036 | no |
| base-gemma-3-4b-pt|last | -0.504 [-0.532, -0.476] | -0.616 [-0.626, -0.603] | -0.362 [-0.373, -0.348] | +0.032 [+0.017, +0.046] | 0.032 | no |
| r3-4b-base|last | -0.528 [-0.552, -0.500] | -0.675 [-0.682, -0.661] | -0.503 [-0.511, -0.489] | -0.014 [-0.026, +0.001] | -0.005 | no |
| t5-27b-perm|last | -0.496 [-0.520, -0.468] | -0.619 [-0.629, -0.606] | -0.448 [-0.457, -0.434] | +0.025 [+0.010, +0.039] | 0.036 | no |
| t5-27b-real|last | -0.504 [-0.528, -0.476] | -0.618 [-0.628, -0.605] | -0.447 [-0.457, -0.433] | +0.025 [+0.010, +0.039] | 0.036 | no |
| t5-2b-perm|last | -0.464 [-0.492, -0.444] | -0.639 [-0.649, -0.623] | -0.391 [-0.401, -0.377] | -0.007 [-0.021, +0.011] | 0.040 | no |
| t5-2b-real|last | -0.464 [-0.496, -0.444] | -0.639 [-0.648, -0.623] | -0.391 [-0.400, -0.377] | -0.008 [-0.022, +0.010] | 0.042 | no |
| t5-4b-perm|last | -0.496 [-0.524, -0.468] | -0.641 [-0.650, -0.626] | -0.401 [-0.410, -0.387] | -0.008 [-0.022, +0.009] | 0.039 | no |
| t5-4b-real|last | -0.496 [-0.524, -0.472] | -0.641 [-0.650, -0.626] | -0.401 [-0.410, -0.387] | -0.007 [-0.022, +0.009] | 0.039 | no |
| t5-4b-rep|last | -0.500 [-0.528, -0.476] | -0.640 [-0.649, -0.625] | -0.399 [-0.408, -0.386] | -0.007 [-0.021, +0.010] | 0.040 | no |
| t5-9b-perm|last | -0.488 [-0.516, -0.460] | -0.630 [-0.639, -0.616] | -0.401 [-0.411, -0.387] | +0.002 [-0.012, +0.017] | 0.045 | no |
| t5-9b-real|last | -0.492 [-0.516, -0.464] | -0.630 [-0.639, -0.616] | -0.402 [-0.411, -0.388] | +0.001 [-0.013, +0.016] | 0.046 | no |
| t5-9b-rep|last | -0.492 [-0.516, -0.464] | -0.629 [-0.638, -0.615] | -0.402 [-0.412, -0.389] | +0.002 [-0.012, +0.017] | 0.046 | no |
| t5-hp-9b|last | -0.500 [-0.528, -0.472] | -0.632 [-0.641, -0.617] | -0.402 [-0.411, -0.388] | +0.003 [-0.012, +0.018] | 0.042 | no |
| R5:deepseek-v4-flash | +0.064 [+0.020, +0.072] | +0.142 [+0.108, +0.155] | +0.104 [+0.092, +0.115] | +0.649 [+0.588, +0.669] | 0.664 | yes |
| R5:gemma-4-31b-it | +0.060 [+0.028, +0.076] | +0.194 [+0.164, +0.199] | +0.096 [+0.083, +0.108] | +0.742 [+0.686, +0.746] | 0.663 | yes |
| R5:glm-5.2 | +0.064 [+0.032, +0.080] | +0.182 [+0.148, +0.191] | +0.107 [+0.096, +0.118] | +0.717 [+0.655, +0.731] | 0.671 | yes |
| R5:qwen3.5-397b | +0.060 [+0.028, +0.076] | +0.170 [+0.138, +0.180] | +0.115 [+0.105, +0.125] | +0.698 [+0.640, +0.711] | 0.667 | yes |
| nli-roberta-large | -0.256 [-0.292, -0.232] | -0.141 [-0.173, -0.124] | -0.142 [-0.156, -0.125] | +0.380 [+0.331, +0.402] | 0.389 | no |
| qwen3-embedding-0.6b | -0.268 [-0.292, -0.244] | -0.437 [-0.455, -0.421] | -0.219 [-0.230, -0.206] | +0.150 [+0.122, +0.168] | 0.172 | no |

Middle layer, family |r| and kNN3/10/20 — in JSON (`hidden_states.K_key.gain_over_key`).


## Author's forecasts from v3.8

| # | Prediction | Status | Basis |
|---|---|---|---|
| P1 | Similarity increases with size | not confirmed (descriptive) | Spearman(size, mknn5 of last layer) across Qwen3.5/3.6 ladder = -0.80, n = 4 |
| P2 | N_eq of best model ≤ 50 people | not confirmed | best by mknn5 (sign kernel): R5:deepseek-v4-flash, N_eq = 200 (≈187); RSA: 200 (≈108), CKA: 200 (≈105) |
| P3 | T5-real shifts kernel toward people more strongly than T5-perm | not confirmed (direction opposite, CI includes 0) (descriptive; real − perm > 0 in 0/4, CI > 0 in 0/4) | Δreal − Δperm by mknn5, last layer: t5-2b: +0.000 [-0.016, +0.016]; t5-4b: +0.000 [-0.020, +0.012]; t5-9b: -0.004 [-0.020, +0.016]; t5-27b: -0.008 [-0.016, +0.020] |
| P4 | Kernel similarity is weakly related to accuracy | confirmed (descriptive) | Spearman(mknn5, Δ to P4) = 0.37, n = 14 |

## Deviations and solutions not recorded in v3.8

- Zero seed for permutations (1111) and bootstrap of items E11c (5151) not specified in v3.8 — chosen here.
- E11b: undefined correlations of small subsamples (item without spread) replaced with 0; subsamples without replacement.
- Family |r| compares cosine kernels with |K_ref| without modulus (cosine is already "signless"); modulus is taken only for correlation-estimate kernels (people, R5).
- Variant `|centered` (feature centering) and `last_tok` — descriptive, not registered.
- E11d: T0 and H9-a use one kernel (Qwen3-Embedding), therefore rank association is not informative prior to GPU kernels.
- Hidden states: mean over tokens without special tokens (BOS), without chat template; "middle" layer = L//2 index of hidden_states (0 — embeddings).
