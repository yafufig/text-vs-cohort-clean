---
title: "Text versus cohort — research plan, version v3"
type: plan
created: 2026-12-04
updated: 2026-12-04
status: pre-registered
version: v3
supersedes: "[[text-vs-cohort-plan]] (v2, frozen 2026-12-04; file unchanged)"
methodology: quantitative
author: mixed
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Text versus cohort: plan v3

**What this is.** An amendment to the frozen plan v2 (`text-vs-cohort-plan.md`). It is issued as a separate version **before** unsealing IPIP‑5: no one has read the IPIP‑5 responses, and no predictions for IPIP‑5 have been made. The basis is three independent reviews dated 2026‑12‑04 (`manuscript/reviews/2026-12-04-{gap,rigor,premortem}.md`). The user accepted the revision in full on 2026‑12‑04.

**Amendment rules.**
- Everything that v3 does not explicitly change remains as in v2: data, seeds, P1–P7, T0, bootstrap, stopping rule, tasks, and budget limits, unless stated otherwise below.
- The v2 thresholds are not softened. New hypotheses, variants, and competitors are marked **[after IPIP‑4 pre-tests]**: they were devised after reviewing the open IPIP‑4 from the same population. Therefore, confirmation for them is considered valid only from IPIP‑5.
- Further changes are made only via a new version (v3.1, v4 …) with an entry in `knowledge/_meta/log.md`. Analysis modified after viewing IPIP‑5 is considered exploratory.

## 1. What changes and why (summary)

| № | Change | Review | Section |
|---|---|---|---|
| 1 | Null calibration C with equal loads and thresholds within the "domain × key" group; C is called "item pairing," not "nuances" | premortem F1 | §4 |
| 2 | Normalized C (amplitude scaled to ridge) and equivalence threshold in fractions of C(P4); negative C — "harmful pairing" | premortem F3, rigor 3.3 | §3, H2 |
| 3 | Decomposition of MSE into level, deviations, and pairing | premortem F2, rigor §5 | §3, H10 |
| 4 | R5‑mc (substituted cohort means), R5‑cal (level + slope), and R5‑stack (stacking on P4) | premortem F2, rigor §5 | §2, H10 |
| 5 | Rules with three outcomes; Holm for refutations by X; H4 with intermediate outcome and censoring | premortem F4 | §5 |
| 6 | Exact specification of the second IPIP‑5 lottery and blind duplicate check | premortem §2 | §6 |
| 7 | Competitor Abdurahman et al. 2023 in H9 | gap §7 | H9 |
| 8 | Positioning relative to Ahn et al. 2026 and Holtdirk et al. 2026 | gap §5–7 | §9 |
| 9 | Strong adapter T5 on Adaption — decisive test of the model class **[user decision 2026‑12‑04]** | gap §7, rigor B1 | §2, H11 |
| 10 | R5 on training people IPIP‑4 (required for R5‑cal, R5‑stack, normalization, and tolerance) **[user decision]** | rigor "gaps" 1–2 | task 6′ |
| 11 | Technical gate R5 by signal above recall noise | rigor 3.3 | §5 |
| 12 | Negative control target | premortem "controls" | §4 |
| 13 | Image branch removed from confirming block v3; new method V registered as version v3.1 before any VLM predictions on IPIP‑5 **[user decision]** | premortem F7 | §7 |
| 14 | Scenario D tested on external corpus (100NP, HEXACO), not on another IPIP block | premortem F6 | §8 |

## 2. Approaches

| Label | Approach | Cohort Access | Status |
|---|---|---|---|
| T1 | Personal LoRA, Qwen3‑0.6B (as v2) | marginals | confirming |
| T2 | R3, Qwen3‑4B‑Base, fine-tuned reader (as v2) | full | confirming upon admission |
| T3·m | R5, prompt; m ∈ {qwen3.5‑397b, deepseek‑v4‑flash, glm‑5.2, gemma‑4‑31b‑it}; `reasoning_effort=none`, limit 1,500 | none | confirming |
| **T5** | **Strong amortized adapter on Adaption** [after pre-tests]: base `Qwen/Qwen3.5-9B` (LoRA; closest to the 7–8B class on which OPPU/Aplaud/GEMS conclusions were drawn), second base `Qwen/Qwen3.6-27B` (T5‑L, secondary). SFT training on 2,000 training people IPIP‑4 × 2 histories (input — 20 responses with item texts, output — responses to 10 items C). Recipe specified by protocol `adapter-identity-t5-protocol.md` before launch | full | confirming upon admission and evaluation |
| T5‑perm | Same base and recipe, histories in training permuted within domain and key (seed 7070) | full | control for T5 |

