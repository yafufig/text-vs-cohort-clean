<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# V‑M1 on IPIP‑4: exploratory evaluation of H13

December 4, 2026. Protocol — `adapter-identity-vm1-protocol.md` v1.1. Version v1.0 was recorded before predictions on the test; v1.1 was introduced after methodological review, when the test was already open. Code — `adapter_identity_vm1.py`, data — `adapter-identity-vm1-ipip4.json`.

**Status — exploratory evaluation on the open IPIP‑4 test** (1,600 people; the sample was already used in R6/R7). This is not confirmation. IPIP‑5 was not used. The author's prediction for H13 — refuted.

## Workflow

1. `select` (v1.0, 20:13, 4.12.2026). CV only on 2,000 training people; the test matrix was deleted immediately after loading. Result — `work/vm1/selection-ipip4.json`, SHA‑256 `8b7abb3b…5df3`. The choice of K for H13 was known **before** the first prediction on the test.
2. `evaluate` (v1.0). Verification of the SHA of the training matrix, training on all 2,000, prediction of the test based on 20 answers from the history.
3. `select11` (v1.1, after review). Also only training people: α curve for P4, GMM full/tied × `reg_covar` × K, BIC. Then repeated `evaluate`. The H13 numbers matched v1.0 bit-for-bit.

## Choice of K for H13 (5‑fold CV on training people, MSE)

| K | (a) GMM conditional expectation, E+A | (a), ES+O | (b) ridge mixture, E+A | (b), ES+O |
|---|---|---|---|---|
| 1 | **1.3643** | **1.3152** | 1.3661 (= P4) | 1.3171 (= P4) |
| 2 | 1.3805 | 1.3279 | 1.3697 | 1.3178 |
| 3 | 1.3923 | 1.3474 | 1.3785 | 1.3232 |
| 4 | 1.4277 | 1.3655 | 1.3848 | 1.3329 |
| 6 | 1.4727 | 1.3968 | 1.4021 | 1.3384 |
| 8 | 1.5195 | 1.4268 | 1.4164 | 1.3549 |
| 12 | 1.6128 | 1.5070 | 1.4426 | 1.3661 |

The CV curve monotonically increases with K in both variants and both histories. **V‑M1 (lowest CV among 2 × 7 candidates) — variant (a) with K = 1 in both histories.**

Competitors and exploration (selection by the same CV):
- P5 — k = 100;
- E1 (MFA) — (K, q) = (1, 5) for E+A and (2, 5) for ES+O;
- E2 (k‑means + P4) — K = 1 (≡ P4);
- E3 (latent classes) — K = 2.

## α curve for P4 (v1.1; CV on training people, ridge with standardization)

| α | 1 | 3 | 10 | 30 | 100 | 300 | 1,000 | 3,000 |
|---|---|---|---|---|---|---|---|---|
| E+A | 1.3672 | 1.3671 | 1.3668 | 1.3661 | 1.3641 | **1.3623** | 1.3687 | 1.3893 |
| ES+O | 1.3183 | 1.3183 | 1.3179 | 1.3171 | 1.3151 | **1.3133** | 1.3200 | 1.3430 |

In both histories, CV selects α = 300. **P4 with α = 30 is under-regularized.** P4‑CV is ridge with α = 300.

## Results on IPIP‑4 test (average over two histories)

Δ — difference in MSE; 95 % CI — paired bootstrap over people (10,000, seed 42). C and C̃ — bootstrap over 800 pairs.

