---
title: "Text versus cohort — amendment v3.18 (classical glyphs in E11e and V‑M2‑lite: Chernoff faces, Andrews curves, color)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.18
amends: "[[text-vs-cohort-plan-v3.9]], [[text-vs-cohort-plan-v3.13]]"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.18 (exploration, open IPIP‑4; prior to calculations of E11e and V‑M2‑lite)

**Rationale.** Renders from the previous audit (manuscript §3.7, §4.8; prototypes/): L2a face (Chernoff 1973), L2b curve (Andrews 1972), L3 color (Valdez & Mehrabian) passed audit C1–K4, but were not used in new experiments; comparison of encodings — what is absent in SuperTML/IGTD/Daswani 2024 (they compare with their own baseline models).

1. **E11e:** L2a, L2b, L3 are added to L1a and L6 (the same 400 test IPIP‑4; history profile render — 6 dimensions, as in the audit: 4 history domains + agreement + extremeness, ν = 0). Readers: Qwen3.5‑9B, gemma‑3‑4b (MLLM), I‑JEPA. Question (descriptive): which encoding yields the core of people, closest to the core of history responses and C responses (mutual‑kNN k ∈ {3,5,10,20}, RSA, CKA, null — permutation of people).
   - Note: L2a/L2b/L3 encode 6 aggregates, L1a — all 20 responses; therefore the "encoding" comparison is confounded with "information volume" — reported as a limitation; for fairness L1a‑agg is added (bar charts of the same 6 aggregates).
2. **V‑M2‑lite:** + channel L2a (face) for qwen3.5‑397b: train 0–49 (real), test 0–199 (real + 4 perm) — at the end of the R5 queue; metrics as v3.9.
3. **Author's prediction:** by core similarity with responses L1a > L1a‑agg ≈ L2b > L3 ≈ L2a; by prediction the face is no better than bar charts.
