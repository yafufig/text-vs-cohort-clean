---
title: "Text vs. Cohort — Amendment v3.5 (T5 Robustness to Recipe and Model Family)"
type: plan-amendment
created: 2026-12-04
status: pre-registered
version: v3.5
amends: "[[text-vs-cohort-plan-v3]], [[text-vs-cohort-plan-v3.2]]"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.5

**When.** 2026-12-04, before launching the trainings described here and before any T5 predictions on test IPIP-4 and IPIP-5. IPIP-5 responses were not read. Predictions for a number of T5 models (2B/4B/9B) have not yet been calculated.

**Why.** The main expected objection to H11: "recipe R3 (2 epochs, lr 1e-4, r=16) is weak; one model family (Qwen)." The Adaption platform allows (a) delegating recipe selection to AutoScientist itself (iterative selection), (b) specifying a significantly stronger recipe, (c) training the same setup on other families. Everything below is **secondary, without verdicts**; Holm does not affect the main hypotheses. v3 thresholds do not change.

Reference (recorded before launches): `recommend_hyperparams` for dataset 9b-real suggests 1 epoch, lr 1e-5, r=16, dropout 0, warmup 0.1 — weaker than recipe R3. Training in the platform by default proceeds in format `data_format=chat` (SDK documentation); this aligns with the choice of "chat" format during reading (log, R3).

## 1. Variants (same CSV `train-real`, sha256 5109315f…, 40,000 rows)

| Code | Base | Recipe | Role |
|---|---|---|---|
| T5-auto-9B | `Qwen/Qwen3.5-9B` | no overrides, `max_iterations=3` (AutoScientist selects recipe itself) | "the best the platform does" |
| T5-hp-9B | `Qwen/Qwen3.5-9B` | LoRA r=64, alpha=128, dropout 0.05, all-linear, 4 epochs, lr 2e-4, cosine, warmup 0.03, `max_iterations=1` | strong fixed recipe |
| T5-G4B | `google/gemma-3-4b-pt` | recipe R3 (T5 v1.0), `max_iterations=1` | different family, base model |
| T5-OSS20B | `openai/gpt-oss-20b` | recipe R3, `max_iterations=1` | different family, MoE 21B |

If the platform rejects a parameter, the nearest permissible value is recorded in the log before reading predictions.

## 2. Evaluation

- Same evaluator (`adapter_identity_t5_gpu.py`, vLLM), same format selection by NLL on 200 training IPIP‑4, same technical gate (mass on digits > 0.9, ≥ 95 % valid).
- Splits: training IPIP‑4 0–399, test IPIP‑4 (1,600), IPIP‑5 (1,600, histories only). Predictions on IPIP‑5 are saved and hashed in the prediction manifest **before** unsealing, like all others.
- Metrics (descriptive): MSE, Δ vs P4 with 95 % CI, L/D, C̃, S1 (and S1c, if v3.4 is registered).
- **Author's forecast, recorded in advance:** no variant is more accurate than P4 by more than 0.02 (upper bound of Δ not below −0.02); for all, C̃ > 0 with lower bound > 0. If any variant refutes the first, this is reported in the main text as a limitation of H11 ("depends on recipe/family"), not as a verdict.

## 3. Budget

Block limit — 1,500 USD Adaption (from the user's total limit), vast.ai GPU — within the 20 USD allocated by the user for the entire adapter evaluation.
