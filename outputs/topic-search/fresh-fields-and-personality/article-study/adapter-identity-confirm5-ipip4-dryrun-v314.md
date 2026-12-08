<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# Task 15 — dry run on open IPIP‑4 (EXPLORATION)

**Status.** IPIP‑4 is open; verdicts below are "as if IPIP‑4 were confirmatory". No confirmatory power. The code is the same as will be run on IPIP‑5.

Generated 2026-12-05 02:32:39 MSK; time 106.8 s; code sha256 `7834b850e21c…`.

## Summary of Verdicts

| Hypothesis | Verdict | Note |
|---|---|---|
| H1 | confirmed |  |
| H1+ | confirmed |  |
| H2a | confirmed |  |
| H2b | confirmed |  |
| H3 | insufficient precision | confirmatory (gates passed); candidates: T1_personal_lora, t5-2b-real |
| H4 | not tested (no R5) |  |
| H9 | not tested (no R5) |  |
| H10a | not tested (no R5) |  |
| H10b | not tested (no R5) |  |
| H11a | confirmed | t5-2b-real: SUBSTITUTION FOR CODE CHECK (dry run IPIP-4 only, not provided for by the rule) |
| H11b | confirmed | t5-2b-real: SUBSTITUTION FOR CODE CHECK (dry run IPIP-4 only, not provided for by the rule) |
| H11c | not tested | t5-2b-real: SUBSTITUTION FOR CODE CHECK (dry run IPIP-4 only, not provided for by the rule) |
| H12a | not tested |  |
| H12b | not tested |  |
| H12c | not tested |  |
| H13 | rejected (CV selected K = 1 in both histories) | K = [1, 1] |
| H16 | refuted | best X: T1_personal_lora |
| H14, H15 | descriptive | see below |

### H1

Δ = MSE(X) − MSE(P4); confirmation: lower bound > -0.02 for each X; refutation: upper bound < -0.02 and Holm p < 0.05

| X | estimate | 95 % CI | p (one-sided) | p Holm | outcome |
|---|---|---|---|---|---|
| T1_personal_lora | +0.5673 | [+0.5320; +0.6032] | 1.0000 | 1.0000 | confirmed |

### H1+

Δ = MSE(X) − MSE(P4); confirmation: lower bound > +0.10 for each X; refutation: upper bound < +0.10 and Holm p < 0.05

| X | estimate | 95 % CI | p (one-sided) | p Holm | outcome |
|---|---|---|---|---|---|
| T1_personal_lora | +0.5673 | [+0.5320; +0.6032] | 1.0000 | 1.0000 | confirmed |

### H2a

C̃̄(P4) − C̃̄(X) (CI on effect); T1, T2, T5: confirmation lower > 0; refutation upper < 0 + Holm; R5 descriptive

| X | estimate | 95 % CI | p (one-sided) | p Holm | outcome |
|---|---|---|---|---|---|
| T1_personal_lora | +0.0795 | [+0.0622; +0.0969] | 1.0000 | 1.0000 | confirmed |
| t5-2b-real | +0.0878 | [+0.0705; +0.1056] | 1.0000 | 1.0000 | confirmed |

### H2b

sign C̃̄(X), CI on effect; T1/T2/T5: lower > 0; R5: 90 % CI within ±0.25·C̄(P4) of the same sample; refutation with Holm within the hypothesis

| X | C̃̄ | 95 % CI (effect) | 90 % CI | boundary | outcome |
|---|---|---|---|---|---|
| T1_personal_lora | +0.0141 | [+0.0058; +0.0225] | [+0.0071; +0.0212] | — | confirmed |
| t5-2b-real | +0.0059 | [+0.0019; +0.0097] | [+0.0026; +0.0091] | — | confirmed |

### H3 (S1p along the path)

S1p along the path (α ∈ {3, 30, 300, 3,000}), full CI; for X with lower bound C̃̄ > 0; Holm; priority "refuted"

Status: **confirmatory (gates passed)**. Placebo gates:

