---
title: "Text vs. Cohort — Research Plan"
type: plan
created: 2026-12-04
updated: 2026-12-04
status: pre-registered
methodology: quantitative
author: mixed
design: "[[text-vs-cohort-design]]"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Text vs. Cohort: Research Plan

> Paths are given from `outputs/topic-search/fresh-fields-and-personality/article-study/`. Individual responses, weights, and keys remain in `work/` (outside git).

**Research Question.** There are 20 responses of a person to IPIP‑50; it is necessary to predict their responses to 10 other items. At what level of personality description do LLM approaches work: response style, traits, or items? How many people in the training cohort does a psychometric model need on the same input to match them?

**Method.** All approaches receive the same history and predict the same targets on the same test people. Comparison is based on three metrics:
- MSE;
- centered contrast of pairing "true minus shuffled within domain and key history";
- S1: proportion of own pairing signal above ridge.

The cohort curve translates the difference into the number of training people.

**Output.** A journal article (*Behavior Research Methods*) and simultaneously a methodological version for ACL/EMNLP Findings. Manuscript language is English, working documents are in Russian.

---

## Confirmatory Block: IPIP‑5 (fixed by this plan)

The IPIP‑5 sample is needed because IPIP‑4 is already opened by analyses R2, R4, and R6.

**How IPIP‑5 is constructed.**
- **Pool of rows.** Only rows of the IPIP‑FFM archive `data-final.csv` for which the initial lottery `random.Random(28477)` yielded ≥ 0.025. By construction, they do not intersect with IPIP‑1…4.
- **Selection.** A second lottery `random.Random(50505)` takes a row with probability 0.01. Filters are the same: `IPC == 1`, all 50 responses in 1–5.
- **Test people.** Rows are shuffled (`np.random.default_rng(50506)`), the first 1,600 are test ones.

**Training cohort for all competitors** — the same 2,000 training people of IPIP‑4 on which R3 was trained. Then all approaches see one cohort.

**Target and histories.** Target — 10 items C. Histories E+A and ES+O, as in the entire article.

**Access mode.** Until task 7 is completed, code can check only the number of suitable rows. IPIP‑5 responses are not printed, not aggregated, and not sent to any model until all predictions are saved. Analysis is launched by one command (task 15).

## Hypotheses (pre-registered, immutable)

Approaches X are:

| Notation | Approach |
|---|---|
| T1 | Personal LoRA, Qwen3‑0.6B |
| T2 | R3, Qwen3‑4B‑Base, fine-tuned to read history |
| T3·m | R5, prompt with history; m ∈ {qwen3.5‑397b, deepseek‑v4‑flash, glm‑5.2, gemma‑4‑31b‑it} |

These are six approaches. The reference is P4, ridge by items (`alpha=30`, standardization).

**General rules.** All intervals are 95 % bootstrap: 10,000 samples of people for MSE and pairs for assignment, seed 42. Statements "for each X" are tested as an intersection. Each X must pass the criterion on its own, so no correction for multiplicity is needed. Verdicts for individual X are all reported.

> **Hypothesis version v2 (before freeze).** Revised 2026‑12‑04 based on pre-tests on open IPIP‑4 — see `hypothesis-pretests.md`. Previous version (v1) is in git history.

**Technical gate (before IPIP‑5, on training people).** X enters confirmatory analysis if:
- ≥ 95 % valid responses with fixed decoding (for R5 reasoning is disabled, limit 1,500 tokens);
- standard deviation of predictions between people > 0.05.

Tolerance by utility is not applied.

- **H1 (accuracy).** Δ = MSE(X) − MSE(P4), averaged over two histories within a person. Threshold for practical significance is 0.02.
  - **H1 (minimal).** Confirmed: for each X the lower bound of Δ > −0.02. Refuted: for some X the upper bound of Δ < −0.02.
  - **H1+ (sharpened).** Confirmed: for each X the lower bound of Δ > +0.10. Refuted: for some X the lower bound of Δ ≤ +0.10.
  - Descriptive: Δ(real − none) for each R5.
- **H2 (pairing).** C is the pairing contrast, 4 permutations (`shuffle_within_key`, seed 1974).
  - **H2a.** C(P4) − C(X): lower bound > 0 for each X.
  - **H2b (main).** Sign of C(X):
    - T1 and T2: prediction is lower bound of C(X) > 0.
    - Each R5: prediction is equivalence to zero, 90 % CI within [−0.02; 0.02] (TOST). Refuted: lower bound of C(X) > 0.
    - With 400 primary pairs, equivalence not achieved due to precision is reported as "insufficient precision".
