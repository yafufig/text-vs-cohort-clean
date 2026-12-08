---
title: "H17 — PRH vs LeCun's position: what grows with scale — structure or level"
type: analysis
status: draft
author: llm
created: 2026-12-06
plan: [text-vs-cohort-plan-v3.12, text-vs-cohort-plan-v3.16]
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# H17: structure vs level by model size

Status: descriptive (v3.12); T5 and E11 — open IPIP‑4 / IPIP‑1 (exploration); no verdicts. Script `h17_prh_vs_lecun.py` (sha256 cc36c9ce0954…), 2026-12-06 12:55:07.

**Reading rule (v3.12, wording v3.16; recorded in advance).** Spearman ρ between log(number of parameters) and the measure; "significant" — at 5 %.

- (i) scale improves both structure and level → unconditional convergence (PRH, Huh et al. 2024)
- (ii) structure grows, level does not → form without calibration ("bad kinds"; Balestriero & LeCun 2026; Dawid & LeCun 2024)
- (iii) neither structure nor level is distinguished from 0 → ceiling of knowledge about people in this domain
- outside rule v3.12 (a combination not among the three outcomes)

**Caveat.** 4 points in the T5 series and 4 in R5: the conclusion is descriptive; the people bootstrap reflects the precision of the points, not the sample of models; the permutation p at n = 4 does not drop below 0.083.

## What has been calculated and what awaits data

- Hidden state kernels (E11a): present.
- People bootstrap K_ref for kernels: present.
- R5 kernels (pair estimates): gemma-4-31b-it — work/e11/r5-pairs-gemma-4-31b-it.jsonl; deepseek-v4-flash — work/e11/r5-pairs-deepseek-v4-flash.jsonl; qwen3.5-397b — work/e11/r5-pairs-qwen3.5-397b.jsonl; glm-5.2 — work/e11/r5-pairs-glm-5.2.jsonl.
- T5 behavior (C̃̄, L): t5-2b-real — present, with people bootstrap; t5-4b-real — present, with people bootstrap; t5-9b-real — present, with people bootstrap; t5-27b-real — present, with people bootstrap.
- R5 behavior (C̃̄, L): adapter-identity-confirm5-ipip5.json: R5:gemma-4-31b-it, R5:deepseek-v4-flash, R5:qwen3.5-397b, R5:glm-5.2.

## Points

| point | family | parameters, billions | kernel (k=5, last, signed) | kernel ceiling share | C̃̄ | CI C̃̄ (decomposition) | C̃̄/C̃̄(P4) | L | CI L | N people |
|---|---|---|---|---|---|---|---|---|---|---|
| t5-2b | Qwen | 2.27 | 0.256 | 0.286 | 0.0553 | [0.0479; 0.0628] | 0.591 | 0.00005 | [−0.00081; 0.00093] | 1,600 |
| t5-4b | Qwen | 4.66 | 0.228 | 0.254 | 0.0460 | [0.0410; 0.0510] | 0.492 | 0.00046 | [−0.00069; 0.00159] | 1,600 |
| t5-9b | Qwen | 9.65 | 0.240 | 0.268 | 0.0638 | [0.0550; 0.0725] | 0.681 | 0.00243 | [0.00076; 0.00408] | 1,600 |
| t5-27b | Qwen | 27.78 | 0.220 | 0.246 | 0.0800 | [0.0602; 0.0999] | 0.871 | 0.00067 | [−0.00116; 0.00247] | 800 |
| gemma-4-31b-it | Gemma | 31.27 | 0.784 | 0.875 | 0.0144 | [0.0045; 0.0245] | 0.169 | 0.21796 | [0.20203; 0.23383] | 1,600 |
| deepseek-v4-flash | DeepSeek | 290.94 | 0.788 | 0.879 | 0.0041 | [−0.0138; 0.0225] | 0.048 | 0.19779 | [0.18327; 0.21226] | 1,600 |
| qwen3.5-397b | Qwen | 403.40 | 0.784 | 0.875 | 0.0078 | [−0.0084; 0.0243] | 0.092 | 0.14382 | [0.12148; 0.16680] | 1,600 |
| glm-5.2 | GLM | 753.33 | 0.788 | 0.879 | 0.0088 | [−0.0065; 0.0240] | 0.103 | 0.07068 | [0.06083; 0.08053] | 1,600 |

Kernel ceiling (K_people 2,000 people vs K_ref, mutual‑kNN k = 5, signed): 0.896. T5 kernel — base model (v3.12: "bases for kernels"); C̃̄ and L — T5‑real adapter. 27B — on its own 800 people.

