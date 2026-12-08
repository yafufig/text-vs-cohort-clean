---
title: "Text vs. Cohort — Amendment v3.8 (E11: Platonic Core of Items — Convergence of LLM Representations to the Human Core)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.8
amends: "[[text-vs-cohort-plan-v3]] (secondary), [[text-vs-cohort-experiments]] E10"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.8 — E11 (exploratory, no verdicts; IPIP‑5 not used)

**Basis.** Huh, Cheung, Wang, Isola (2024), *The Platonic Representation Hypothesis* (arXiv:2405.07987): representations of different models converge to a common statistical model of reality; similarity is measured via cores (mutual‑kNN). For questionnaire items, "reality" is the core of joint human responses. Recorded prior to any E11 calculations.

## Data and Cores
- **Human Core** K_people: Pearson correlations of 50 IPIP‑50 items across 2,000 training people IPIP‑4 (key is accounted for: reverse items as is, core is signed; additionally |r|). **Independent "Reality"** K_ref: the same correlations across 1,600 test people IPIP‑1 (unsealed, non-overlapping with IPIP‑4).
- **Model Cores** K_m: cosine similarities of representations of 50 item texts (same texts as in prompts): (a) embeddings nli‑roberta‑large and Qwen3‑Embedding‑0.6B (already calculated, work/r7); (b) hidden states (mean across tokens, layers: last and middle) Qwen3.5‑2B/4B/9B, Qwen3.6‑27B, gemma‑3‑4b‑pt, Qwen3‑4B‑Base; (c) same bases with adapters T5‑real and T5‑perm (and T2/R3); (d) host R5 (qwen3.5‑397b, deepseek‑v4‑flash): correlation estimate of 1,225 item pairs on scale −1…1 (E10; reasoning none, temperature 0).

## Metrics
- mutual‑kNN alignment (as in PRH; k = 5 for 50 items; descriptively k ∈ {3, 5, 10}); RSA — Spearman of upper triangles; linear CKA. Null — permutation of item labels (1,000), CI — bootstrap of people for K_people/K_ref (1,000, seed 4242).

## Analyses (descriptive)
- **E11a** — similarity of K_m to K_ref as a function of size/family; inter-model similarity (PRH core).
- **E11b** — N-equivalent: K_N from N ∈ {5, 10, 20, 50, 100, 200, 500, 2,000} random training people IPIP‑4 (200 subsamples, seed 7171); N_eq(m) — smallest N at which median similarity of K_N to K_ref ≥ similarity of K_m to K_ref.
- **E11c** — shift toward human core from training: Δ = align(K_{T5-real}, K_ref) − align(K_base, K_ref) versus the same for T5‑perm; bootstrap across items (1,000).
- **E11d** — link between similarity and behavior: Spearman between align(K_m, K_ref) and (C̃, Δ to P4) across all X where both core and predictions exist (T0, H9‑a/b, T5‑series, R5).

## Author's predictions (recorded in advance)
Similarity increases with size, but N_eq of the best model ≤ 50 people; T5-real shifts the core toward people more strongly than T5-perm; core similarity is weakly associated with accuracy (level L dominates LLM error).
