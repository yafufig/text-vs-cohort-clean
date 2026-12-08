---
title: "Text against cohort — amendment v3.2 (LLM with cohort in context, series by size, stability, method V)"
type: plan-amendment
created: 2026-12-04
status: pre-registered
version: v3.2
amends: "[[text-vs-cohort-plan-v3]], [[text-vs-cohort-plan-v3.1]]"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.2

**When.** 2026-12-04, before any predictions on test people IPIP-4 for new variants and before any predictions on IPIP-5. On training people IPIP-4, only pilot R5 of 20 people is running. IPIP-5 responses were not read.

**Why.** The rigor review (§5, "What would change the assessment") requires in the ladder an LLM approach that sees **the same cohort**. The gap review requires a class of 7–9B models. The user allowed Adaption expenses without saving and requested measurements with different parameters for representativeness. Everything new here is **secondary or co-primary with an explicit mark**. v3 thresholds do not change.

## 1. R5-icl: LLM with cohort in context (co-primary approach, H12)

- **What.** The same 4 host models and decoding R5 (`reasoning_effort=none`, 1,500 tokens, JSON with probabilities). Into the prompt, before the person's history, **k = 50 training people IPIP-4** are added in a compact table:
  - texts of 30 items (20 history + 10 target C) are listed once;
  - then 50 rows of numbers: 20 history responses | 10 responses to C.
- **Selection of examples.** For each call — random 50 out of 2,000 training (seed `70000 + person number`). Identical for real and perm of one person.
- **Conditions.** real, 4 perm (permutation of only the target person's history; cohort examples do not change).
- **Approach without cohort against approach with cohort.** This is exactly the comparison of Holtdirk et al. 2026 (ICL imputation) on our equal input.
- **H12 (co-primary).**
  - H12a: Δ = MSE(R5-icl) − MSE(P4). Confirmation of "not better than ridge": lower bound > −0.02. Refutation: upper bound < −0.02 (Holm across 4 models).
  - H12b: MSE(R5-icl-stack) − MSE(P4), rule H10b (−0.005).
  - H12c: sign of C̃(R5-icl), rule H2b for T1/T2/T5 (prediction — lower bound > 0).
- **Volume.** Training IPIP-4: 0–199 (only for stack parameters and `k`). Test IPIP-4: 1,600 (exploration). IPIP-5: 1,600 (confirmation). If the model cost in the pilot exceeds 1 USD per person, the 800 rule is used — recorded before launch.

## 2. Series of adapters by size (refinement of T5, protocol T5 v1.1)

| Code | Base | Estimate | Role |
|---|---|---|---|
| T5‑2B | `Qwen/Qwen3.5-2B` | CPU | size series |
| T5‑4B | `Qwen/Qwen3.5-4B` | CPU, rule 800 | size series; **spare model H11** |
| T5 (9B) | `Qwen/Qwen3.5-9B` | GPU | **main H11** |
| T5‑27B | `Qwen/Qwen3.6-27B` | GPU | size series |

- Recipe and line format — T5 v1.0 (= R3 v1.1) for all sizes. For each size also T5‑perm. T5‑rep — only for 9B and 4B.
- **Replacement rule, recorded in advance.** If 9B predictions on IPIP‑5 are not saved by task 15, H11 is checked on T5‑4B and reported as "class 4B", not 7–9B. The decision is recorded in the log before task 15.
- **Size series (descriptive):** MSE, Δ to P4, C̃ and S1 as functions of model size. This is the response to the objection "larger models will outperform ridge".

## 3. Extended set of host models R5 (secondary)

To the four main ones are added `glm-5.3-flash`, `qwen3.8-27b`, `gemma-4-26b-a4b-it`. The mode is the same. Predictions on test IPIP‑4 and on IPIP‑5. Verdicts H1–H4 and H10 for them are reported as secondary. They are not included in the Holm main hypotheses.

## 4. R5 robustness to parameters (secondary, only test IPIP‑4, first 800)

For qwen3.5‑397b and glm‑5.2:
- **R5‑T1:** `temperature=1`, 5 independent calls, probabilities are averaged;
- **R5‑point:** answer is one digit per item instead of a distribution;
- **R5‑cot:** `reasoning_effort=low` with a limit of 6,000 tokens, if the model accepts. Refusals are reported as the result.

Metrics: MSE, L/D, C̃. No verdicts. The goal is to show that the conclusion does not rest on a single decoding choice.

## 5. Method V: clusters and images (user decision; formulations per `manuscript/reviews/2026-12-04-clustering-search.md`)

- **V-M1, mixture of response styles (secondary, H13).**
  - Models: GMM-conditional expectation of the target given known history (full covariance) and mixture of regressions.
  - Number of components — by 5-fold CV on training IPIP-4 from {1, 2, 3, 4, 6, 8, 12}; with one component the model is linear.
  - Competitors: P4, PS + P4, P5.
  - H13: Δ = MSE(V-M1) − MSE(P4). Confirmation of benefit: upper bound < -0.01. Refutation: lower bound > -0.01 or CV selected 1 component. Author's prediction — refutation.
- **V-M2, type as carrier of prior knowledge (exploratory).**
  - Person → component V-M1 → (a) type image (corrected render, `l4_shape` v2), (b) textual description of type → VLM qwen3.5-397b / gemma-4-31b-it predicts the target.
  - Cohort grid N ∈ {25, 50, 100, 200}. Competitors: P1 and P4 at the same N, R5 on raw history, text versus image.
  - Only test IPIP-4, first 800. Does not transfer to IPIP-5. Enters the main text only if image is better than text and better than P4 at N = 50.
- H5–H8 v2 remain deduced.

## 6. Budget (amendment v3 §11)

| Block | Limit |
|---|---|
| R5 (4 main + 3 secondary models; training people, test people, IPIP-5) and stability | 1,200 USD |
| R5-icl | 1,200 USD |
| Adapters: T5 series (2B, 4B, 9B, 27B; perm; rep) and R3b | 1,600 USD |
| Method V | 300 USD |
| Reserve | 200 USD |

There are three keys (slots 1–3), therefore the total limit is 4,500 USD.