| Model | Role | MSE | Δ vs P4 [95 % CI] | Δ vs P4‑CV [95 % CI] | D | C [95 % CI] | C̃ | Prec. |
|---|---|---|---|---|---|---|---|---|
| P1 | competitor | 1.4016 | +0.0861 [0.0673; 0.1047] | +0.0900 | 0 | 0 | 0 (k not det.) | 0.277 |
| P4 (α = 30) | reference H13 | 1.3155 | 0 | +0.0040 [0.0018; 0.0061] | −0.0861 | 0.0902 [0.0704; 0.1110] | 0.0902 | 0.304 |
| **P4‑CV (α = 300)** | competitor v1.1 | **1.3116** | −0.0040 [−0.0061; −0.0018] | 0 | −0.0900 | 0.0774 [0.0606; 0.0949] | 0.0891 | 0.301 |
| PS | competitor | 1.3578 | +0.0423 [0.0290; 0.0558] | +0.0462 | −0.0439 | 0 | 0 | 0.293 |
| PS+P4 | competitor | 1.3153 | −0.0002 [−0.0049; 0.0045] | +0.0037 [−0.0014; 0.0089] | −0.0864 | 0.0874 | 0.0825 | 0.306 |
| P5 kNN (k = 100) | competitor | 1.3379 | +0.0223 [0.0115; 0.0332] | +0.0263 | −0.0638 | 0.0319 | 0.0554 | 0.296 |
| **V‑M1 = (a), K = 1** | **H13** | **1.3138** | **−0.0017 [−0.0026; −0.0009]** | +0.0022 [0.0009; 0.0035] | −0.0878 | 0.0849 [0.0664; 0.1043] | 0.0884 | 0.303 |
| (b), K = 1 | secondary | 1.3155 | 0 (≡ P4) | +0.0040 | −0.0861 | 0.0902 | 0.0902 | 0.304 |
| E1 MFA | exploration v1.0 | 1.3376 | +0.0220 [0.0148; 0.0294] | +0.0260 | −0.0641 | 0.0948 | 0.0861 | 0.303 |
| E2 k‑means + P4 (K = 1) | exploration v1.0 | 1.3155 | 0 (≡ P4) | +0.0040 | −0.0861 | 0.0902 | 0.0902 | 0.304 |
| E3 lat. classes (K = 2) | exploration v1.0 | 1.3832 | +0.0677 [0.0525; 0.0831] | +0.0716 | −0.0184 | 0.0012 | 0.0023 | 0.291 |
| X‑full, best (K = 1; r = 0.25) | exploration v1.1 | 1.3121 | −0.0034 [−0.0060; −0.0008] | +0.0006 [−0.0001; 0.0012] | −0.0895 | 0.0741 | 0.0850 | 0.300 |
| X‑full, K ≥ 2 ((2; 0.5) / (2; 0.25)) | exploration v1.1 | 1.3170 | +0.0015 [−0.0042; 0.0075] | +0.0055 [0.0006; 0.0106] | −0.0847 | 0.0726 | 0.0816 | 0.301 |
| **X‑tied, best = best mixture K ≥ 2** ((3; 0.25) / (3; 1/12)) | exploration v1.1 | 1.3119 | −0.0036 [−0.0057; −0.0014] | **+0.0004 [−0.0010; 0.0017]** | −0.0896 | 0.0820 | 0.0890 | 0.302 |

PS — manner by histograms (motivated by Austin 2006; Grimmond et al. 2025 model not reproduced). The level part L for all models is no greater than 0.0001 in absolute value. All fits on the full sample converged.

**BIC (descriptive, full training sample).**
- Full: minimum at K = 1, r = 1/12, in both histories.
- Tied: minimum at K = 2, r = 1/12 (E+A) and K = 4, r = 1/12 (ES+O).

The BIC minimum and the CV‑MSE minimum do not coincide. Full curves are in JSON, section `v1_1.selection11`.

## Verdict H13 (exploratory estimate)

**Rejection.** CV selected K = 1 in both histories; the rule was recorded in v1.0 before the test. The author's prediction matched. The rule based on Δ would have yielded the same outcome: the entire 95 % CI, [−0.0026; −0.0009], lies above the threshold −0.01. For variants (a) and (b) separately—also rejection (K = 1, descriptively). The rejection applies to **GMM with full covariance and fixed `reg_covar = 1/12`**: the choice of K in this formulation is confounded with regularization, because at K ≥ 2 the effective shrinkage of component α_k = n_k/12 is weaker than at K = 1.