**Derived variants of R5 without new calls on IPIP‑5** [after pre-tests]. Parameters are estimated only on training people IPIP‑4 (task 6′):
- **R5‑mc** — R5 forecast minus its item mean on training people plus cohort item mean (P1);
- **R5‑cal** — item-wise linear recalibration `a_j + b_j·R5` (OLS on training people);
- **R5‑stack** — `P4 + β_j·(R5 − P4)`, β_j by 5-fold cross-fit on training people.

Similar variants for T1, T2 and T5 are considered descriptive.

**Personal adapters 7–8B per OPPU/Aplaud recipe** require GPU (on Adaption a personal adapter is impossible: no fewer than 1,000 lines per launch). The user will provide GPU later. The branch is registered by a separate protocol before launch. In v3 this is a secondary check.

## 3. Metrics

**MSE and Δ** — as in v2.

**MSE decomposition** [after pre-tests]. For each X on test people:
- **level:** `L(X) = MSE(X) − MSE(X‑mc)`, where X‑mc receives cohort item means (from training people);
- **deviations:** `D(X) = MSE(X‑mc) − MSE(P1)`. A negative value means that individual deviations of X carry information beyond the item mean;
- **pairing:** normalized C(X) (below).

The sum `L + D = MSE(X) − MSE(P1)` is identical. The difference `MSE(P1) − MSE(P4)` is the benchmark of how much individual information ridge extracts.

**Pairing contrast C** — centered assignment gain (`adapter_identity_lora.scores`, adjusted variant), actual history minus the mean across 4 permutations within domain and key (seed 1974). Pairs are matched by histogram, as in v2. **Name in the article — "item-level pairing"**, without the word "nuances".

**Normalized C** [after pre-tests] — main metric for H2:
- predictions X are linearly scaled to the ridge amplitude: `X̃ = m_j + (X − m_j)·k`, where `m_j` is the mean prediction of X for item j, `k = SD(P4)/SD(X)`. SD is the inter-personal SD of predictions, averaged across items and histories, **on training people IPIP‑4**. For T1 and P-opponents — on training data via cross-fit;
- `C̃(X)` — the same C on `X̃`. For P4 `k = 1`, `C̃(P4) = C(P4)`;
- descriptively — `C(X)/S(X)`, where S is the centered score of X on the actual history.

**Secondary metrics** — as in v2: choice accuracy, de-centered R², trait profile correlation.

## 4. Tool validation (task 3′, before task 7)

Generator — factor model (5 factors, `FactorAnalysis`) on 2,000 training IPIP‑4. Responses are rounded to 1–5 using empirical quantile thresholds for each item. For each condition, 200 synthetic datasets of 3,600 people (2,000 training / 1,600 test), ridge `alpha=30`, same code for C and S1.

| Condition | Generator | Assignment | Criterion |
|---|---|---|---|
| **N0 — exact null** | Loadings (including cross-loadings) and thresholds within each "domain × key" group replaced by the group mean. Items within a group are exchangeable; permutation within group yields exact symmetry | calibration (size) | proportion of 95% CI of C(P4) with lower bound > 0 ≤ 7.5% |
| **N1 — loadings** | Empirical factor model without nuances (λ = 0) | share of C due to loading heterogeneity | descriptive (premortem: ≈ 0.098) |
| **N2 — loadings + nuances** | N1 + Gaussian matrix "history item → target", λ ∈ {0.5; 1; 2} × empirical estimate | power | at λ = 1, proportion ≥ 80% |

- **Decomposition of empirical C(P4)** (descriptive): "from loadings" = C under N1; "from nuances" = empirical C − C under N1.
- **If N0 fails** (> 7.5%), H2 and H3 become exploratory. This is recorded in the log before task 15. Thresholds are not re-tuned.
- **Negative control target** [after pre-tests]. Responses to 10 C items are permuted among test people (seed 4040). On such a target, C̃ of each X must be equivalent to zero (90% CI within ±0.25·C(P4)). Violation indicates a defect in code or pipeline. Analysis stops until the cause is resolved.