- **H3 (subset, conditional).** S1(X) = corr(d_X, residual P4), verdict rules R4, threshold 0.02. Tested only for X with lower bound of C(X) > 0 in H2b; for others — "not applicable".
  - **Confirmed:** "subset within precision" or "own signal, negligible".
  - **Refuted:** "non-negligible".
- **H4 (cost in people, only approaches without cohort).** For each R5 we compute N\* — the smallest N from the grid {10, 20, 50, 100, 200, 500, 1,000, 2,000} at which the median MSE of the envelope min(P1, P4) is not higher than MSE of X. We report p10–p90 over 200 subsamples.
  - **Confirmed:** N\* ≤ 50 for each R5.
- **Refutation:** N* > 200 for at least one.
- For T1, T2 and T4 N* is descriptive, with the note "includes calibration on the cohort".
- **H5 (VLM without training).** For each "method × host VLM" pair that passed the readability threshold, Δ_V = MSE(consistent) − MSE(inverted), Holm correction by pairs.
  - **Readability threshold:** on training people, at least one domain is read with r ≥ 0.5 of the expected sign in the consistent and r ≤ −0.5 in the inverted mapping.
  - **Prediction:** upper bound Δ_V < 0 for at least one pair.
  - **Refutation:** lower bound > 0 for any pair.
  - **H5b (interpretation caveat):** MSE(consistent) − MSE(item mean). If > 0, the gain is formulated as reduced reading bias, not as information in the image.
- **H6 (VLM after training) — exploratory.** Formulation v1 is preserved. Not included in conclusions.
- **H7 (types in images).** Types are from replication B10 on the training cohort; 200 triples per method.
  - **Confirmation:** lower bound of accuracy for selecting the odd one out > 1/3 for each "method × VLM" pair, Holm correction.
  - ARI is secondary.
- **H8 (fidelity of image embedding).** Δ = MSE(U6) − MSE(kNN on six numbers). Euclidean distance, standardization, k is chosen by 5-fold CV on the training cohort from {10, 20, 50, 100, 200}.
  - **Confirmation:** upper bound Δ < 0.02.
  - P5 vs P4 and U6 vs P5 are descriptive.
- **H9 (new items without cohort, secondary).** For each R5 we calculate Δ9 = MSE(R5) − MSE(best competitor without cohort). Competitors: scale midpoint and text rule with slope 0.5; the best is selected on training people.
  - **Confirmation:** upper bound Δ9 < 0.
  - **Refutation:** lower bound Δ9 > 0.

**Tool validation (before hypotheses, without people).** Pairing contrast and S1 are calibrated on synthetic data (task 3).
- **Criterion:** with zero nuances, the proportion of 95% CI C(P4) with lower bound > 0 is no more than 7.5% out of 200 synthetic sets.
- **Power:** with nuances equal to the empirical estimate IPIP‑1, this proportion is at least 80%.
- **If the tool is not calibrated:** H2 and H3 are converted to exploratory, and this is recorded before task 15.

**What is non-confirmatory.** Goal rotation by domains, ML competitors, retest (100NP, HEXACO), R3‑rep, R3‑perm, 7–27B, item-level glyphs and structure knowledge (R6‑C) are secondary or exploratory. They are marked as such in the manuscript.

**Stopping rule.** IPIP‑5 contains 1,600 test people and is not expanded. If the approach does not complete on all 1,600, the first 800 by permutation order are primary — this is 400 pairs. They are used only for this approach, and the decision is recorded before reading responses.

## Data Sources

| Data | Status |
|---|---|
| IPIP‑FFM (Open Psychometrics, 8.11.2018), `work/adapter-evidence/ipip50.zip` | on disk; IPIP‑1…3 opened; IPIP‑4 — opened for R2, R4 and R6; for R5 still not sent; IPIP‑5 not read |
| 100NP T1→T2, `work/adapter-evidence/100np.RData` | on disk, opened |
| HEXACO‑100 retest (Henry et al. 2022), `work/adapter-evidence/hexaco100-retest.xlsx` | on disk, opened |
| Twin‑2K‑500 | open, used in v0.3 |
| Checkpoint R3, `work/r3/adapter/` | downloaded, evaluation on IPIP‑4 in progress |
| Item embeddings, `work/r6/ipip-embeddings.npy` | ready |

**Literature.** Verified references are in `manuscript/references-verified.md`. Sources for the VLM branch are in the search report dated 2026‑12‑04, which is recorded in task 1. Unverified items are marked and not cited until verification.

## Tasks