**Source of the small gain of V‑M1.** V‑M1 at K = 1 ≡ Ridge(α = n/12) on raw responses. The discrepancy with `sklearn.Ridge(alpha=2000/12)` is no greater than 5·10⁻¹⁴. In standardized units this is α_j ≈ 89–199, meaning shrinkage is **stronger** than for P4 (α = 30); k = 1.04 > 1 confirms this. The gain of 0.0017 is an effect of regularization, not of mixture: P4 is under-regularized. Ridge with α selected by CV (P4‑CV, α = 300) is better than P4 by 0.0040 and better than V‑M1 by 0.0022 [0.0009; 0.0035].

**Exploration v1.1 outside registration: mixture versus tuned ridge.**
- The best mixture at K ≥ 2 is GMM with tied covariance, K = 3. By CV on training people it matched P4‑CV (E+A 1.3618 vs 1.3623; ES+O 1.3134 vs 1.3133). On the test set Δ vs P4‑CV = +0.0004 [−0.0010; 0.0017]: no gain, the interval is narrow and includes zero. Its "gain" over P4 (−0.0036) is almost entirely explained by regularization.
- GMM with full covariance at K ≥ 2 is worse than P4‑CV: +0.0055 [0.0006; 0.0106].
- No v1.1 model beats P4‑CV: for all of them the upper bound of Δ > 0. There is nothing to confirm on IPIP‑5.

**Exploration v1.0 outside registration (E1–E3).** No model beats P4: the upper bounds of Δ > 0 for E1 and E3; E2 selected K = 1 and matched P4.

**Response style.** PS is worse than P4 by 0.042. PS features added on top of P4 contribute nothing: Δ = −0.0002 [−0.0049; 0.0045]. This is consistent with the manuscript report (`manuscript/reviews/2026-12-04-clustering-search.md`, §2, §4).

## Self-checks

- **Leaks.** Both selection stages (`select`, `select11`) were launched in separate processes without a test matrix. The SHA of the training matrix was verified during evaluation. Predictions for L/D and k were made strictly outside the fold. *Structural* check: when replacing target responses of test people with random ones, the V‑M1 prediction does not change (max |diff.| = 0). The model sees only history columns, so this is a code check, not independent evidence.
- **Code.**
  - (b) at K = 1 matches P4 exactly (0 on test and cross-fit).
  - GMM at K = 1 matches Ridge(n/12): ≤ 5.4·10⁻¹⁴.
  - MSE(P4) = 1.3155, MSE(P1) = 1.4016 and C(P4) = 0.0902 match R6.
  - C(P1) = C(PS) = 0; L + D = MSE − MSE(P1) with precision 2·10⁻¹⁶; C̃(P4) = C(P4).
  - P1 is a constant (`r7.rival_k`): k is undefined.
- **Negative control target (seed 4040, criterion R7 ±0.25·C(P4) = ±0.0226) not passed**, including for P4 itself (90 % CI [−0.0230; 0.0096]), for P4‑CV, P5, V‑M1 and E1. P1, PS, PS+P4, E3 and all X‑models pass. The descriptive null R7 (`r7.negative_control_null`, 200 permutations, seed 4041) shows:
  - 90 % CI covers 0 in 89–93 % of permutations, i.e., intervals are calibrated;
  - pass rate of the criterion is 0.50 for P4 and 0.41–0.63 for models with non-zero C;
  - all models together pass in only 31 % of permutations.

  Thus, criterion R7 with 800 pairings has low power and is unsuitable as a stopping rule. The V‑M1 code is irrelevant here. This does not affect the H13 verdict.

## Limitations

- Test is open (R6, R7, pre-tests H8). v1.1 was added after v1.0 results became known. All this is exploration, not confirmation.
- One target (C), two histories, one IPIP‑4 sample.
- The Grimmond et al. 2025 model was not reproduced.
- Environment recorded in JSON (`environment`): Python 3.13.13, numpy 2.5.1, scipy 1.18.1, scikit‑learn 1.9.1, `git HEAD` 93057f44, SHA‑256 of code files. At launch time, `adapter_identity_vm1.py` and `adapter_identity_r7.py` were not committed.
- Individual predictions exist only in `work/vm1/vm1-ipip4.npy` (outside git).
