---
title: "Text versus cohort — amendment v3.14 (clarifications of H16 and refutation rule prior to unsealing)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.14
amends: "[[text-vs-cohort-plan-v3.10]] (H16), [[text-vs-cohort-plan-v3]] §5 (refutation rule)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.14

**When and what was seen (disclosure).** 2026-12-05, prior to unsealing IPIP-5. A dry run of task 15 on the open IPIP-4 test (only T1 and T5-2B-real; R5 is not yet on the test) showed that the H16 calibration via OLS on N = 5–10 people is unstable: the mean ΔN is inflated (for T1 and T5-2B Δ₅ ≈ +0.8 > Δ₂; on synthetic data with real training predictions of R5 up to 18). The changes below are the elimination of a numerical defect and selection bias; on IPIP-4 they were not searched over by outcomes.

1. **The H16 calibration slope is shrunk toward 1:** b̂_j = 1 + (b_OLS,j − 1)·N/(N + 20); for N ≤ 2 — shift only (b = 1). The intercept is via OLS at the shrunk slope.
2. **H16 candidates** — only X with external (not training X itself) predictions on training people: R5 ×4, R5-icl ×4 (one's own person is excluded from the context), T1 (cross-fit, v3.6). T5/T2 — descriptively (their predictions on training 0–399 are given on the people on whom the adapter was trained).
3. **H16 grid:** N ∈ {2, 5, 10, 20, 50, 100, 200} (N = 400 is excluded: there is no v3.6 cohort curve point).
4. **Aggregation across subsamples:** the main ΔN statistic is the median across 200 subsamples (like N\* in v3 H4); the mean is reported alongside.
5. **Refutation rule (clarification of v3 §5):** "refuted" requires that the 95 % boundary lies on the far side of the threshold **and** the one-sided bootstrap-p after Holm within the hypothesis is < 0.05 (both conditions); for H3, v3.4 applies (only Holm-p and the priority of "refuted").