### Task 0. Record deviation from process and fix IPIP‑5
**Files:** `knowledge/_meta/gate-overrides.log`, `adapter_identity_ipip.py`, `ipip5-manifest.json`
- [ ] Add `load_ipip5()` according to the rule above.
- [ ] Record in the manifest the number of suitable rows, the SHA‑256 hash of the list of row indices, and the commit. The responses themselves are not in the manifest.

### Task 1. Literature
**Files:** `manuscript/references-verified.md`, `manuscript/novelty-review.md`
- [ ] Add verified sources for the VLM branch:
  - Chernoff 1973; Fuchs et al. 2017;
  - Ćwiek et al. 2022; Bar & Neta 2006; Larson et al. 2007;
  - Valdez & Mehrabian 1994; Jonauskaite et al. 2020 and 2021;
  - Sidhu et al. 2019; Lilienfeld et al. 2000;
  - Alper & Averbuch-Elor 2023; Kouwenhoven et al. 2025; Rahmanzadehgervi et al. 2024;
  - User-LLM; ViTST.
- [ ] Find and verify Mehrabian 1996 (Big Five → PAD), write out the equations from the primary source. If the primary source is unavailable, the consistent color mapping is built only on Valdez & Mehrabian, and this is recorded in task 9.
- [ ] Correct `novelty-review.md`: the ridge numbers for IMS (15.35 % vs. 5.28 %) are in IMS v2, §3 and SI 1.1.7.

### Task 2. New competitors (code, without IPIP‑5)
**Files:** `adapter_identity_r7.py`, `adapter-identity-r7-protocol.md`
- [ ] Add competitors to the R6 ladder:
  - P5 — kNN, k by 5-fold CV on training people;
  - P6 — matrix factorization (soft-impute, rank by CV);
  - P7 — `HistGradientBoostingRegressor` for each target item;
  - T0 — semantic competitor by embeddings (this is T4 from R6).
- [ ] Add metrics from neighboring works:
  - option selection accuracy (rounded prediction vs answer);
  - de-centered R²;
  - trait profile correlation.
- [ ] Target rotation. Each domain becomes the target in turn. Two histories — the remaining domains in codebook order (E, ES, A, C, O), pairs (1st, 3rd) and (2nd, 4th). For C this yields E+A and ES+O.
- [ ] Run on IPIP‑1 as a code check. Fix the R7 protocol with a commit.

### Task 3. Synthetic control calibration
**Files:** `synthetic_control.py`, `synthetic-control.json`
- [ ] Generator: factor model (5 factors), trained on IPIP‑4 training people. A nuanced component is added to it — a Gaussian matrix of connections "history item → target" with scale λ ∈ {0; 0.5; 1; 2} × empirical estimate. Answers are rounded to 1–5 by IPIP‑4 quantile thresholds.
- [ ] 200 sets for each λ. For P2 and P4, C and S1 are calculated by the same code as in R4 and R6.
- [ ] Check the calibration criteria from the hypotheses section. Commit the result before Task 15.

### Task 4. Complete R3 on IPIP‑4
**Files:** `work/r3/scores.npy`, `adapter-identity-r3-ipip4.json`
- [ ] Wait for `score` to finish, run `analyze` according to protocol R3 v1.1.
- [ ] Commit the JSON and record the result in `adapter-identity-evidence.md`.

### Task 5. R3‑rep and R3‑perm (Adaption, slots 2 and 3)
**Files:** `adapter-identity-r3b-protocol.md`, `adapter_identity_r3.py`
- [ ] Fix the R3b protocol. Two repetitions of R3 with the same dataset and recipe yield inter-run SD for Q1 and Q2. R3‑perm is trained on the same rows, but with histories shuffled within domain and key (seed 7070). Question: does the model learn pairing from the data.
- [ ] Separately train R3 on target A (histories E+C, ES+O) — rotation for LLM.
- [ ] Run 4 trainings, download checkpoints to `work/r3b/`. Evaluation on IPIP‑4: first 800 people.

### Task 6. R5 on IPIP‑4 by frozen protocol
**Files:** `work/r5/*.jsonl`, `adapter-identity-r5-ipip4.json`
- [ ] Pilot on 20 training people (slots 2 and 3). Record technical fixes as amendment v1.1.
- [ ] Full run and `analyze`, commit JSON.

### Task 7. Predictions for IPIP‑5 (responses are not analyzed)
**Files:** `work/ipip5/pred-<method>.npy`
- [ ] Competitors P1–P7 and T0 are trained on training IPIP‑4. Each saves predictions for IPIP‑5 for real stories and 4 permutations.
- [ ] T1: personal LoRA Qwen3‑0.6B according to recipe R4. First measure time on 20 people; if time is insufficient — rule 800.
- [ ] T2: checkpoint R3, same conditions.
- [ ] T3: R5 with 4 models on IPIP‑5 — same prompt and parameters.
  - External sending of anonymous responses is permitted by the user within the budget.
  - Request `store=false`.
