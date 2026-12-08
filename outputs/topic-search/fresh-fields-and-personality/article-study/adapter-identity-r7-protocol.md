<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R7. Ladder of rivals, MSE decomposition, normalized C, and negative control target

Version 1.0, December 4, 2026; amendments **v1.1** and **v1.2** (same location, below; disclosure of the sequence of events — in v1.2). Task 2′ of plan v3 (`input/ideas/text-vs-cohort-plan-v3.md`, §2–§5, §10) and E2 of the specification (`input/ideas/text-vs-cohort-experiments.md`, §2–§4). Status — **development**: IPIP‑1 — code verification, IPIP‑4 — exploration (both samples unsealed). IPIP‑5 does not affect this protocol. Code — `adapter_identity_r7.py`.

## Data and targets

- IPIP‑50 via `load_ipip`: IPIP‑1 (offset 0) and IPIP‑4 (offset 10,800); training 2,000, testing 1,600.
- **Main target** — 10 items of C, histories E+A and ES+O (as throughout the article).
- **Target rotation** (descriptive): each domain in turn. Histories — the remaining four domains in codebook order (E, ES, A, C, O), pairs (1, 3) and (2, 4). For target C these are E+A and ES+O; "domain × key" groups are constructed as in `load_ipip`.
  | Target | History 1 | History 2 |
  |---|---|---|
  | E | ES+C | A+O |
  | ES | E+C | A+O |
  | A | E+C | ES+O |
  | C | E+A | ES+O |
  | O | E+A | ES+C |
- Unit of observation: person (MSE, L, D) and a pair of people, paired by the history histogram (C), as in `pairs_and_draws`.

## Rivals (identical input: 20 history responses; cohort — training 2,000)

| Code | Model |
|---|---|
| P0 | 3 (middle of the scale) |
| P1 | Mean per item among training people |
| PS | Histograms 1–5 in "domain × key" groups → ridge (`alpha=30`, standardization) |
| P2 | Scores of two history domains (accounting for key) → ridge `alpha=30` (in R6 it was OLS regression) |
| P3 | `FactorAnalysis(5)` on 50 items of training people, conditional expectation of target (as in R6) |
| **P4** | **Ridge on 20 items, standardization, `alpha=30` — reference** |
| P5 | kNN (Euclidean, standardized responses), k ∈ {10, 20, 50, 100, 200} via 5-fold CV on training people (`KFold(5, shuffle, random_state=0)`) |
| P6 | Soft-impute (Mazumder et al. 2010) on the matrix "training people (history + target) ∪ evaluated people (history, target missing)", columns standardized by training people; shrinkage λ = f·σ_max, no more than 200 iterations, tolerance 1e‑5 (in the sense of `fancyimpute`, v1.1); rank ∈ {1, 2, 3, 4, 5, 6, 8, 10, 15, 20} and **f ∈ {0.02 (default `fancyimpute`; the only value in v1.0), 0.05, 0.1, 0.2, 0.3}** jointly via 5-fold CV on training people (v1.1) |
| P7 | `HistGradientBoostingRegressor` for each target item, default parameters, `early_stopping=True`, `random_state=0` |
| T0 | As T4 in R6 (Qwen3‑Embedding‑0.6B, revision `97b0c614`). **If weights and saved embeddings are not on disk — "not computed: no weights"; not downloaded** |
| H9‑a | Text rule `3 + 0.5·Σ_h w_ht(x_h − 3)/Σ_h|w_ht|`, `w = max(cos,0)²·key_h·key_t`, embeddings Qwen3‑Embedding (as `pretest_extra.text_rule`). In the absence of weights — "not computed: no weights" |
| H9‑b | Abdurahman et al., 2024 (online 2023) (below) |

### H9‑b: specification from the primary source

Abdurahman, S., Vu, H., Zou, W., Ungar, L., & Bhatia, S. A deep learning approach to personality assessment: Generalizing across items and expanding the reach of survey-based research. *JPSP*, 126(2), 312–331 (online 7.09.2023), doi:10.1037/pspp0000480. Source: PDF of the CBS Penn lab (`web.sas.upenn.edu/cbs-lab/files/2023/11/Abdurahman-et-al-2023-JPSP.pdf`), sections "Computational Methods" (subsections *SBERT Embeddings*, *Predictive Models*, *Cross-Validation*), "Study 1 → Results → Model Performance", Fig. 1, Table A1. There are no equations in the article; the procedure is defined by text.

