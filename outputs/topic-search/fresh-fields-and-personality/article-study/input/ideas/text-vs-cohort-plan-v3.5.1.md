---
title: "Text vs. Cohort — amendment v3.5.1 (T5 with small batch: underfitting check)"
type: plan-amendment
created: 2026-12-04
status: pre-registered
version: v3.5.1
amends: "[[text-vs-cohort-plan-v3.5]]"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.5.1

**When and what is already visible (unsealing).** 2026-12-04, before launching the described trainings. T5-2B-real has already been computed on the open IPIP-4 test (exploration): MSE 1.599, Δ to P4 = +0.283, the loss is almost entirely in level (L = 0.204) — the model did not learn the item means. `trainer_state.json` of all checkpoints in the series (2B/4B/9B): 184 optimization steps over 2 epochs (platform: `batch_size="max"`, sequence packing). This means recipe R3 on the platform yields very few updates, and the objection "underfitted" to H11 is justified. The decision was made seeing this result, so the options below are **exploratory**, without verdicts; the main T5 and H11 series remain unchanged.

## Options (same CSV `train-real`, sha256 5109315f…)

| Code | Base | Recipe | Difference from R3 |
|---|---|---|---|
| T5-bs-9B | `Qwen/Qwen3.5-9B` | recipe R3 + `batch_size=8` | only batch size (≈ 10,000 steps instead of 184, if the platform does not pack) |
| T5-bs-4B | `Qwen/Qwen3.5-4B` | recipe R3 + `batch_size=8` | same |

If the platform rejects `batch_size=8`, the nearest permissible value is taken; the actual number of steps is recorded from `trainer_state.json` before reading predictions.

## Evaluation and Forecast

As v3.5 §2 (same evaluator, splits, metrics, descriptively). Author's forecast: level (L) will decrease noticeably, but no option will be more accurate than P4 by more than 0.02, and C̃ will remain below C̃(P4).