- ridge_a100: S1p +0.0079 [−0.0155; +0.0313], p = 0.254 → did not trigger
- ridge_a1000: S1p −0.0045 [−0.0287; +0.0197], p = 0.644 → did not trigger

| X | S1p | 95 % CI (full) | p Holm | outcome |
|---|---|---|---|---|
| T1_personal_lora | +0.0071 | [−0.0069; +0.0210] | +0.322 | insufficient precision |
| t5-2b-real | +0.0047 | [−0.0079; +0.0173] | +0.322 | confirmed |

### H11 (t5-2b-real; t5-2b-real: SUBSTITUTION FOR CODE CHECK (dry run IPIP-4 only, not provided by the rule))

- H11a: +0.2830 [+0.2606; +0.3055] → confirmed
- H11b: −0.0010 [−0.0039; +0.0018] → confirmed
- H11c: not tested (no T5-perm of the same size on the same people)
- Interpretation (a priori): (a) "pairing of a strong adapter — subset of ridge" extends to the class

### H13

Δ(V‑M1 − P4) = −0.0017 [−0.0026; −0.0009]; K = [1, 1] → rejection (CV selected K = 1 in both histories)

### H14 (v3.10 Q1): N* for LLM-X

| X | n | N* median (p10/p90 envelope) | bootstrap N* 95 % | parameters |
|---|---|---|---|---|
| T1_personal_lora | 1,600 | 5 (2/10) | [5.0, 5.0] | no data |
| t5-2b-real | 1,600 | 10 (5/20) | [10.0, 10.0] | 2274069824 |
| H9a_text_rule | 1,600 | 10 (5/20) | [10.0, 10.0] | no data |
| H9b_abdurahman | 1,600 | 10 (5/20) | [5.0, 10.0] | no data |
- ρ(T5): None — fewer than 3 points with known size
- ρ(R5): None — fewer than 3 points with known size
- ρ(R5-icl): None — fewer than 3 points with known size

### H15 (v3.10 Q2)

| X | L | MSE − MSE(P4) | share of level | C̃̄/C̃̄(P4) | lower C̃̄ > 0 |
|---|---|---|---|---|---|
| T1_personal_lora | +0.1205 | +0.5673 | +0.21 | +0.15 | yes |
| t5-2b-real | +0.2034 | +0.2830 | +0.72 | +0.06 | yes |

### H16 (v3.10 Q3, v3.14): hybrid X-cal_N — verdict **refuted**, best candidate T1_personal_lora

ΔN — median across subsamples [95 % CI, bootstrap people × subsamples]; mean — in JSON (`delta_mean`).

| X | N_x | Δ2 | Δ5 | Δ10 | Δ20 | Δ50 | Δ100 | Δ200 |
|---|---|---|---|---|---|---|---|---|
| T1_personal_lora | 2 | +0.508 [+0.394; +0.611] | +0.309 [+0.261; +0.355] | +0.191 [+0.159; +0.226] | +0.112 [+0.089; +0.136] | +0.029 [+0.013; +0.045] | −0.003 [−0.015; +0.009] | −0.010 [−0.018; +0.002] |
| t5-2b-real (descriptive) | 2 | +0.034 [−0.074; +0.103] | +0.011 [−0.023; +0.042] | +0.004 [−0.017; +0.024] | +0.012 [+0.003; +0.020] | −0.002 [−0.008; +0.006] | −0.008 [−0.014; −0.002] | −0.004 [−0.010; +0.009] |

## All X (descriptive)