## 5. Hypotheses v3

**General rules.**
- 95 % bootstrap, 10,000 samples of people (pairs for C), seed 42 — as in v2.
- **Three outcomes** for each hypothesis and each X: «confirmed», «refuted», «insufficient precision». Additionally «not tested (tolerance / stopping rule / platform)».
- **Confirmation «for each X»** — intersection (intersection-union), without amendment.
- **Refutation «for any X»** — one-sided bootstrap-p by X with Holm amendment (α = 0.05) within hypothesis.

**Technical gate (on training people IPIP‑4, before IPIP‑5).** X is included in the confirmatory analysis if:
- ≥ 95 % valid responses under fixed decoding;
- **signal SD > 0.05** [after pre-tests]: `sqrt(max(0, Var_between_people(real) − Var_repeat))`, where `Var_repeat` — the average across people variance of two repeated calls of one prompt on 100 training people. For deterministic local X `Var_repeat = 0`.

Tolerance on utility is not applied.

### H1. Accuracy
- **H1 (minimal)** — as v2. Confirmation: lower bound Δ > −0.02 for each X. Refutation: upper bound Δ < −0.02 (Holm). Reported as low-informative.
- **H1+** — threshold v2, rule of three outcomes. Confirmation: lower bound Δ > +0.10. Refutation: upper bound Δ < +0.10 (Holm). Otherwise — insufficient precision. **T5 is not included in H1+**: H11 applies to it.

### H2. Pairing
- **H2a** — C(P4) − C(X). For T1, T2 and T5 confirmatory, rule v2. For R5 descriptive (trivial by pre-test).
- **H2b (main)** — sign of C̃(X).
  - T1, T2, T5: forecast — lower bound C̃ > 0. Refutation: upper bound < 0 («harmful pairing»).
  - Each R5: forecast — equivalence to zero, 90 % CI C̃ within **±0.25·C(P4)**, where C(P4) — point estimate on IPIP‑5. Refutation: lower bound > 0 (uses history as its own) or upper < 0 (harmful pairing), Holm. Otherwise — insufficient precision.

### H3. Subset (conditional) — as v2
Tested only for X with lower bound C̃ > 0. Verdict rules R4, threshold 0.02.

### H4. Cost in people (R5 only)
- Grid N expanded downward: {1, 2, 5, 10, 20, 50, 100, 200, 500, 1,000, 2,000}. At N = 1 P1 — responses of one person, P4 is not trained and envelope equals P1.
- Confirmation: N\* ≤ 50 for each R5. Refutation: N\* > 200 for at least one (Holm by p10–p90 is not applied; median is used). Intermediate (51–200) — «not distinguished».
- Reported together with N\*(R5‑mc) and N\*(R5‑cal). If N\*(R5) ≤ 10, «≤ 10, censored from below» is written with the exact value by the expanded grid.

### H10. Level versus information [after pre-tests] — co-primary
For each R5:
- **H10a (LLM adds nothing to the cohort mean).** Δmc = MSE(R5‑mc) − MSE(P1). Confirmation: lower bound of Δmc > −0.02. Refutation: upper bound of Δmc < −0.02 (Holm) — LLM carries individual information beyond the mean.
- **H10b (LLM adds nothing to ridge).** Δst = MSE(R5‑stack) − MSE(P4). Confirmation: lower bound of Δst > −0.005. Refutation: upper bound of Δst < −0.005 (Holm) → scenario D.
- **H10c (share of level).** Descriptive: `L(R5)/(MSE(R5) − MSE(P1))` and Δ(R5‑cal − P4) against the 0.10 threshold from H1+. If R5‑cal − P4 < 0.10 by the upper bound, the thesis "worse than ridge by 0.10" refers to level calibration, not information, and is formulated as such in the manuscript.