- **Embeddings:** SBERT `nli-roberta-large` (RoBERTa‑Large, 24 layers, 1,024 dimensions, trained on MultiNLI) via `sentence-transformers`; item embedding is the mean across tokens of the last layer ("averaging the embeddings in the last layer across the whole sentence"). We use `sentence-transformers/nli-roberta-large`, revision `f8af28fc…`, the same pipeline (`do_lower_case=true`, `max_seq_length=128`, mean pooling with mask, without normalization), implemented via `transformers`.
- **Model:** for **each participant separately**, regression "item embedding → participant response" based on their known items; prediction for a new item is based on its embedding. The best model in Study 1 and the only one in Studies 2–3 is **K‑NN regression, K = 5**: the mean of the person's responses on the 5 items with the nearest embeddings (sklearn `KNeighborsRegressor`, default Euclidean distance and equal weights).
- **Key:** responses are **not recoded**; neither the item's construct nor its direction is provided to the model ("no information about items' construct or direction … was provided to the model").
- **Options in the original source** (Table A1, regression-based): K‑NN K ∈ {1, 5, 10, 15, 50}, ridge α ∈ {1, 10, 100, 1,000, 10,000}. Classifiers (ridge-, K‑NN-, SVC-classification) are not used: the metric here is expected MSE. K = 50 > 20 items in history is impossible. **H9‑b** = the option with the lowest MSE on 2,000 training people (for each target); **H9‑b‑K5** — the fixed option from the article, always reported.
- Differences from the article: they have 90% of questionnaire items known (10-fold CV across items), we have 20 known and 10 new items from another domain; their metric is correlation across items within a person, ours is MSE.

The best competitor without a cohort (H9 plan v3) is selected from the training set among {P0, H9‑a, H9‑b} by MSE.

## Metrics

For each competitor X on the test set, mean across two histories:

- **MSE**, **Δ = MSE(X) − MSE(P4)** — paired bootstrap over people, 10,000, seed 42.
- **Decomposition:** X‑mc = X − m_j(X) + P1_j, where m_j(X) is the mean forecast of X over item j on the training people (cross-fit, see below). **L = MSE(X) − MSE(X‑mc)**, **D = MSE(X‑mc) − MSE(P1)**; L + D = MSE(X) − MSE(P1) identically.
- **C** — `adapter_identity_lora.scores` (adjusted), true history minus the mean over 4 permutations within domain and key (`shuffle_within_key`, one `default_rng(1974)` per target, histories in order), pairs `pairs_and_draws`, bootstrap over pairs 10,000, seed 42. For target C, it coincides with R6.
- **C̃** = k·C (C is invariant to shift by item, therefore C on X̃ = m_j + k(X − m_j) equals k·C). k = SD(P4)/SD(X), SD is the inter-personal SD of the forecast on the training people, averaged over items and histories. Forecasts on training people: for competitors with a cohort — 5-fold cross-fit (`KFold(5, shuffle, random_state=0)`, hyperparameters from full CV); for competitors without a cohort — direct forecast. k(P4) = 1. For constants (P0, P1) k is undefined, C = C̃ = 0.
- Descriptive: S — centered score on the true history, C/S.
- **Variant accuracy** — proportion (people, item) with clip(round(forecast), 1, 5) = response.
- **De-centered R²** = 1 − Σ(error²)/Σ(response − mean over item in the test sample)².

## Negative control target

Responses to 10 items of C are permuted among test people as whole vectors (`default_rng(4040).permutation(1600)`). Models, forecasts, history permutations, and pairs are the same as for the true target. **Criterion:** for each X, 90 % CI of C̃ (quantiles 0.05 and 0.95 of the bootstrap over pairs) lies within ±0.25·C(P4), where C(P4) is the point estimate on the true target C for the same sample. A violation indicates a code or pipeline defect; analysis stops before unsealing.

## Code checks

- MSE(P4), MSE(P1), C(P4) on IPIP‑4 match R6 (1.3155; 1.4016; 0.0902); on IPIP‑1 — match `adapter-identity-r6-ipip1.json`.
- C(P1) = C(P2) = 0 exactly (invariance to permutation within key).
- L + D = MSE(X) − MSE(P1) with precision 1e‑10; C̃(P4) = C(P4).
- H9‑b, ridge variant: coincidence of the linear smoother with `sklearn.Ridge` on one person.

## What does not change

Competitor order is descriptive. The decision on the negative target is the sole criterion for R7. Conclusions R1–R6 are not revised. Individual forecasts are only in `work/r7/` (v1.1: path relative to the repository root); the repository contains aggregates `adapter-identity-r7-ipip{1,4}.json`.

## Amendment v1.1 (December 4, 2026, before full run of IPIP‑4)

