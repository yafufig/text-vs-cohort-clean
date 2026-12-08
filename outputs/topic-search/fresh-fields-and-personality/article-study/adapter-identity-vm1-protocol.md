<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# V-M1. Mixture of response styles as a forecast (H13), exploratory estimate on IPIP-4

Version 1.1, December 4, 2026 (v1.0 — December 4, 2026, recorded **before** any V-M1 forecasts on IPIP-4 test people; changes in v1.1 — at the end, section "Version 1.1"). Rule H13 and the choice of K in v1.1 do not change. Basis: plan v3.2 §5 (`input/ideas/text-vs-cohort-plan-v3.2.md`), specification E9-M1 (`input/ideas/text-vs-cohort-experiments.md`), formulation M1 in `manuscript/reviews/2026-12-04-clustering-search.md` §4. Code — `adapter_identity_vm1.py`. Metrics and pairs are imported from `adapter_identity_r7.py` (R7 v1.0) without changes.

**Status — exploration.** The 1,600 IPIP-4 test people are already unsealed in R6/R7, so any result here is an "exploratory estimate," not a confirmation. The author's forecast for H13 is refutation. Confirmation is possible only on IPIP-5 after recording a separate version of the plan. **This protocol does not touch IPIP-5**: `ipip5_access` is not imported, `load_ipip5` is not called.

## Data, objective, unit

- `load_ipip(work/adapter-evidence/ipip50.zip, offset=10800)` → training 2,000, test 1,600.
- Objective — 10 items C. Histories — E+A and ES+O (20 responses each), as in `load_ipip` and R7.
- Unit: person (MSE, L, D, variant accuracy); pair of people, paired by history histogram (`pairs_and_draws`) — for C.
- All results — average over two histories (as `person_mse` in R7).

## Models V-M1 (input: 20 history responses; cohort — training 2,000)

**(a) GMM conditional expectation.** `GaussianMixture(K, covariance_type="full", reg_covar=1/12, n_init=3, max_iter=500, random_state=0)` on the 30-vector z = (20 history responses, 10 objective responses) in raw units 1–5. Forecast
E[y | x] = Σ_k w_k(x) (μ_k,y + Σ_k,yx Σ_k,xx⁻¹ (x − μ_k,x)), w_k(x) ∝ π_k N(x; μ_k,x, Σ_k,xx) — by the marginal density of the history.

**(b) Mixture of regressions.** For K ≥ 2: `GaussianMixture(K, full, reg_covar=1/12, n_init=3, max_iter=500, random_state=0)` on 20 history responses → posteriors r_ik. In each component k — `StandardScaler(sample_weight=r_·k)` and `Ridge(alpha=30, sample_weight=r_·k)`. Forecast Σ_k p(k|x) ŷ_k(x). For K = 1 weights are not passed, and the model is **exactly P4** (verified numerically, tolerance 1e-8).