| X | family | n | MSE | Δ to P4 [95 %] | Δ to P4-CV | C̃̄ [95 % influence] | k | L / D | S1p along path [full CI] |
|---|---|---|---|---|---|---|---|---|---|
| P0_midpoint | local | 1,600 | 1.6719 | +0.3564 [+0.3273; +0.3847] | +0.3604 | +0.0000 [+0.0000; +0.0000] | — | +0.2703 / +0.0000 | not tested |
| P1_item_mean | local | 1,600 | 1.4016 | +0.0861 [+0.0673; +0.1047] | +0.0900 | +0.0000 [+0.0000; +0.0000] | — | +0.0000 / −0.0000 | not tested |
| PS_style_ridge | local | 1,600 | 1.3578 | +0.0423 [+0.0290; +0.0558] | +0.0462 | +0.0000 [+0.0000; +0.0000] | 1.303 | +0.0001 / −0.0439 | not tested |
| P2_domain_ridge | local | 1,600 | 1.3690 | +0.0534 [+0.0395; +0.0674] | +0.0574 | +0.0000 [+0.0000; +0.0000] | 1.902 | −0.0000 / −0.0326 | not tested |
| P3_factor_model | local | 1,600 | 1.3355 | +0.0200 [+0.0122; +0.0278] | +0.0239 | +0.0981 [+0.0775; +0.1192] | 0.963 | +0.0000 / −0.0661 | +0.0180 [−0.0029; +0.0390] |
| P4_item_ridge | local | 1,600 | 1.3155 | +0.0000 [+0.0000; +0.0000] | +0.0040 | +0.0936 [+0.0756; +0.1118] | 1.000 | −0.0000 / −0.0861 | not tested |
| P5_knn | local | 1,600 | 1.3379 | +0.0223 [+0.0115; +0.0332] | +0.0263 | +0.0601 [+0.0465; +0.0741] | 1.737 | +0.0000 / −0.0638 | +0.0125 [−0.0047; +0.0297] |
| P6_softimpute | local | 1,600 | 1.3281 | +0.0125 [+0.0047; +0.0201] | +0.0165 | +0.0826 [+0.0640; +0.1022] | 1.267 | +0.0000 / −0.0736 | +0.0084 [−0.0120; +0.0288] |
| P7_hgb | local | 1,600 | 1.3543 | +0.0387 [+0.0290; +0.0484] | +0.0427 | +0.0789 [+0.0624; +0.0957] | 0.995 | −0.0000 / −0.0473 | +0.0152 [+0.0012; +0.0293] |
| T0_text_ridge | local | 1,600 | 1.3887 | +0.0732 [+0.0572; +0.0893] | +0.0771 | −0.0022 [−0.0042; −0.0001] | 2.636 | −0.0000 / −0.0129 | −0.0082 [−0.0309; +0.0144] |
| H9a_text_rule | local | 1,600 | 1.5869 | +0.2713 [+0.2484; +0.2936] | +0.2753 | −0.0020 [−0.0034; −0.0005] | 1.212 | +0.1640 / +0.0213 | −0.0077 [−0.0297; +0.0143] |
| H9b_abdurahman | local | 1,600 | 1.6180 | +0.3025 [+0.2807; +0.3247] | +0.3064 | +0.0187 [+0.0131; +0.0244] | 0.863 | +0.1747 / +0.0417 | +0.0042 [−0.0119; +0.0203] |
| H9b_abdurahman_K5 | local | 1,600 | 1.9189 | +0.6033 [+0.5735; +0.6335] | +0.6073 | +0.0046 [−0.0010; +0.0104] | 0.546 | +0.2378 / +0.2795 | −0.0054 [−0.0199; +0.0092] |
| P4cv_ridge | local | 1,600 | 1.3116 | −0.0040 [−0.0061; −0.0018] | +0.0000 | +0.0921 [+0.0746; +0.1102] | 1.152 | −0.0000 / −0.0900 | not tested |
| PS_plus_P4 | local | 1,600 | 1.3153 | −0.0002 [−0.0049; +0.0045] | +0.0037 | +0.0861 [+0.0696; +0.1029] | 0.944 | +0.0001 / −0.0864 | −0.0062 [−0.0287; +0.0164] |
| VM1 | local | 1,600 | 1.3138 | −0.0017 [−0.0026; −0.0009] | +0.0022 | +0.0916 [+0.0741; +0.1093] | 1.041 | −0.0000 / −0.0878 | −0.0158 [−0.0417; +0.0102] |
| VM1_v11_best_mix | local | 1,600 | 1.3119 | −0.0036 [−0.0057; −0.0014] | +0.0004 | +0.0924 [+0.0750; +0.1103] | 1.086 | −0.0000 / −0.0896 | −0.0009 [−0.0262; +0.0243] |
| ridge_a3 | local | 1,600 | 1.3164 | +0.0008 [+0.0006; +0.0011] | +0.0048 | +0.0937 [+0.0757; +0.1119] | 0.983 | −0.0000 / −0.0852 | not tested |
| ridge_a100 | local | 1,600 | 1.3139 | −0.0017 [−0.0023; −0.0010] | +0.0023 | +0.0934 [+0.0755; +0.1116] | 1.042 | −0.0000 / −0.0878 | +0.0079 [−0.0155; +0.0313] |
| ridge_a1000 | local | 1,600 | 1.3140 | −0.0015 [−0.0070; +0.0039] | +0.0024 | +0.0860 [+0.0696; +0.1027] | 1.459 | +0.0000 / −0.0876 | −0.0045 [−0.0287; +0.0197] |
| ridge_a3000 | local | 1,600 | 1.3291 | +0.0136 [+0.0041; +0.0231] | +0.0175 | +0.0723 [+0.0586; +0.0865] | 2.103 | +0.0000 / −0.0725 | not tested |
| T1_personal_lora | T1 | 1,600 | 1.8829 | +0.5673 [+0.5320; +0.6032] | +0.5713 | +0.0141 [+0.0058; +0.0225] | 0.483 | +0.1205 / +0.3607 | +0.0071 [−0.0069; +0.0210] |
| t5-2b-real | T5 | 1,600 | 1.5986 | +0.2830 [+0.2606; +0.3055] | +0.2870 | +0.0059 [+0.0019; +0.0097] | 2.212 | +0.2034 / −0.0065 | +0.0047 [−0.0079; +0.0173] |