Recorded after reading code v1.0 and a trial run on the IPIP‑4 subsample (500 training people, 300 test people, **random** embeddings instead of SBERT; target C). The author of v1.1 had no results for the full IPIP‑4 at the time of recording (but see unsealing in v1.2). The IPIP‑1 file (`adapter-identity-r7-ipip1.json`) was not in the working tree. *[Corrected in v1.2: the cloud version of this file exists in the git history, commit `eec377c`; it did not reach the working tree due to the `-s ours` merge.]* Code verification on IPIP‑1 is performed anew by code v1.1.

1. **Error: k for P1.** Code v1.0 calculated k from cross-fit predictions of P1 on the training people. Means across folds differ, interpersonal SD is not zero, and k(P1) came out ≈ 19 instead of "not defined". This did not affect C̃ (C(P1) = 0 exactly), but the k value in the JSON was incorrect. Corrected: for P0 and P1, k = None by protocol definition (`CONSTANT`).
2. **Error: soft-impute tolerance.** The protocol refers to `fancyimpute`, where convergence is √SSD / ‖old missing values‖ < tolerance. Code v1.0 compared the square of this ratio to the tolerance (actual tolerance ≈ 3.2·10⁻³). Corrected to the `fancyimpute` semantics with a tolerance of 1e‑5 (no more than 200 iterations, as in v1.0).
3. **Code checks automated** (`checks_global`): C(P1), C(PS), C(P2) — exact zero; |MSE − R6| and |C − R6| for P1, PS, P3, P4 from `adapter-identity-r6-{ipip1,ipip4}.json`. P2 is not compared with R6: in R7 it is ridge, in R6 it is OLS.
4. **Clarification of H9‑b.** The Abdurahman variant (K‑NN K ∈ {1, 5, 10, 15}, ridge α ∈ {1…10,000}) is selected by MSE on 2,000 training people **for each (target, history) pair**, as it was in code v1.0.
5. **Substitutes outside the protocol.** Code v1.0 reports `T0_sub_roberta` (formula R6 T4) and `H9a_sub_roberta` (rule `pretest_extra`, slope 0.5) on nli-roberta-large embeddings. Qwen3‑Embedding‑0.6B weights are not on disk, so T0 and H9‑a per protocol are "not calculated: no weights". Substitutes are reported descriptively, separately, and do not participate in the selection of the best competitor without a cohort (selection is from {P0, H9‑b}).
6. **Power of the negative goal criterion (note on design, the criterion does not change).** According to R6 on IPIP‑4 SE(C(P4)) ≈ 0.0104 (from 95 % CI [0.0704; 0.1110]). Half-width of 90 % CI ≈ 1.645·0.0104 = 0.0170, equivalence boundary 0.25·0.0902 = 0.0226. At exact zero, the criterion passes only if |Ĉ̃| < 0.0055, i.e., with probability ≈ 2Φ(0.53) − 1 ≈ 0.41 for an opponent with such SE. For "all X are equivalent to zero," the probability is even lower. Therefore, the failure of the criterion on one permutation (seed 4040) alone does not distinguish a code defect from insufficient power. **Added descriptively:** null distribution of C̃ over 200 additional permutations of the goal among test people (`default_rng(4041)`): mean, SD, 5–95 % quantiles, and pass rate of the criterion for each X, as well as the pass rate for "all at once." A code defect would manifest as a shift of the mean C̃ from zero by an amount comparable to SD/√200. Criterion v1.0 and its verdict are reported without changes.
7. **P6: compression is selected by CV.** With fixed λ = σ_max/50, soft-impute is barely regularized. Components loaded almost exclusively on target items are not identified by history, and prediction amplifies them. At rank ≥ 2, MSE by CV grows to 2.0–2.5 compared to ≈ 1.45 at rank 1, SD of prediction ≈ 1.1. This is visible on IPIP‑1 (cloud session, commit `eec377c`) and on a pilot subsample of IPIP‑4. In this form, P6 is a straw-man opponent. Therefore, (r, f) are selected jointly by 5-fold CV on training people, f ∈ {0.02; 0.05; 0.1; 0.2; 0.3}. This change was made by the cloud session before any run on IPIP‑4; it is transferred here without changes.
8. **Version history.** The cloud session independently recorded its v1.1 (`eec377c`, interrupted; IPIP‑1 was calculated by its code, the file exists only in git history). Its items: P6 with CV by λ, k(P1) undefined, negative goal diagnostics by 100 seeds 4041–4140. Here they are merged with items 1–6. Diagnostics are replaced by 200 permutations from `default_rng(4041)`—semantically the same. IPIP‑1 is recalculated by the code of this version.

## Amendment v1.2 (December 4, 2026, after review E2; unsealing and refinement)