**`reg_covar = 1/12`** — fixed covariance regularization against component degeneracy on the 1–5 grid; for K = 1 equivalent to ridge with α = n/12 in raw units (v1.1). The value is fixed in advance and not tuned by CV. (In v1.0, a reference to Sheppard's amendment was erroneously placed here; that amendment, on the contrary, subtracts h²/12.)

**Choice of K.** K ∈ {1, 2, 3, 4, 6, 8, 12}; 5‑fold CV on training people (`KFold(5, shuffle=True, random_state=0)` = `r7.folds`), criterion — MSE by (people, item), mean across folds. Separately for each history and each variant; the entire curve is recorded.

**Model H13 ("V‑M1").** For each history — a pair (variant, K) with the lowest CV‑MSE among 2 × 7 candidates (in case of a tie — smaller K, then variant (b)). Variants (a) and (b) with their own K are reported separately as secondary.

## Competitors on the same input

| Code | Model |
|---|---|
| P1 | mean by item among training people |
| P4 | ridge on 20 items, standardization, `alpha=30` — reference (`adapter_identity_audit.predict`) |
| PS | histograms 1–5 in "domain × key" groups → ridge `alpha=30`. **PS — manner by histograms (motivated by Austin 2006; model Grimmond et al. 2025 is not reproduced)** |
| PS+P4 | ridge `alpha=30` with standardization on 20 items + 20 features from PS |
| P5 | kNN (standardized responses), k ∈ {10, 20, 50, 100, 200} using the same CV (`r7.knn_pred`) |

## Metrics (import from R7)

- **MSE**; **Δ = MSE(X) − MSE(P4)** with paired bootstrap over people: `default_rng(42).integers(1600, (10000, 1600))`, 95 % CI by percentiles.
- **L/D** — `r7.mse_decomposition`; predictions on training people — 5‑fold cross‑fit with hyperparameters from full CV (as in R7, A6).
- **C** — `r7.pairing_values` + `r7.contrast_summary`: actual history minus mean across 4 permutations within domain and key (`shuffle_within_key`, single `default_rng(1974)`, history E+A, then ES+O, 4 permutations each — as in R7), pairs `pairs_and_draws`, bootstrap over pairs 10,000 (seed 42).
- **C̃** = k·C, k = SD(P4)/SD(X) on cross‑fit (`r7.scale_factor`, `r7.normalized_contrast`).
- **Variant accuracy** — `r7.variant_accuracy`; descriptively de‑centered R² (`r7.decentered_r2`).
- **Negative control target** (code check, as in R7): `r7.negative_control`, seed 4040; criterion — 90 % CI of C̃ within ±0.25·C(P4).

## Rule H13 (exploratory application)

Δ = MSE(V‑M1) − MSE(P4), 95 % CI of paired bootstrap over people.
- **"Benefit"** — upper bound < −0.01.
- **"Rejection"** — lower bound > −0.01, **or** CV selected K = 1 for V‑M1 in both histories (then V‑M1 is linear).
- Otherwise — **"insufficient precision"**.

If K = 1 is selected in only one history, the decision is made by the rule on Δ. The verdict is formulated only as "exploratory estimate on the open test". The same rules are applied descriptively to variants (a) and (b) separately. Δ of V‑M1 to PS+P4 and P5 — descriptively (formulation M1 in the literature report compares with the minimum of competitors).

## Exploration without registration (not part of H13; no more than three variants)

Parameters — only CV on training people, using the same scheme; nothing is tuned on the test set.

- **E1. Mixture of factor analyzers (GMM "diagonal + low rank").** Σ_k = Λ_kΛ_kᵀ + Ψ_k on a 30-vector, EM (Ghahramani & Hinton 1996; M-step — 10 FA iterations on the weighted covariance of the component with a warm start), Ψ ≥ 1/12, start — `KMeans(K, n_init=3, random_state=0)`, up to 300 iterations, tolerance 1e-6 on mean log-likelihood. Prediction — the same conditional expectation formula. Grid K ∈ {1, 2, 3, 4, 6, 8} × q ∈ {2, 5}.
- **E2. k-means cluster one-hot + P4.** `KMeans(K, n_init=10, random_state=0)` on standardized history; the cluster one-hot is added to the 20 items; ridge `alpha=30` with standardization. K ∈ {1, 2, 3, 4, 6, 8, 12}; K = 1 ≡ P4.
- **E3. Latent classes.** Categorical mixture over 1–5 on 30 items (local independence), EM, prior pseudocount 1 per category and class, 3 starts from Dirichlet (`default_rng(0)`), up to 500 iterations, tolerance 1e-7. Prediction E[y_j | x] = Σ_k p(k | x) Σ_c c·θ_kjc. K ∈ {1, 2, 4, 6, 8, 12, 16, 24, 32}; K = 1 ≈ P1.

If any of E1–E3 beats P4 on the test set, this is marked as **exploration on an open test**, requiring confirmation on IPIP-5 with a separate version of the plan.

## Procedure and leak protection

1. `select`: data are loaded, the test matrix is removed immediately after loading; CV for all models and grids only on training people; result — `work/vm1/selection-ipip4.json` with the SHA-256 of the training matrix. CV curves are printed before step 2.
2. `evaluate`: reads the selection (and verifies the SHA of the training set), trains models on all training people, predicts the test set from 20 history responses.
3. Checks: (i) the selection does not receive test data (structurally; SHA is verified); (ii) structural check: predictions on the test set do not change when replacing target responses of test people with random ones (the model receives only history columns, so this is a code check, not independent evidence); (iii) cross-fit on training people strictly outside the fold; (iv) V-M1(b) at K = 1 coincides with P4; (v) C(P1) = 0, L + D = MSE(X) − MSE(P1), C̃(P4) = C(P4); (vi) P4, P1, C(P4) coincide with R6/R7 (1.3155; 1.4016; 0.0902).

## Assumptions

- People are independent; pairs are independent (as in R7 A1–A2). Intervals are percentile bootstraps; normality is not required.
- Gaussian mixture is a model for bounded discrete data; its potential utility lies precisely in accounting for non-Gaussianity (skew, scale edges, manner subgroups).
- Selection by CV-MSE is optimistic on training people, but the test set does not participate in the selection.

## Limitations

- Test is open (R6/R7, pre-tests H8), so this is not an independent confirmation.
- The Grimmond 2025 scale bias model is not reproduced; it is replaced by PS.
- One sample, one target (C), two histories. Target rotation is not performed.
- E1–E3 — after the R6/R7 results on this test became known; they cannot be mixed with H13.

## Files

- Aggregates: `adapter-identity-vm1-ipip4.json`, report `adapter-identity-vm1-ipip4.md`.
- Individual predictions and choices: only `work/vm1/` (outside git).

## Version 1.1 (December 4, 2026, after methodological review; test already open)

Recorded after the v1.0 results on the test became known. Everything below is **outside H13 registration**. The H13 verdict was issued under rule v1.0 and is not revised.

1. **Interpretation of K = 1.** The conditional expectation of a single Gaussian with `reg_covar = r` equals Ridge(α = n·r) on raw responses (sample covariance with divisor n). With r = 1/12 and n = 2,000, we obtain α ≈ 167 in raw units. In standardized units, this is α_j = α/Var_j ≈ 90–200, meaning shrinkage is **stronger** than for P4 (α = 30). Equality is verified numerically (`GMM_K1_minus_Ridge_alpha_n_over_12_raw_maxabs_test`).
2. **P4‑CV (competitor to v1.1).** The same ridge with standardization, α ∈ {1, 3, 10, 30, 100, 300, 1,000, 3,000} using the same 5‑fold CV on training people, separately for each history. Δ relative to P4‑CV is reported for all models.
3. **Choice of K mixed with regularization.** For K ≥ 2, the effective shrinkage of component α_k = n_k·r is weaker than for K = 1. Therefore, the H13 refutation applies only to "GMM with full covariance and fixed `reg_covar = 1/12`". Exploration:
   - X‑full: GMM `covariance_type="full"`; X‑tied: GMM `covariance_type="tied"` (one covariance for all components). Grid K ∈ {1, 2, 3, 4, 6, 8, 12} × `reg_covar` ∈ {1/12; 0.25; 0.5; 1}, selection by CV‑MSE on training people (`n_init=3`, `random_state=0`).
   - For each family — the best point of the entire grid and the best point with K ≥ 2. "Best mixture" — minimum CV‑MSE across both families with K ≥ 2; on the test, it is compared with P4‑CV and P4.
   - BIC (on the full training sample) is reported descriptively together with CV‑MSE.
   - Selection — a separate stage `select11` without a test matrix (`work/vm1/selection11-ipip4.json`).
4. **Minor points.** P1 is treated as a constant: k is undefined, C̃ = 0. Check (ii) is renamed to structural. The PS label is corrected. The JSON records library versions, `git HEAD`, a list of uncommitted code files, and the SHA‑256 of `adapter_identity_vm1.py` and `adapter_identity_r7.py`.
