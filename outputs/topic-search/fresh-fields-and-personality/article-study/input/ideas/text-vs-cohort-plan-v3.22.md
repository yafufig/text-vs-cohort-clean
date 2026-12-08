---
title: "Text vs. Cohort — Amendment v3.22 (External Validation of H16‑G on 100NP)"
type: plan-amendment
created: 2026-12-06
status: pre-registered-before-new-model-calls
version: v3.22
amends: "[[text-vs-cohort-plan-v3.21]] H16‑G"
methodology: quantitative
ipip5_targets_seen: true
100np_targets_previously_open: true
100np_gemma_predictions_seen: false
100np_h16_analysis_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.22

**Rationale.** H16‑G is confirmed on the IPIP‑5 reserve, but this is the same lottery and the same instrument. Prior to Gemma calls on 100NP and prior to calculating any of its results, we fix the transfer of exactly one finding to another instrument and a repeated session. The model, primary cohort size, and direction of effect are selected solely based on IPIP‑5. The 100NP data and results of the previous personal LoRA on them are already open; therefore, this is an **external validation of transfer with a pre-fixed analysis**, not a sealed confirmation nor an independent prospective study of the entire protocol.

## Data and Unit of Observation

- Source: `work/adapter-evidence/100np.RData`, SHA‑256 `c52a8b3e8c190dd1aafb79b32e919e348315f60aeba790d16e0d1b42da22786e`.
- Loader unchanged: `adapter_identity_100np.load_cohort`. All 416 known HEXACO participants are excluded prior to splitting; wave linkage is verified across 2,496 ratings in each wave.
- Complete questionnaires: **188 training people and 245 test people**. The unit of analysis and bootstrapping is the **person**, not the item nor the history. Two histories are averaged within each person.
- Input T1: E+A histories (25 items) and N+O (15 items), with the two middle categories of the original scale merged, as in the frozen loader. Target: 10 C items at T2, linearly scaled to the 1–5 range. The item set and directions are determined by the previous loader using only training people; there is no new selection based on the test set.

## Model and Predictions

- X: Adaption `gemma-4-31b-it`, R5 base, without fine-tuning and without cohort in the prompt.
- The R5 prompt and JSON decoder are preserved; only the item texts and the number of history items, dictated by the 100NP loader, change. Temperature 0, seed 0, reasoning `none`, `store=false`, no more than 1,500 tokens; an invalid response is repeated with seed 1 and 2.
- Test: real for both histories, four permutations within domain × direction to history and no-history. Training people: real for both histories, required for calibration. Permutations: `default_rng(1974)`, one generation for the entire corresponding block so that the result does not depend on queue division.
- Total no more than **3,071 calls**: 2,695 on the test and 376 on the training. Other models, prompts, and cohort sizes are not enumerated.
- Technical gate before analysis: records for all 245 test and 188 training people and at least 95 % valid responses among all present calls. Otherwise H16‑G‑100NP = "not tested". Invalid predictions are replaced by the item mean across all 188 training people; their count is preserved.

## Primary hypothesis H16‑G‑100NP

The hybrid Gemma‑4‑31B‑cal₁₀₀ is more accurate than the cohort envelope min(P1₁₀₀, P4₁₀₀) on people from 100NP who are new to the model.

- Calibration X: separately for each history and target item, `a + bX`; the OLS slope is shrunk as `b = 1 + (b_OLS − 1)·N/(N+20)`, intercept `a = mean(y) − b·mean(X)`; for N ≤ 2 only a shift. Formulas — `adapter_identity_confirm5.xcal_fit` without changes.
- For calibration: 200 subsamples of N people without replacement from the 188 training, `default_rng(6061)`, grid `(2, 5, 10, 20, 50, 100)`; N = 200 is impossible and not used.
- For the cohort: independent 200 subsamples of the same N from the 188 training, `default_rng(6060)`. P1 — item mean; P4 — standardized ridge α = 30, only for N ≥ 21; below the threshold the envelope contains P1. As in H16/H16‑G, identical N does not mean identical composition of the two independent subsamples.
- For each subsample, MSE is first averaged over 10 items and two histories within a person. Primary statistic: `Δ_N = median_s MSE(X‑cal_N) − median_s MSE(envelope_N)`. Additionally, the mean over subsamples is saved.
- 95 % CI: 1,000 people bootstraps (`default_rng(42)`, first 1,000 out of 10,000) × independent bootstrap of the two sets of subsamples (`default_rng(6062)`), with recalculation of the envelope in each draw, as `h16_delta`.

**Sole primary decision, N = 100, without correction for multiplicity:**

- confirmed — upper bound of the 95 % CI Δ₁₀₀ < 0;
- refuted — lower bound > 0;
- otherwise — insufficient precision.

Author's forecast: Δ₁₀₀ < 0, but the effect may be smaller than on IPIP‑5. Any outcome is included in the article; the primary metric, model, and N after calls are not changed.

## Pre-registered mandatory sensitivity to a strong competitor

Main alternative: the H16‑G gain is explained by a weak, pre-underregularized P4. Therefore, before results, secondary sensitivity **S‑wide₁₀₀** is fixed:

- on the same 200 cohort subsamples N = 100 (`seed 6060`) the envelope expands to `min(P1, P2, P3, P4, P4‑CV)`;
- P2 — ridge on domain scores, P3 — factor model with five factors and `random_state=0`, as R7/confirmatory analysis;
- P4‑CV — standardized ridge, α is selected **within each subsample** by five-fold CV (`KFold(5, shuffle=True, random_state=0)`) from `(1, 3, 10, 30, 100, 300, 1000, 3000)`;
- the same X‑cal₁₀₀, people, and bootstrap are used; the envelope is recalculated in each draw.

S‑wide does not replace the primary verdict. If its interval does not lie below zero, the conclusion is formulated only as superiority over the original envelope P1/P4, not over the tuned regression. S‑wide numbers are mandatory regardless of sign.

## Secondary descriptive results

Δ for N = 2, 5, 10, 20, 50; MSE Gemma without calibration and its paired difference with P1 and P4 trained on all 188 people; 95 % paired bootstrap of people. Permutations and no-history are collected for control and possible description of pairing, but no new criterion based on them is introduced after the result.

## Fixation order

1. This amendment is before API calls. Reading the structure, item texts, and the previous loader is allowed, but obtaining Gemma forecasts on 100NP and calculating H16 is not.
2. `r5_scheduler --dry-run` checks the number of tasks and texts without API.
3. After collection — technical approval and a manifest with SHA‑256 hashes of caches, arrays, and code. The manifest is fixed in git before running the analysis.
4. Mechanics self-checks are performed on synthetic data and/or already open IPIP‑5; then one main 100NP analysis. Any deviation is recorded separately.
5. The result is added as a separate subsection after H16‑G with an explicit note: different instrument and retest, but already open corpus; 245 independent test people; no extension of the conclusion to all questionnaires.

## Budget

Only Adaption, no more than 3,071 Gemma‑4‑31B calls per the user's prior instruction to use paid runs. GPU and new training are not required.