## Negative control target (v3.4 §4.3)

| X | (a) coverage | (a′) coverage C̄ | (b) mean C̃ [90 % CI mean] | boundary | v3 (4040) | defect |
|---|---|---|---|---|---|---|
| PS_style_ridge | — | — | — | — | — | not applicable (d ≡ 0: C = 0 by construction (invariant to permutation within key); criterion not applicable) |
| P2_domain_ridge | — | — | — | — | — | not applicable (d ≡ 0: C = 0 by construction (invariant to permutation within key); criterion not applicable) |
| P3_factor_model | 90/100 | 94/100 | +0.0024 [+0.0005; +0.0042] | ±0.0234 | fails | no |
| P4_item_ridge | 91/100 | 95/100 | +0.0022 [+0.0006; +0.0037] | ±0.0234 | fails | no |
| P5_knn | 89/100 | 90/100 | +0.0014 [+0.0002; +0.0026] | ±0.0234 | fails | no |
| P6_softimpute | 88/100 | 95/100 | +0.0027 [+0.0008; +0.0045] | ±0.0234 | fails | no |
| P7_hgb | 94/100 | 96/100 | +0.0022 [+0.0008; +0.0036] | ±0.0234 | passes | no |
| T0_text_ridge | 89/100 | 95/100 | −0.0000 [−0.0002; +0.0001] | ±0.0234 | passes | no |
| H9a_text_rule | 91/100 | 97/100 | −0.0001 [−0.0002; +0.0001] | ±0.0234 | passes | no |
| H9b_abdurahman | 88/100 | 96/100 | +0.0001 [−0.0004; +0.0006] | ±0.0234 | passes | no |
| H9b_abdurahman_K5 | 89/100 | 96/100 | −0.0005 [−0.0011; −0.0000] | ±0.0234 | passes | no |
| P4cv_ridge | 89/100 | 94/100 | +0.0022 [+0.0006; +0.0037] | ±0.0234 | fails | no |
| PS_plus_P4 | 89/100 | 94/100 | +0.0020 [+0.0005; +0.0034] | ±0.0234 | passes | no |
| VM1 | 89/100 | 94/100 | +0.0021 [+0.0006; +0.0037] | ±0.0234 | fails | no |
| VM1_v11_best_mix | 88/100 | 94/100 | +0.0020 [+0.0004; +0.0035] | ±0.0234 | passes | no |
| ridge_a3 | 91/100 | 95/100 | +0.0022 [+0.0006; +0.0037] | ±0.0234 | fails | no |
| ridge_a100 | 90/100 | 94/100 | +0.0022 [+0.0006; +0.0037] | ±0.0234 | fails | no |
| ridge_a1000 | 89/100 | 94/100 | +0.0020 [+0.0006; +0.0035] | ±0.0234 | passes | no |
| ridge_a3000 | 89/100 | 94/100 | +0.0017 [+0.0005; +0.0029] | ±0.0234 | passes | no |
| T1_personal_lora | 90/100 | 94/100 | +0.0000 [−0.0008; +0.0008] | ±0.0234 | passes | no |
| t5-2b-real | 85/100 | 96/100 | −0.0003 [−0.0006; +0.0000] | ±0.0234 | passes | no |