## T5 series (main)

| measure | n | ρ | 95 % CI ρ (people bootstrap) | permutation p | significant | method | S1: 95 % CI ρ (items bootstrap) |
|---|---|---|---|---|---|---|---|
| C̃̄ (mean over 50 splits) | 4 | 0.800 | [0.000; 0.800] | 0.333 | no (ρ>0 in 97.2 %, ρ<0 in 0.4 % of samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | — |
| C̃ (single split 8149) | 4 | 0.800 | — | 0.333 | no | exact permutation over points (significant at p < 0.05); at n = 4 the smallest achievable p = 0.083 ≥ 0.05: permutation test cannot yield significance | — |
| kernel last · signed · mknn5 (main) | 4 | −0.800 | [−0.800; −0.400] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.800] |
| kernel last · signed · mknn3 | 4 | −0.800 | [−0.949; −0.400] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.800] |
| kernel last · signed · mknn10 | 4 | −0.400 | [−0.800; 0.000] | 0.750 | no (ρ>0 in 0.0 %, ρ<0 in 94.7 % of samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.800] |
| kernel last · signed · mknn20 | 4 | −0.400 | [−0.800; 0.800] | 0.750 | no (ρ>0 in 39.1 %, ρ<0 in 55.2 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel last · signed · rsa | 4 | 0.800 | [0.800; 1.000] | 0.333 | yes, > 0 (ρ>0 in 100.0 %, ρ<0 in 0.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.800; 1.000] |
| kernel last · signed · cka | 4 | −0.800 | [−0.800; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; −0.200] |
| kernel last · abs · mknn3 | 4 | −0.949 | [−1.000; −0.632] | 0.167 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.738] |
| kernel last · abs · mknn5 | 4 | −1.000 | [−1.000; −0.800] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.316] |
| kernel last · abs · mknn10 | 4 | −0.800 | [−0.949; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.200] |
| kernel last · abs · mknn20 | 4 | −0.632 | [−1.000; −0.400] | 0.500 | yes, < 0 (ρ>0 in 0.4 %, ρ<0 in 99.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel last · abs · rsa | 4 | −0.800 | [−1.000; −0.400] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel last · abs · cka | 4 | −0.800 | [−0.800; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; −0.200] |
| kernel mid · signed · mknn3 | 4 | 0.200 | [−0.632; 0.775] | 0.917 | no (ρ>0 in 76.8 %, ρ<0 in 17.2 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.949] |
| kernel mid · signed · mknn5 | 4 | −0.400 | [−0.949; −0.200] | 0.750 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel mid · signed · mknn10 | 4 | −0.800 | [−1.000; −0.600] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel mid · signed · mknn20 | 4 | 0.800 | [−0.800; 1.000] | 0.333 | no (ρ>0 in 52.6 %, ρ<0 in 42.3 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel mid · signed · rsa | 4 | 0.800 | [−0.400; 0.800] | 0.333 | no (ρ>0 in 87.2 %, ρ<0 in 8.7 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 1.000] |
| kernel mid · signed · cka | 4 | −0.400 | [−0.800; −0.400] | 0.750 | yes, < 0 (ρ>0 in 0.1 %, ρ<0 in 99.9 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel mid · abs · mknn3 | 4 | −0.775 | [−1.000; 0.117] | 0.500 | no (ρ>0 in 3.5 %, ρ<0 in 95.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.949] |
| kernel mid · abs · mknn5 | 4 | −0.632 | [−1.000; −0.200] | 0.500 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.632] |
| kernel mid · abs · mknn10 | 4 | −0.800 | [−1.000; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.000] |
| kernel mid · abs · mknn20 | 4 | −1.000 | [−1.000; −0.800] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel mid · abs · rsa | 4 | −1.000 | [−1.000; −1.000] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; −0.200] |
| kernel mid · abs · cka | 4 | −0.800 | [−0.800; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.800; 0.200] |
| L (level) | 4 | 0.800 | [−0.400; 1.000] | 0.333 | no (ρ>0 in 72.4 %, ρ<0 in 21.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| L, R7-literal (sensitivity) | 4 | 0.800 | [−0.200; 1.000] | 0.333 | no (ρ>0 in 91.8 %, ρ<0 in 6.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |

**Reading:**

- C̃̄ × L: (iii) neither structure nor level distinguished from 0 → ceiling of knowledge about people in this domain
- kernel last · signed · mknn5 × L: outside rule v3.12 (a combination not present among the three outcomes)
- **Row summary:** structure diverges: C̃̄ × L: (iii) neither structure nor level distinguished from 0 → ceiling of knowledge about people in this domain; kernel last · signed · mknn5 × L: outside rule v3.12 (a combination not present among the three outcomes)

## Row R5

| measure | n | ρ | 95 % CI of ρ (people bootstrap) | permutation p | significant | method | S1: 95 % CI of ρ (items bootstrap) |
|---|---|---|---|---|---|---|---|
| C̃̄ (mean over 50 splits) | 4 | −0.200 | — | 0.917 | no | exact permutation over points (significant at p < 0.05); at n = 4 the smallest achievable p = 0.083 ≥ 0.05: permutation test cannot yield significance | — |
| C̃ (one partition 8149) | 4 | −0.400 | — | 0.750 | no | exact permutation by points (significant at p < 0.05); at n = 4 the smallest achievable p = 0.083 ≥ 0.05: permutation test cannot yield significance | — |
| kernel last · signed · mknn5 (main) | 4 | 0.447 | [−0.800; 0.949] | 0.667 | no (ρ>0 in 61.7 %, ρ<0 in 34.2 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 1.000] |
| kernel last · signed · mknn3 | 4 | 0.000 | [−0.800; 0.400] | 1.000 | no (ρ>0 in 47.4 %, ρ<0 in 36.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.950; 0.950] |
| kernel last · signed · mknn10 | 4 | −0.800 | [−1.000; 0.105] | 0.333 | no (ρ>0 in 2.6 %, ρ<0 in 93.3 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel last · signed · mknn20 | 4 | −0.400 | [−0.800; 0.400] | 0.750 | no (ρ>0 in 17.5 %, ρ<0 in 81.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel last · signed · rsa | 4 | −0.200 | [−0.200; −0.200] | 0.917 | yes, < 0 (ρ>0 in 0.5 %, ρ<0 in 99.5 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.400; 0.400] |
| kernel last · signed · cka | 4 | 0.800 | [0.400; 0.800] | 0.333 | yes, > 0 (ρ>0 in 100.0 %, ρ<0 in 0.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [0.200; 1.000] |
| kernel last · abs · mknn3 | 4 | 0.200 | [−0.632; 0.400] | 0.917 | no (ρ>0 in 70.6 %, ρ<0 in 29.1 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.949] |
| kernel last · abs · mknn5 | 4 | −0.200 | [−0.632; 0.800] | 0.917 | no (ρ>0 in 53.5 %, ρ<0 in 42.5 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 1.000] |
| kernel last · abs · mknn10 | 4 | 0.632 | [0.200; 1.000] | 0.500 | yes, > 0 (ρ>0 in 99.4 %, ρ<0 in 0.5 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.949; 1.000] |
| kernel last · abs · mknn20 | 4 | −0.200 | [−0.400; −0.200] | 0.917 | yes, < 0 (ρ>0 in 1.9 %, ρ<0 in 98.1 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel last · abs · rsa | 4 | −0.400 | [−0.800; 0.000] | 0.750 | no (ρ>0 in 0.3 %, ρ<0 in 95.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.605] |
| kernel last · abs · cka | 4 | −0.400 | [−0.400; 0.200] | 0.750 | no (ρ>0 in 4.7 %, ρ<0 in 95.3 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.800; 0.400] |
| kernel mid · signed · mknn3 | 4 | 0.000 | [−0.800; 0.400] | 1.000 | no (ρ>0 in 47.4 %, ρ<0 in 36.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.950; 0.950] |
| kernel mid · signed · mknn5 | 4 | 0.447 | [−0.800; 0.949] | 0.667 | no (ρ>0 in 61.7 %, ρ<0 in 34.2 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 1.000] |
| kernel mid · signed · mknn10 | 4 | −0.800 | [−1.000; 0.105] | 0.333 | no (ρ>0 in 2.6 %, ρ<0 in 93.3 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel mid · signed · mknn20 | 4 | −0.400 | [−0.800; 0.400] | 0.750 | no (ρ>0 in 17.5 %, ρ<0 in 81.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel mid · signed · rsa | 4 | −0.200 | [−0.200; −0.200] | 0.917 | yes, < 0 (ρ>0 in 0.5 %, ρ<0 in 99.5 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.400; 0.400] |
| kernel mid · signed · cka | 4 | 0.800 | [0.400; 0.800] | 0.333 | yes, > 0 (ρ>0 in 100.0 %, ρ<0 in 0.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [0.200; 1.000] |
| kernel mid · abs · mknn3 | 4 | 0.200 | [−0.632; 0.400] | 0.917 | no (ρ>0 in 70.6 %, ρ<0 in 29.1 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.949] |
| kernel mid · abs · mknn5 | 4 | −0.200 | [−0.632; 0.800] | 0.917 | no (ρ>0 in 53.5 %, ρ<0 in 42.5 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 1.000] |
| kernel mid · abs · mknn10 | 4 | 0.632 | [0.200; 1.000] | 0.500 | yes, > 0 (ρ>0 in 99.4 %, ρ<0 in 0.5 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.949; 1.000] |
| kernel mid · abs · mknn20 | 4 | −0.200 | [−0.400; −0.200] | 0.917 | yes, < 0 (ρ>0 in 1.9 %, ρ<0 in 98.1 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel mid · abs · rsa | 4 | −0.400 | [−0.800; 0.000] | 0.750 | no (ρ>0 in 0.3 %, ρ<0 in 95.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.605] |
| kernel mid · abs · cka | 4 | −0.400 | [−0.400; 0.200] | 0.750 | no (ρ>0 in 4.7 %, ρ<0 in 95.3 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.800; 0.400] |
| L (level) | 4 | −1.000 | — | 0.083 | no | exact permutation by points (significant at p < 0.05); at n = 4 the smallest achievable p = 0.083 ≥ 0.05: the permutation test cannot yield significance | — |

**Reading:**

- C̃̄ × L: (iii) neither structure nor level distinguished from 0 → ceiling of knowledge about people in this area
- core last · signed · mknn5 × L: (iii) neither structure nor level distinguished from 0 → ceiling of knowledge about people in this area
- **Series result:** (iii) neither structure nor level distinguished from 0 → ceiling of knowledge about people in this area (both structure measures agree)

## Series T5, adapter core (descriptive)

| measure | n | ρ | 95 % CI ρ (people bootstrap) | p permutations | significant | method | S1: 95 % CI ρ (items bootstrap) |
|---|---|---|---|---|---|---|---|
| core last · signed · mknn5 (main) | 4 | −0.800 | [−0.949; −0.316] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.800] |
| core last · signed · mknn3 | 4 | −0.400 | [−0.949; −0.200] | 0.750 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.800] |
| core last · signed · mknn10 | 4 | −0.400 | [−0.800; −0.211] | 0.750 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 97.6 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.800] |
| core last · signed · mknn20 | 4 | −0.211 | [−0.800; 0.800] | 0.833 | no (ρ>0 in 48.2 %, ρ<0 in 44.2 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | — |
| core last · signed · rsa | 4 | 0.800 | [0.800; 1.000] | 0.333 | yes, > 0 (ρ>0 in 100.0 %, ρ<0 in 0.0 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−0.800; 1.000] |
| core last · signed · cka | 4 | −1.000 | [−1.000; −0.800] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; −0.200] |
| core last · abs · mknn3 | 4 | −0.775 | [−1.000; −0.316] | 0.500 | yes, < 0 (ρ>0 in 0.3 %, ρ<0 in 99.6 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.632] |
| core last · abs · mknn5 | 4 | −1.000 | [−1.000; −0.800] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.316] |
| core last · abs · mknn10 | 4 | −0.800 | [−1.000; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | [−1.000; 0.003] |
| core last · abs · mknn20 | 4 | −0.949 | [−1.000; −0.400] | 0.167 | yes, < 0 (ρ>0 in 0.1 %, ρ<0 in 99.6 % samples) | people bootstrap (significant if 95 % CI ρ does not contain 0) | — |
| kernel last · abs · rsa | 4 | −0.800 | [−1.000; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel last · abs · cka | 4 | −0.800 | [−1.000; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; −0.200] |
| kernel mid · signed · mknn3 | 4 | 0.316 | [0.105; 0.804] | 0.667 | yes, > 0 (ρ>0 in 98.1 %, ρ<0 in 1.4 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.949] |
| kernel mid · signed · mknn5 | 4 | −0.316 | [−0.949; −0.200] | 0.667 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel mid · signed · mknn10 | 4 | −0.800 | [−1.000; −0.600] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.800] |
| kernel mid · signed · mknn20 | 4 | −0.400 | [−1.000; 0.316] | 0.750 | no (ρ>0 in 7.2 %, ρ<0 in 90.8 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel mid · signed · rsa | 4 | 0.600 | [−0.800; 0.800] | 0.417 | no (ρ>0 in 56.2 %, ρ<0 in 32.7 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 1.000] |
| kernel mid · signed · cka | 4 | −0.800 | [−0.800; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.400] |
| kernel mid · abs · mknn3 | 4 | −0.400 | [−0.949; 0.775] | 0.750 | no (ρ>0 in 19.2 %, ρ<0 in 78.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.949] |
| kernel mid · abs · mknn5 | 4 | −0.316 | [−0.949; −0.200] | 1.000 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.452] |
| kernel mid · abs · mknn10 | 4 | −0.800 | [−0.949; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; 0.200] |
| kernel mid · abs · mknn20 | 4 | −1.000 | [−1.000; −0.400] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |
| kernel mid · abs · rsa | 4 | −1.000 | [−1.000; −1.000] | 0.083 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−1.000; −0.200] |
| kernel mid · abs · cka | 4 | −0.800 | [−0.800; −0.800] | 0.333 | yes, < 0 (ρ>0 in 0.0 %, ρ<0 in 100.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [−0.800; 0.200] |
| L (level) | 4 | 0.800 | [−0.400; 1.000] | 0.333 | no (ρ>0 in 72.4 %, ρ<0 in 21.6 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | — |

**Reading:**

- core last · signed · mknn5 × L: outside rule v3.12 (a combination not present among the three outcomes)
- **Series result:** outside rule v3.12 (a combination not present among the three outcomes) (preliminary: only core last · signed · mknn5 × L; the second structure measure awaits data)

## Combined series T5 + R5 (descriptive)

| measure | n | ρ | 95 % CI of ρ (people bootstrap) | permutation p | significant | method | S1: 95 % CI of ρ (items bootstrap) |
|---|---|---|---|---|---|---|---|
| C̃̄ (mean over 50 splits) | 8 | −0.690 | — | 0.069 | no | exact permutation over points (significant at p < 0.05) | — |
| core last · signed · mknn5 (main) | 8 | 0.723 | [0.587; 0.810] | 0.051 | yes, > 0 (ρ>0 in 100.0 %, ρ<0 in 0.0 % of samples) | people bootstrap (significant if 95 % CI of ρ does not contain 0) | [0.563; 0.905] |
| L (level) | 8 | 0.738 | — | 0.046 | yes, > 0 | exact permutation over points (significant at p < 0.05) | — |

**Reading:**

- C̃̄ × L: outside rule v3.12 (a combination not present among the three outcomes)
- core last · signed · mknn5 × L: (ii) structure grows, level does not → form without calibration ("bad views"; Balestriero & LeCun 2026; Dawid & LeCun 2024)
- **Series result:** structure diverges: C̃̄ × L: outside rule v3.12 (a combination not present among the three outcomes); core last · signed · mknn5 × L: (ii) structure grows, level does not → form without calibration ("bad views"; Balestriero & LeCun 2026; Dawid & LeCun 2024)
- descriptively: families and modes are mixed (adapter on people vs prompt); L — R7-literal

## Kernels without dimensional ladder

embedding models are not included in the LLM‑X series or in ρ: size is not from confirm5, training goal is different.

| model | mknn3 | mknn5 | mknn10 | RSA | CKA |
|---|---|---|---|---|---|
| nli-roberta-large | 0.380 | 0.468 | 0.576 | 0.520 | 0.671 |
| qwen3-embedding-0.6b | 0.407 | 0.456 | 0.478 | 0.225 | 0.593 |
| base-gemma-3-4b-pt (base outside series) | 0.153 | 0.220 | 0.318 | 0.045 | 0.451 |
| base-Qwen3-4B-Base (base outside series) | 0.113 | 0.192 | 0.268 | −0.013 | 0.312 |

## Operational decisions outside v3.12/v3.16 (to log)

- D1: significance: people bootstrap (95 % CI ρ without 0), if all points have individual data; otherwise exact permutation by points, p < 0.05; at n = 4 min p = 0.083
- D2: main kernel measure: last layer, mean over tokens, sign family, mutual‑kNN k = 5
- D3: two structure measures (kernel, C̃̄) are read from L separately; upon divergence — "structure diverges"
- D4: L: T5 — same‑people (T6), R5 — R7‑literal (as H15 confirm5); combined series — R7‑literal; CI C̃̄ — people influence bootstrap
- D5: T5: default_rng(42) by n, as in adapter_identity_t5_analyze; kernels: resamples K_ref E11 (4242)

## Self-checks: 373 items, all passed: yes

Author's forecast (v3.12): (ii): structure grows, level — no (v3.12).