- [ ] Verify that all files exist for each method. Record hashes in `ipip5-manifest.json`.

### Task 8. Cohort curve for IPIP‑5
**Files:** `work/ipip5/curve.npy`
- [ ] Train P1–P7 on N subsamples of the grid (20 subsamples, seed 6060) and save predictions. MSE is not calculated at this step.

### Task 9. Image generator and mapping (without people)
**Files:** `vlm_glyphs.py`, `vlm-mapping.md`
- [ ] Deterministic generator (seed is the person number).
  - **Holistic image.** Five domain scores of the story set parameters:
    - number of shapes;
    - curvature and angularity (superellipse or star with sharpness parameter);
    - elongation;
    - volume (shading, 2D or 3D);
    - hue, lightness, and saturation;
    - density and symmetry of composition.
  - **Item-wise glyphs.** A grid of 20 cells, position is the item, and shape and color encode response 1–5. Permutation applies to this variant.
- [ ] Consistent mapping according to norms:
  - angularity ↓ with A;
  - lightness and saturation ↑ with E and ↓ with N;
  - complexity and volume ↑ with O;
  - orderliness and symmetry ↑ with C (C is not used for the story);
  - color according to PAD equations from Task 1.
- [ ] Arbitrary mapping: fixed permutation "domain → visual parameter" (seed 9191), with no pair matching the consistent mapping.
- [ ] Commit `vlm-mapping.md` before the first VLM call.

### Task 10. VLM pilot on synthetic data (without people)
**Files:** `adapter_identity_vlm.py`, `vlm-pilot.json`
- [ ] Check which host models Adaption accepts images for: qwen3.5‑397b and gemma‑4‑31b‑it according to documentation. One call per model is sufficient.
- [ ] Readability: 200 synthetic profiles → image → VLM recovers 5 scores. Calculate r by domains for both mappings.
- [ ] Semantics: VLM without context evaluates "friendliness", "anxiety", "energy", and "orderliness" based on images. Compare with the intended mapping.
- [ ] Record condition H5 (r ≥ 0.5) as fulfilled or not before Task 7b.

### Task 7b. VLM predictions on IPIP‑5
**Files:** `work/ipip5/pred-vlm-*.npy`
- [ ] For each of the two VLMs, obtain predictions for target items based on image and instruction:
  - consistent mapping;
  - arbitrary mapping;
  - glyphs with real history;
  - glyphs with 4 permutations.
  The history text is not provided. Use the first 800 people.

### Task 11. VLM after training (Adaption)
**Files:** `adapter-identity-vlm-ft-protocol.md`, `work/vlm-ft/`
- [ ] Two SFT models on Qwen3.5‑4B (or gemma‑3‑4b‑it, if Qwen3.5‑4B does not accept images during training). One is trained on consistent images, the other on arbitrary ones; data — 2,000 training IPIP‑4 people.
- [ ] Stopping rule: if local evaluation of 800 people × 2 models takes more than 48 h on CPU (measured on 20 people), H6 is not tested, and this is reported.

### Task 12. 7–27B (exploration)
**Files:** `fit-7b-pilot.md`
- [ ] Measure memory and time for local evaluation of 7–9B in bf16 and int8.
- [ ] If 800 people do not fit in 15 GB RAM or within 72 h, the branch is excluded and the record remains in the article.
- [ ] If the branch is feasible: apply the R3 recipe on this model (slot 3) and evaluate as in Task 5.

### Task 13. Knowledge of structure (R6‑C with LLM)
**Files:** `adapter-identity-r6-structure-llm-ipip4.json`
- [ ] 1,225 item pairs → qwen3.5‑397b and deepseek‑v4‑flash per R6‑C protocol. Only item texts are sent.
- [ ] Relate the accuracy of correlation recovery by target item to C(X) by items (exploratory).

### Task 14. Retest (secondary)
**Files:** `adapter-identity-r7-retest.json`
- [ ] Ladder P1–P7 and T0 on 100NP T1→T2 and HEXACO. Additionally R5 with one model (qwen3.5‑397b) on 100NP. Marked as repetition on open data.

### Task 15. Analysis of IPIP‑5 in one run
**Files:** `adapter_identity_confirm5.py`, `adapter-identity-ipip5.json`
- [ ] The script reads only saved predictions and IPIP‑5 responses. It computes H1–H6, N\*, all secondary metrics, and verdicts according to pre-written rules.
- [ ] Before running, verify manifest hashes. Run once; repeat only in case of code error, with entry in the deviation log.
- [ ] Target rotation and ML opponents are computed in this same run and marked as secondary.