### H11. Strong adapter [after pre-tests] — decisive for the article's independence
Tested if T5 passed admission and was evaluated on IPIP‑5 before unsealing responses.
- **H11a (not better than ridge).** Δ5 = MSE(T5) − MSE(P4). Confirmation: lower bound > −0.02. Refutation: upper bound < −0.02.
- **H11b (adds nothing to ridge).** Δst5 = MSE(T5‑stack) − MSE(P4). Confirmation: lower bound > −0.005. Refutation: upper bound < −0.005.
- **H11c (learns pairing from data).** C̃(T5) − C̃(T5‑perm). Prediction: lower bound > 0.
- **H3 for T5** — according to the general rule.
- **Pre-registered interpretation** (gap §7): (a) H11a and H11b confirmed and S1(T5) is "subset" → conclusion "strong adapter pairing is a subset of ridge" extends to this class; (b) H11a or H11b refuted → main result changes to "where LLM adds to the cohort", scenario D with external replication (§8).

### H5–H8 (figures) — removed from v3
The figures branch is revised as a separate method V (§7). v2 formulations are preserved in the v2 file as history. No VLM hypothesis is tested on IPIP‑5 before registration of v3.1.

### H9. New items without cohort (secondary)
As in v2, plus competitor **Abdurahman et al. 2023 (JPSP)** [after pre-tests]: personal prediction of a new item based on similarity of item text embeddings to items in the person's history. Exact specification (embedding model, weighting, key accounting) is transferred from the primary source to protocol R7 before task 7. If the primary source allows variants, the choice is made on training people from IPIP‑4. The best competitor without cohort is selected from three (scale midpoint, text rule with slope 0.5, Abdurahman) on training people.

## 6. IPIP‑5: exact specification (task 0′)

- The first lottery `random.Random(28477)` is called for **each** row of `data-final.csv` in archive order, as in `load_ipip`.
- The **second lottery** `random.Random(50505)` is called **exactly once for each row where the first lottery value ≥ 0.025**, in archive order, **before** filters. A row is selected if the value < 0.01.
- Filters after selection: `IPC == 1`, all 50 responses in 1–5.
- Order: `np.random.default_rng(50506).permutation`; the first 1,600 are test.
- **Blind checks before task 7**, numbers only:
  - number of valid rows;
  - SHA‑256 of the list of archive row indices;
  - number of SHA‑256 matches of 50-vectors IPIP‑5 with IPIP‑1…4.
  The manifest contains no actual responses.

## 7. Image branch: method V (user decision 2026‑12‑04)

The user decided to develop images as the article's own method. Instead of kNN, the method relies on clustering. Order:
1. **Development only on open data** (IPIP‑1…4, training and test IPIP‑4). All development results are exploratory and marked as such.
2. **Registration v3.1 before any V predictions on IPIP‑5.** v3.1 includes the method specification, competitors on the same input (P1, P4, P6, best mixture or cluster model without image), metric, and decision criterion.
3. **Constraint recorded in advance.** The image is a deterministic function of the same 20 responses. Therefore, the predictor "responses → image → head trained on the cohort" cannot outperform the best predictor on the responses themselves with the same head and the same cohort. Superiority over ridge is possible only due to (a) nonlinear structure (mixtures or clusters) that ridge does not see, or (b) prior knowledge of the VLM. Both possibilities are formulated as hypotheses with the competitor "the same cluster model without image".
4. The form rendering defect (`prototypes/ladder_render.py`, `l4_shape`) is fixed by a new version of the method, then the audit is repeated.

## 8. Outcome scenarios (supplement table A–F in `manuscript/outline/manuscript.md`)

| Scenario | What we see | How the article changes |
|---|---|---|
| **G — instrument not calibrated** | N0 > 7.5 % | H2 and H3 are exploratory; MSE decomposition (H10) and H11a/b become primary |
| **H — R5‑mc ≈ P1** | H10a confirmed | Thesis: "LLM prompt adds no individual information to the cohort mean; loss beyond this is level calibration" |
| **D′ — LLM adds to the cohort** | H10b or H11b refuted | Before submission — repeat on 100NP and HEXACO (external corpora with retest). Repeating on a block from the same archive is insufficient |
| **T5 not evaluated** | platform or GPU unavailable | H11 "not tested (platform)"; thesis narrows to "prompt and small LoRA" |

## 9. Positioning (for S1 and S2 manuscript)

