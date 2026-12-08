---
title: "Text vs. Cohort — Amendment v3.10 (Exchange Rate "Model ↔ People": Scaling N*, Structure vs. Level, Hybrid Inflection Point)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.10
amends: "[[text-vs-cohort-plan-v3]] (H4, H10), [[text-vs-cohort-plan-v3.6]] (cohort curve), [[text-vs-cohort-plan-v3.8]] (E11)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.10

**When.** 2026-12-05, before unsealing IPIP-5 and before any analyses of R5 on IPIP-5 (calls are ongoing, responses have not been viewed; R5 on training people has been collected but not analyzed). No new API calls are required: everything is calculated on forecasts that are already included in the manifest (v3.6).

## Q1. Scaling the Exchange Rate (H14, co-primary descriptive + one test)
- N*(X) per v3 H4 / v3.6 (envelope min(P1_N, P4_N), 200 subsamples) is calculated for **all** X that passed admission: T5 2B/4B/9B/27B (27B — on its own 800), R5 ×4, R5-icl ×4 (on its own people), T1, T2, text-only without cohort.
- **H14 (scale).** Spearman ρ between log(number of parameters) and N* across the T5 series (4 points) and across the R5 series (4 points, sizes from model cards; MoE — by total number of parameters). Descriptive, with bootstrapping over people for N*. Author's prediction: N* ≤ 50 for all X; growth with size is insignificant.

## Q2. Structure vs. Level (H15, descriptive)
- For each LLM-X: share of P4 loss attributable to level, L/(MSE(X) − MSE(P4)) (if denominator > 0), and C̃(X)/C̃(P4). Compared with E11 kernel similarity (N_eq). Prediction: for fine-tuned and prompt-LLMs, level ≥ 50% of loss, and C̃ > 0 with lower bound > 0 for at least some LLMs.

## Q3. Breakpoint of the hybrid (H16, confirming on IPIP‑5)
- **Hybrid X‑cal_N:** for each target item j, linear calibration ŷ = a_j + b_j·E[X], estimated on N training IPIP‑4 from subsamples of the cohort curve (the same 200 subsamples, seed 6060, v3.6) based on X predictions on the training people. For R5, training people are 0–399 (subsamples N ≤ 400 are taken from 0–399 by the same generator, `default_rng(6061)`); for T5, training people are 0–399; for N ≤ 2, only shift a_j (b_j = 1).
- Grid N ∈ {2, 5, 10, 20, 50, 100, 200, 400}. Competitor — envelope min(P1_N, P4_N) on the same N (cohort curve).
- **H16.** N_x(X) is the smallest N at which the median MSE of the cohort envelope ≤ median MSE of X‑cal_N. Confirmation of "LLM prior is valuable with a small cohort": for the best X (selected on training people by MSE of X‑cal_20), there exists N ≤ 20 where ΔN = MSE(X‑cal_N) − MSE(envelope_N) < 0 with an upper 95 % CI bound (bootstrap people × subsamples) < 0. Refutation: for all N ≤ 20, the lower bound of ΔN > 0. Otherwise — insufficient precision. Author's prediction: confirmed, N_x ≤ 20.
- The ΔN curve by N is reported for all LLM‑X.

## Connection with E11
- N_eq (E11b, core) and N\* (behavior) are compared across models (Spearman; descriptively).