### Task 16. Synthesis
**Files:** `adapter-identity-evidence.md`, `README.md`
- [ ] Table of verdicts for H1–H6 and secondary results, including negative ones. Old results are not deleted.

### Task 17. Manuscript v0.4 (English)
**Files:** `manuscript/manuscript.md`
- [ ] Rebuild the manuscript using the "text versus cohort" framework. Volumes are lower bounds:
  - introduction — 1,200–1,600 words;
  - related work (psychometrics and digital twins) — 1,200–1,800;
  - methods — 2,500–3,500;
  - results — 2,500–3,500;
  - VLM section — 900–1,300;
  - discussion and limitations — 1,500–2,000.
- [ ] Fill all v0.3 placeholders. Move v0.3 side branches to the appendix.

### Task 18. Review
**Files:** `manuscript/review-round2.md`
- [ ] Constructive and adversarial independent reviews.
- [ ] Independent verification of verdicts.
- [ ] Independent review of the correctness of psychometric claims.
- [ ] EGM cycle up to two clean rounds, no more than 5.

### Task 19. Benchmark set of replications of published results (secondary)
- [ ] For each of B1–B13 (list in `manuscript/outline/manuscript.md`, section S5), record the protocol before launch. The protocol must include:
  - original result with a link to the table or figure;
  - procedure;
  - corpora;
  - "replicated" criterion: sign and order as in the original, plus 95 % bootstrap over people;
  - our additional controls.
- [ ] Verify access and license for external corpora: Johnson IPIP‑NEO (OSF tbmh5), SAPA, OpinionQA, LaMP, Megastudy, SocSci210, BBC (UKDA). Mark inaccessible ones as "no data," do not replace with similar ones.
- [ ] Run on IPIP‑1…4, Twin, HEXACO, 100NP. Run on IPIP‑5 only after Task 15.
- [ ] Results: `benchmarks/B*.json` (aggregates only), Table 5 and Figure 6 of the manuscript, Appendix F.
- [ ] Update the verification registry (Appendix G): verdicts T1–T5 and the "theirs | ours" matrix from `manuscript/novelty-review.md`. Delete nothing.
- **Done when** each cell of the "benchmark × corpus" grid has the status "replicated," "not replicated," or "no data," and discrepancies are broken down by item: data, procedure, metric, size.

## Budget (Adaption, user limit — 6,000 USD)

| Block | Estimate |
|---|---|
| R5 on IPIP‑4 and IPIP‑5: 4 models × ~6 conditions × 2 histories × 1,600 people × 2 samples ≈ 150k short calls | price measured in pilot, limit 1,500 USD |
| R3b: 4 training runs of 4B | limit 1,500 USD |
| VLM branch: ≈ 20k calls with images + 2 training runs | limit 1,500 USD |
| 7–27B | only if feasible; limit 1,000 USD |

If a block hits its limit, it stops and is recorded in the log. Funds are not silently reallocated.

## Completion Check

- [ ] `synthetic-control.json`, `adapter-identity-ipip5.json` and `ipip5-manifest.json` are committed; prediction hashes in the manifest match the analysis files.
- [ ] For H1–H6, one of the following outcomes is recorded: "confirmed", "refuted", "insufficient precision" or "not tested (stopping rule)".
- [ ] The manuscript contains no placeholders; every results number is traced back to JSON (verification with `tools/verify_package.py` passes).
- [ ] Review: two clean EGM rounds or 5 rounds with recorded unresolved items.
- [ ] No file with individual responses, weights or keys has entered git (`git ls-files` against patterns `work/`, `.env`, `*.npy` outside allowed ones).

## Deviation log

All changes after registration are in `knowledge/_meta/log.md` with a link to `text-vs-cohort-plan`: date, what was changed, whether IPIP‑5 responses were already seen. Analysis changes after viewing IPIP‑5 are considered exploratory.

- 2026‑12‑04, before freeze. Hypotheses revised to v2 based on pre-tests on open IPIP‑4 (`hypothesis-pretests.md`).
  - Changes:
    - technical gate;
    - H1+;
    - H2b;
    - conditional H3;
    - H4 only for R5, by envelope;
    - readability tolerance with sign and H5b;
    - H6 → exploratory;
    - H8 reformulated;
    - H9 added.
  - New tasks before IPIP‑5:
    - fix form renderer (new version, re-audit);
    - fix `reasoning none` for R5;
    - check T2 tolerance after fixing R3 format.
