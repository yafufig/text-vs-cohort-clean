---
title: "Text vs. Cohort — Amendment v3.15 (E11f: 'Plato's Key' for people — transferring knowledge about a person between models with a single rotation)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.15
amends: "[[text-vs-cohort-plan-v3.8]], [[text-vs-cohort-plan-v3.9]], [[text-vs-cohort-plan-v3.13]]"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.15 — E11f (exploration, open IPIP‑4; recorded before calculations)

**Basis.** Cheng, Liu, Yau, Ré (Stanford Hazy Research, 2026), "Plato's Key": representations of independently trained frozen LLMs are linked by a single orthogonal rotation (+ common scale), through which one model reads facts from the representations of another (metadata and numbers — verify against the primary source before citing). Related: PRH in Jacobian space (arXiv 2611.33304), PRH and JEPA (arXiv 2610.39302), "Back into Plato's Cave" (arXiv 2604.18572) — verify.

**Data.** Representations of profiles of the same 400 test IPIP‑4 (E11e): history text (template R3) → hidden states (mean across tokens, middle and last layer) in models: Qwen3.5‑2B/4B/9B, Qwen3.6‑27B, gemma‑3‑4b (base), T5‑9B‑real and T5‑9B‑perm (merged adapters); image L1a → Qwen3.5‑9B, gemma‑3‑4b, I‑JEPA.

**Procedure.** People 0–199 — "fitting", 200–399 — "evaluation" (fixed split; additionally 20 random splits, seed 9191).
1. Donor reader: ridge (α via 5‑fold CV on fitting) from donor space (PCA to 256 components on fitting) to 10 C answers (and, separately, to 20 history answers).
2. Key: orthogonal Procrustes with common scale from recipient to donor, estimated on fitting (same people, without C targets).
3. Transfer: donor reader on rotated recipient representations (evaluation). Metrics: MSE and profile correlation; **transfer share** = (MSE_P1 − MSE_transfer)/(MSE_P1 − MSE_own), where "own" is a reader trained on the recipient itself.
4. Pairs: size↔size, base↔T5‑real, T5‑real↔T5‑perm, text↔image (one model), LLM↔I‑JEPA.

**Author's predictions.** Transfer share between models of the same family ≥ 0.5; between text and image < 0.5; T5‑real → base transfers less than base → base (fine-tuning changes geometry); I‑JEPA ↔ LLM — the lowest.