**Unsealing the sequence of events (to v1.1).**
- v1.1 is recorded in the working tree but **not committed** before the IPIP‑4 run. Its independence from the IPIP‑4 data cannot be confirmed by a commit.
- At the time v1.1 was recorded, the V‑M1 calculation had already obtained results for the negative target on the full IPIP‑4: via import of `adapter_identity_r7`, 90 % CI C̃(P4) ≈ [−0.023; 0.010]. The author of v1.1 did not see these numbers, but they were in the project. The power calculation in section 6 of v1.1 relies only on R6. Nevertheless, v1.1 cannot be considered recorded before the project became familiar with the result.
- Code verification on IPIP‑1 using code v1.1 was performed **after** the full IPIP‑4 run, not before it. The IPIP‑1 run of the cloud session (`eec377c`, code with λ‑CV and the previous soft-impute tolerance) was committed at 17:22 UTC, before the IPIP‑4 run of this session (≈ 17:28 UTC).
- The statement in v1.1 that "the IPIP‑1 file is not in the git history" is incorrect and has been corrected above.

**Changes to the calculation (on open IPIP‑4 and IPIP‑1; descriptive, exploration).**
1. **T0 and H9‑a calculated** on `Qwen/Qwen3-Embedding-0.6B`, revision `97b0c614`. Embeddings are generated by `adapter_identity_r6.py embed`: last token, left alignment, L2‑normalization — exactly the R6 pipeline. Substitutes based on roberta (`*_sub_roberta`) have been removed. **Verification:** T0 on target C reproduces R6 T4 (IPIP‑4: MSE 1.3887, C −0.0009); automatically in `checks_global`. The best competitor without a cohort is selected by MSE on training people from {P0, H9‑a, H9‑b}, as in plan v3 (H9).
2. **r of the profile** (secondary metric of plan v2/v3 §3): correlation across test people between the predicted and true score of the target domain (average over 10 items accounting for the key). Average over two histories, 95 % CI — bootstrap over people (the same as for Δ). Not defined for predictions that are constant across people (P0, P1).
3. **Abdurahman's native metric:** Pearson correlation within a person across 10 target items. Average over people; people with constant prediction or response are excluded, and their count is reported. Then averaged over histories. Calculated for all competitors.
4. **Positive control of the H9‑b implementation in source mode** (training people, test people not used):
   - (i) all 50 items, 10‑fold CV over items (90 % known), K‑NN K = 5, raw responses, r within a person over 50 items. Benchmark: Study 1 — 0.45, Study 3 — 0.37.
   - (ii) 2–3 items of C hidden (4 folds over items); the remaining items of C and one 20‑item history are known; r over 10 items of C.
   - As a normative benchmark, r of the profile of averages over items on the same people is reported.
5. **Calibration of the negative target.** Argument v1.1 "mean C̃ over zero permutations ≈ 0, therefore no defect" is withdrawn: under permutation symmetry, this mean is ≈ 0 for almost any code. Instead, based on 200 zero permutations (`default_rng(4041)`), **90% CI zero coverage** and mean bootstrap-SD versus SD of the null distribution are reported. Coverage around 90% and bootstrap-SD ≈ null-SD indicate that CIs are calibrated, and then the failure of the ±0.25·C(P4) criterion is explained by power. The new criterion is specified by amendment v3.4 of the plan (`input/ideas/text-vs-cohort-plan-v3.4.md`, §4); in R7, criterion v1.0 is reported as registered, without replacement.
6. **Sensitivity of C to pairing** (descriptive): point C of each competitor on target C over 30 random splits into halves (`default_rng(9000…9029)`; R6 uses 8149). Mean, SD, minimum, and maximum are reported.
7. **Reference CV-ridge:** α ∈ {1, 3, 10, 30, 100, 300, 1,000, 3,000} using the same 5-fold CV on training people. MSE and Δ to P4 are descriptive. P4 remains a frozen benchmark with α = 30 **without tuning**, whereas for P5, P6, and H9-b hyperparameters are selected by CV. The order of competitors is "given the specified settings".
8. **Reproducibility:** JSON records versions of Python, numpy, scipy, sklearn, and torch, the commit hash, and the list of modified r7 files in the working tree.
9. **Reference:** Abdurahman et al., 2024 (online 2023).

**Caveats regarding H9-b.**
- Our mode does not match the mode of the article. In their case, 90% of items of the same questionnaire are known, including items of the same construct; in ours, 20 items from two other domains.
- The metric is also different: in their case, it is within-person correlation across items; in ours, the primary one is MSE.
- Selection of variant H9-b by MSE on 2,000 training people constitutes small cohort information: one discrete choice out of 9 variants per "target, history" pair. Strictly "without cohort" is only H9-b-K5.