- **Ahn, Mao, Lee 2026, arXiv 2608.29455v2 (Item-Mean Surrogates).** It has already been shown that LLM surrogates do not outperform the item mean, while ridge on other participants is stronger; meanwhile, inputs for competitors are unequal. Our contribution — equal input, control of pairing within the key, and decomposition of level, deviations, and pairing. We do not claim the direction "LLM is not better" as new.
- **Holtdirk et al. 2026, arXiv 2606.09351 (ICL-imputation of surveys).** ICL-LLM is at best comparable to MICE/TabPFN. Our article complements this with personal adapters, a strongly fine-tuned adapter (T5), and control of pairing. The mode of small biased samples (Holtdirk, KONVENS) is discussed as the boundary of applicability of N*.
- **Abdurahman et al. 2023 (JPSP)** — predecessor of H9 and interpretation of the adapter as personal reading based on item texts.
- Article claim — methodological: audit of personalization via two controls on the same input plus MSE decomposition. References are checked in `manuscript/references-verified.md` before citation.

## 10. Tasks v3 (added to v2 tasks or replace them)

- **0′** — `load_ipip5()` per §6, manifest with blind checks. Replaces task 0 in terms of specification.
- **2′** — to task 2: opponent Abdurahman in R7; negative control target; MSE decomposition and normalized C functions.
- **3′** — synthetics per §4. Replaces task 3.
- **4′** — R3 on IPIP‑4 (task 4): download adapter from Adaption, fix format (`digit_mass ≈ 0`), check T2 tolerance.
- **6′** — R5 on all 2,000 training people of IPIP‑4: 4 models × (real, 4 perm, none) × 2 histories; repeat real on 100 people for `Var_repeat`. Hence parameters R5‑mc, R5‑cal, R5‑stack, `k` for C̃ and tolerance. Then test IPIP‑4 per v2. Pilot on 20 people.
- **T5‑a** — protocol T5 (`adapter-identity-t5-protocol.md`): catalog checked 2026‑12‑04 (§12), databases selected above; recipe, line format, control T5‑perm and repeat T5‑rep. Fixed by commit before first training.
- **T5‑b** — training T5, T5‑perm and T5‑rep on Adaption, downloading adapters to `work/t5/`.
- **T5‑c** — evaluation of T5 on IPIP‑4 and IPIP‑5 (predictions before unsealing). If local evaluation on CPU is infeasible (measurement on 20 people), it waits for the user's GPU. T5 predictions on IPIP‑5 must be saved before task 15. Otherwise H11 is "not tested", and this is recorded before task 15.
- **V‑0…V‑2** — development of method V on open data and registration v3.1 (§7).
- Task 15 is supplemented with H10, H11, MSE decomposition, C̃, negative control target and Holm.

## 11. Budget (Adaption, 4 accounts × 1,500 USD; user decision "do not spare money")

| Block | Limit |
|---|---|
| R5: IPIP‑4 (training and test) and IPIP‑5 | 1,500 USD |
| T5, T5‑perm, T5‑rep (+ R3‑fix / R3b per v2) | 3,000 USD |
| Method V (after v3.1) | 1,000 USD |
| Reserve (R6‑C with LLM, R5 retest) | 500 USD |

Each block stops upon reaching the limit and is recorded in the log. Funds are not silently reallocated. Expenditure for each run is written to `knowledge/_meta/log.md`.

## 12. Snapshot of Adaption catalog, 2026‑12‑04 (slots 1–3, read-only, no expenses)

- **AutoScientist (training):** gemma‑3‑4b‑pt (SFT), gemma‑4‑31B‑it (+VLM), gpt‑oss‑20b/120b, Llama‑3.3‑70B‑Instruct, Llama‑4‑Scout‑17B‑16E, Mixtral‑8x7B, Nemotron‑3‑Nano‑30B‑A3B, Nemotron‑3‑Super‑120B, Qwen3‑4B‑Base, Qwen3.5‑2B/4B/9B/122B‑A10B, Qwen3.6‑27B/35B‑A3B. Catalog identical in all three slots. Qwen3‑4B‑Base (R3 base) is available, therefore R3b is feasible.
- **Host models (R5):** qwen3.5‑397b, deepseek‑v4‑flash, glm‑5.2, gemma‑4‑31b‑it — all four in place; besides them gemma‑4‑26b‑a4b‑it, glm‑5.3‑flash, qwen3.8‑27b and two SEA‑LION. R5 set does not change.
- Three keys (slots 1–3), not four; slot 4 is empty.