Result: passed by all X ((a), (a′), (b))

## Control of leakage into training (v3.4 §5)

| X | mandatory | mean C̃ | 99 % CI of the mean | passes | MSE − MSE(P1) |
|---|---|---|---|---|---|
| PS_style_ridge | yes | +0.0000 | [+0.0000; +0.0000] | yes | +0.0115 |
| P2_domain_ridge | yes | +0.0000 | [+0.0000; +0.0000] | yes | +0.0015 |
| P3_factor_model | yes | +0.0004 | [−0.0017; +0.0024] | yes | +0.0082 |
| P4_item_ridge | yes | −0.0001 | [−0.0017; +0.0014] | yes | +0.0137 |
| P5_knn | yes | +0.0005 | [−0.0009; +0.0019] | yes | +0.0136 |
| P6_softimpute | yes | +0.0013 | [−0.0028; +0.0053] | yes | +0.0088 |
| P7_hgb | yes | +0.0003 | [−0.0011; +0.0017] | yes | +0.0299 |
| T0_text_ridge | yes | +0.0000 | [−0.0000; +0.0001] | yes | +0.0003 |
| P4cv_ridge | yes | −0.0001 | [−0.0016; +0.0014] | yes | +0.0093 |
| PS_plus_P4 | yes | −0.0001 | [−0.0015; +0.0014] | yes | +0.0222 |
| VM1 | yes | −0.0001 | [−0.0016; +0.0014] | yes | +0.0118 |
| VM1_v11_best_mix | desc. | −0.0001 | [−0.0016; +0.0014] | yes | +0.0123 |
| ridge_a3 | desc. | −0.0001 | [−0.0017; +0.0014] | yes | +0.0144 |
| ridge_a100 | desc. | −0.0001 | [−0.0016; +0.0014] | yes | +0.0122 |
| ridge_a1000 | desc. | −0.0000 | [−0.0014; +0.0013] | yes | +0.0049 |
| ridge_a3000 | desc. | +0.0000 | [−0.0011; +0.0011] | yes | +0.0019 |

Result: passed by all mandatory X

## S‑dup (v3.1)

Excluded: (a) 1, (b) 1. IPIP‑4: code exercise (test IPIP‑4 vs. training IPIP‑4 and IPIP‑1…3); pairings and 50 splits rebuilt; training SD for S1p taken from the main analysis (A8)

| Hypothesis | main | S‑dup(a) | S‑dup(b) | robust |
|---|---|---|---|---|
| H1 | confirmed | confirmed | confirmed | yes |
| H1+ | confirmed | confirmed | confirmed | yes |
| H2a | confirmed | confirmed | confirmed | yes |
| H2b | confirmed | confirmed | confirmed | yes |
| H3 | insufficient precision | insufficient precision | insufficient precision | yes |
| H4 | not tested (no R5) | not tested (no R5) | not tested (no R5) | yes |
| H9 | not tested (no R5) | not tested (no R5) | not tested (no R5) | yes |
| H10a | not tested (no R5) | not tested (no R5) | not tested (no R5) | yes |
| H10b | not tested (no R5) | not tested (no R5) | not tested (no R5) | yes |
| H11a | confirmed | confirmed | confirmed | yes |
| H11b | confirmed | confirmed | confirmed | yes |
| H11c | not tested | not tested | not tested | yes |
| H12a | not tested | not tested | not tested | yes |
| H12b | not tested | not tested | not tested | yes |
| H12c | not tested | not tested | not tested | yes |

