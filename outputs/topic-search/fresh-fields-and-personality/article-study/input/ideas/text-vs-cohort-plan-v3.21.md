---
title: "Text vs. Cohort — Amendment v3.21 (Independent Verification of the Finding 'Hybrid R5 Gemma Outperforms Small Cohort' on IPIP‑5 Reserve)"
type: plan-amendment
created: 2026-12-06
status: pre-registered
version: v3.21
amends: "[[text-vs-cohort-plan-v3]] §3.1 (reserve), v3.10 H16, v3.14"
methodology: quantitative
reserve_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.21

**When and why.** 2026‑12‑06, after confirmatory analysis of IPIP‑5. There H16 (selection of the best candidate based on training people) yielded "insufficient precision", but in the descriptive table for H16 the hybrid X‑cal_N for **R5 Gemma‑4‑31B (base)** was below the cohort envelope: Δ₅₀ −0.015 [−0.025; −0.004], **Δ₁₀₀ −0.023 [−0.032; −0.013]**, Δ₂₀₀ −0.018 [−0.026; −0.006]. This is a finding after data inspection; on IPIP‑5 it is not confirmatory. §3.1 of plan v3 permits using the IPIP‑5 reserve (4,317 rows after the first 1,600 in fixed order) only if the plan version is recorded before reading the rows. The reserve rows were not read: neither history responses nor targets.

## Hypothesis H16‑G

The Gemma‑4‑31B‑cal_N hybrid (recipe v3.14 unchanged: calibration of R5 Gemma base predictions by N training people from IPIP‑4 with slope compression b̂ = 1 + (b − 1)·N/(N + 20), 200 subsamples, `default_rng(6061)`) is more accurate than the cohort envelope min(P1_N, P4_N) at the same N (curve v3.6, `seed 6060`) on new people.

- **Data.** IPIP‑5 reserve: the first **800** rows of the reserve in fixed order (indices 1,600–2,399 of the list `ipip5_access`). Histories (40 columns) — for model queries; targets C — only after committing the reserve prediction manifest.
- **X.** R5 `gemma-4-31b-it`, base variant (same prompt, real / perm / none conditions, same call parameters as in R5 IPIP‑5). Calibration — on the same IPIP‑4 training people 0–399 as in the confirmatory analysis.
- **Statistics.** Δ_N = median_s MSE(X‑cal_N) − median_s MSE(envelope_N) over 200 subsamples (v3.14 §4), 95 % CI — bootstrap over people × subsamples, as in H16.
- **Primary rule (one test, without Holm): N = 100.**
  - confirmed: upper bound of 95 % CI for Δ₁₀₀ < 0;
  - refuted: lower bound > 0;
  - otherwise — insufficient precision.
- **Secondary (descriptive):** Δ₅₀, Δ₂₀₀; MSE(X) and Δ relative to P4/P4‑CV on the reserve (repeat of H1 on new people); C̃̄ Gemma.
- **Author's forecast:** Δ₁₀₀ < 0, but smaller in magnitude than on IPIP‑5 (regression to the mean after selection).

## Procedure and seal

1. Reserve loading code (histories only) and a seal on the reserve targets: the target loader refuses until `A/ipip5-reserve-predictions-manifest.json` with sha256 of Gemma predictions on 800 people is committed.
2. Collection of R5 Gemma on the reserve via Adaption (all keys).
3. Technical acceptance: ≥ 95 % valid; otherwise "not tested".
4. Commit manifest → one analysis run → H16‑G verdict. The result is reported in the article as "independent verification of the finding after unsealing", separately from the confirmation block.

## Budget

Adaption: ≈ 9,000 calls to Gemma‑4‑31B (per user instruction "do not spare money"). vast.ai is not used.