## Technical allowance (training people)

| X | valid | signal SD | passed |
|---|---|---|---|
| T1_personal_lora | 1.000 | 0.754 | yes |
| t5-2b-real | 1.000 | 0.167 | yes |

## Technical gate R5 / R5-icl by training people responses (v3.7; before test data)

| X | people with real | valid | SD between people | Var repeat | signal SD | passed |
|---|---|---|---|---|---|---|
| base:qwen3.5-397b | 400 | 1.0000 | 0.297 | 0.0198 (100 people) | 0.264 | yes |
| base:deepseek-v4-flash | 400 | 1.0000 | 0.150 | 0.0102 (100 people) | 0.107 | yes |
| base:glm-5.2 | 400 | 1.0000 | 0.231 | 0.0217 (100 people) | 0.177 | yes |
| base:gemma-4-31b-it | 400 | 1.0000 | 0.267 | 0.0123 (100 people) | 0.237 | yes |
| base:glm-5.3-flash | — | — | — | — | — | no training cache |
| base:qwen3.8-27b | — | — | — | — | — | no training cache |
| base:gemma-4-26b-a4b-it | — | — | — | — | — | no training cache |
| icl:qwen3.5-397b | — | — | — | — | — | no training cache |
| icl:deepseek-v4-flash | — | — | — | — | — | no training cache |
| icl:glm-5.2 | — | — | — | — | — | no training cache |
| icl:gemma-4-31b-it | 39 | 1.0000 | 0.233 | 0.0000 (0 people) | 0.233 | yes |

## Self-checks

| Check | expected | obtained | ok |
|---|---|---|---|
| MSE(P4), 1,600 | 1.3155 (R6/R7) | 1.3155365472 | ✓ |
| C(P4), partition 8149 | 0.0902 | 0.0902383422 | ✓ |
| C̄(P4), 50 partitions | 0.0936 | 0.0936206334 | ✓ |
| MSE(P4-CV) | 1.3116 | 1.3115833069 | ✓ |
| Δ(P4-CV − P4) | −0.0040 | -0.0039532403 | ✓ |
| S1(P4) registered | −0.0372 | -0.0372328486 | ✓ |
| S1c_LOO(P4) | −0.0002 | -0.0001562785 | ✓ |
| C linear formula = r7.pairing_values (max |Δ| by pairs) | < 1e-12 | 8.9e-16 | ✓ |
| C̄ and ψ = calibration_v34.MultiPair | < 1e-12 | 1.0e-15 | ✓ |
| ridge path (α 3/30/100/300/1000/3000) = files pred-* (real and each permutation) | < 1e-8 | 1.2e-13 | ✓ |
| P3_factor_model: Δ to P4 and C as in R7 v1.2 | +0.0200 / 0.0993 | +0.0200 / 0.0993 | ✓ |
| P3_factor_model: D (L/D) as in R7 | -0.06611 | -0.06611 | ✓ |
| P5_knn: Δ to P4 and C as in R7 v1.2 | +0.0223 / 0.0319 | +0.0223 / 0.0319 | ✓ |
| P5_knn: D (L/D) as in R7 | -0.06379 | -0.06379 | ✓ |
| P6_softimpute: Δ to P4 and C as in R7 v1.2 | +0.0125 / 0.0641 | +0.0125 / 0.0641 | ✓ |
| P6_softimpute: D (L/D) as in R7 | -0.07356 | -0.07356 | ✓ |
| P7_hgb: Δ to P4 and C as in R7 v1.2 | +0.0387 / 0.0729 | +0.0387 / 0.0729 | ✓ |
| P7_hgb: D (L/D) as in R7 | -0.04733 | -0.04733 | ✓ |
| H9b_abdurahman: Δ to P4 and C as in R7 v1.2 | +0.3025 / 0.0207 | +0.3025 / 0.0207 | ✓ |
| H9b_abdurahman: D (L/D) as in R7 | +0.04169 | +0.04169 | ✓ |
| T0_text_ridge: Δ to P4 and C as in R7 v1.2 | +0.0732 / -0.0009 | +0.0732 / -0.0009 | ✓ |
| T0_text_ridge: D (L/D) as in R7 | -0.01290 | -0.01290 | ✓ |
| H9a_text_rule: Δ to P4 and C as in R7 v1.2 | +0.2713 / -0.0018 | +0.2713 / -0.0018 | ✓ |
| H9a_text_rule: D (L/D) as in R7 | +0.02128 | +0.02128 | ✓ |
| V-M1: Δ to P4 | −0.0017 [−0.0026; −0.0009] (log) | -0.0017 [-0.0026, -0.0009] | ✓ |
| S1p via path ridge_a100 = v3.4 §2.5 / part-ipip4-s1 (point; full SE) | +0.0079 [-0.015, 0.031] | +0.0079 [-0.015, 0.031] | ✓ |
| S1p via path ridge_a1000 = v3.4 §2.5 / part-ipip4-s1 (point; full SE) | -0.0045 [-0.029, 0.02] | -0.0045 [-0.029, 0.02] | ✓ |
| S1p via path P3_factor_model = v3.4 §2.5 / part-ipip4-s1 (point; full SE) | +0.0180 [-0.003, 0.039] | +0.0180 [-0.003, 0.039] | ✓ |
| S1p via path P5_knn = v3.4 §2.5 / part-ipip4-s1 (point; full SE) | +0.0125 [-0.005, 0.03] | +0.0125 [-0.005, 0.03] | ✓ |
| S1p via path P7_hgb = v3.4 §2.5 / part-ipip4-s1 (point; full SE) | +0.0152 [0.001, 0.029] | +0.0152 [0.001, 0.029] | ✓ |
| S1p via path H9b_abdurahman = v3.4 §2.5 / part-ipip4-s1 (point; full SE) | +0.0042 [-0.012, 0.02] | +0.0042 [-0.012, 0.02] | ✓ |
| T5-2B-real: MSE and C̄ as in adapter-identity-t5-ipip4.json | 1.598573 / 0.002653 | 1.598573 / 0.002653 | ✓ |
| neg. control: mean C̃(P4) over 100 permutations | +0.0022 (v3.4 §4.3) | +0.0022 | ✓ |
| neg. control (a): coverage P4, block 4041–4140 | 91/100 (part-coverage) | 91/100 | ✓ |
| neg. control (a′): coverage C̄ by influence of P4 | 0.94 (part-pairs2, ±1.645·SE) | 0.95 (percentiles) | ✓ |
| leakage: P4_item_ridge mean C̃ = part-trainperm2 (φ = 0) | -0.00013 | -0.00013 | ✓ |
| leakage: P3_factor_model mean C̃ = part-trainperm2 (φ = 0) | +0.00036 | +0.00036 | ✓ |
| leakage: P5_knn mean C̃ = part-trainperm2 (φ = 0) | +0.00047 | +0.00047 | ✓ |
| t5_inputs_test4_perms_equal_shared | true | True | ✓ |
| t5_inputs_test4_real_histories_equal | true | True | ✓ |

## Not ready / not tested

- R5: no data (cache/array missing)
- R5-icl: no data (cache/array missing)
- R5-secondary:glm-5.3-flash: no data (cache/array missing)
- R5-secondary:qwen3.8-27b: no data (cache/array missing)
- R5-secondary:gemma-4-26b-a4b-it: no data (cache/array missing)
- t5-9b-real: file work/t5/probs/probs-t5-9b-real.npz missing (GPU queue)
- t5-9b-perm: file work/t5/probs/probs-t5-9b-perm.npz missing (GPU queue)
- t5-4b-real: file work/t5/probs/probs-t5-4b-real.npz missing (GPU queue)
- t5-4b-perm: file work/t5/probs/probs-t5-4b-perm.npz missing (GPU queue)
- r3-4b-base: file work/t5/probs/probs-r3-4b-base.npz missing (GPU queue)
