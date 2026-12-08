---
title: "Text vs. Cohort — Amendment v3.4 (S1p along the regularization path for H3; C̄ across many splits; negative control target criterion; secondary reference P4‑CV; leakage control into training)"
type: plan-amendment
created: 2026-12-04
status: pre-registered
version: v3.4
revision: "r3 — registration after re-review (conditional PASS; mandatory A1, A2 and desirable B1(b), B2, B3, B4 incorporated by text without recalculation)"
amends: "[[text-vs-cohort-plan-v3]] (§3, §4, H2, H3, H10b, H11, H12b), v3.1–v3.3, [[text-vs-cohort-plan-v3.5]] §2; adapter-identity-r4-protocol.md (S1); adapter-identity-r7-protocol.md v1.1 (negative target)"
methodology: quantitative
ipip5_seen: false
evidence: "calibration_v34.py (SHA-256 019cdd496dcc6192b8b842e04b44a800d28415c16a1b21db72b3dfa5ba169772), calibration-v34.json (SHA-256 21b06cd3a746ede6cfd391e21904d15ddf6938ad4223d4ee39c388521511d9f9)"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.4 (registered, revision r3)

**When.** The project was recorded on 2026‑12‑04, **before any predictions on IPIP‑5**. No one has read IPIP‑5 responses. No model has been run on IPIP‑5. The IPIP‑5 prediction manifest has not been created. All checks were performed on synthetic data (generator E1 trained only on 2,000 training people from IPIP‑4) and on the open IPIP‑4 test. IPIP‑4 numbers are for exploration, not confirmation.

**Status.** Registered on 2026‑12‑04 (revision r3) within the authority granted by the user (autonomous plan management; all changes as separate versions prior to IPIP‑5). Entry in `knowledge/_meta/log.md`; the SHA‑256 of this file is recorded together with the hashes of v3 and v3.1–v3.5 (v3.1 §5).

**Chronology (what was visible when the decision was made).** All times are 2026‑12‑04, MSK.

| Time | Event |
|---|---|
| ≈ 20:30 | R7 v1.1 on open IPIP‑1 and IPIP‑4 (report E2): the negative goal criterion failed with a functioning pipeline |
| 21:29 | First synthetic S1 (400 sets per condition): calibration with shuffled prediction centers S1, but CI on test people alone yields up to 19 % false "own signal" |
| 21:31 | On open IPIP‑4, S1, S1c, and double-control S1p were calculated with full CI for P3–P7, H9‑b, V‑M1, MFA |
| 21:53 | v3.5 registered. In its §2, S1c is indicated as the main statistic for T5 ("if v3.4 is registered") |
| 22:10 | Synthetic data with bootstrap of training people (200 sets). After this and after the IPIP‑4 numbers from the 21:31 line, the double-control S1p was selected as the main one (revision r1, 22:27) |
| ≈ 22:35 | Adversarial review r1: double-control S1p detects the difference in ridge compression on the same cohort (item 1) |
| 22:51–22:52 | T5‑2B‑real was calculated and reviewed on open IPIP‑4 (`adapter-identity-t5-ipip4.md`, commit 03c68e7): S1, S1c, double-control S1p r1 (+0.005, "subset"), C̃̄, Δ to P4 and to P4‑CV; there, double-control S1p(P4‑CV) = +0.029 ("own signal") is also visible. S1p along the path for T5‑2B was not calculated prior to fixing grid r2 |
| 22:40–23:37 | Revision r2: S1p along the regularization path; synthetic data and IPIP‑4 recalculated with zero X "ridge α = 100 / 1,000" |
| ≈ 23:50 | Repeat review r2: conditional PASS; revision r3 — text only (A1, A2, B1(b), B2, B3, B4), no recalculations |

Thus, the selection of the main statistic H3 was made after viewing its values on open IPIP‑4, and the negative control criterion was replaced after its failure on open IPIP‑4 and IPIP‑1. New thresholds were estimated on the same predictions. This is permissible only because IPIP‑5 is not open, and this is exactly how it is reported in the article.

**Why.** Checks E1 and E2, methodological review E2 / V‑M1, and adversarial review r1 found six defects in the plan's tools:
1. biased S1 with narrow CI;
2. sensitivity of partial S1 to compression;
3. C conditional on a single pairing;
4. low-power negative goal criterion;
5. no control for leakage into training;
6. under-compressed reference P4.

**Amendment rules** — as in v3:
- everything not named here remains unchanged;
- thresholds are not softened;
- **previously registered statistics and criteria are also calculated and reported**, with the note "registered in v3 / R4 / R7" and their known operating characteristics.

Code — `calibration_v34.py`, seeds fixed. Subcommands:
- `synthetic`, `ipip4-s1` — S1;
- `negctl`, `coverage` — negative target;
- `trainperm`, `trainperm2` — leakage into training;
- `p4cv` — reference;
- `pairs`, `pairs2` — C̄;
- `assemble` — JSON assembly.

Aggregates are in `calibration-v34.json`, individual data — only in `work/v34/`. Previous versions of parts are saved there with the suffix `-before-review`.

## 1. Summary of changes

| № | What | Was (registered) | Became (v3.4 r2) | § |
|---|---|---|---|---|
| 1 | H3 statistics | S1 = mean corr(d_X, y − P4), CI on test people | **S1p** — partial correlation of d_X and y controlling for ridge predictions **along the regularization path** (true and permuted prediction at α ∈ {3, 30, 300, 3,000}). CI of total variance. Three outcomes, Holm by X. **S1c** — secondary, calibration gate | §2 |
| 2 | C estimation | one partition into pairs (8149), pair bootstrap | **C̄** — mean over 50 partitions (8149…8198). **Main CI — by influence of people (ψ)**, secondary — by variance decomposition | §3 |
| 3 | Equivalence boundary (H2b for R5, negative target) | ±0.25·C(P4) on partition 8149 | **±0.25·C̄(P4)** everywhere | §3, §4 |
| 4 | Negative control target | one permutation (4040), 90 % CI within ±0.25·C(P4) | over 100 permutations (4041…4140): (a) coverage ≥ 78/100; (b) C̃̄ ± 1.645·SE within ±0.25·C̄(P4) | §4 |
| 5 | Leakage into training | none | permutation of target among training people before fitting: rules by X classes | §5 |
| 6 | Reference H10b, H11b, H12b | P4 (α = 30) | verdict — **only against P4**; **P4‑CV** (α by CV) — qualifier | §6 |

---

## 2. H3: S1p along the regularization path (main), S1c (secondary)

### 2.1. Defects

- **Registered S1 is shifted downward (E1).** At exact zero S1(P4) = −0.077 (N0) and −0.029 (N1); on IPIP‑4 −0.037 [−0.057; −0.017]. All 200 N0 sets gave the R4 verdict "subset". There are two mechanisms:
  1. **Slope out of sample is less than 1.** By LOO on training IPIP‑4 people it equals 0.85 and 0.91. The residual y − P4 contains −(1 − b)·P4.
  2. **Noise of ridge coefficients enters d_P4 and the residual with opposite signs.** Calibrating one slope does not remove this: for N0 S1a(P4) = −0.049.
- **CI is too narrow.** Bootstrap on test people keeps the trained ridge fixed. Spread over synthetic sets is greater than bootstrap-SE: 0.0129 versus 0.0096 (N1). This also applies to registered S1.
- **Two-control S1p from revision r1 captures the compression difference (review r1, item 1).** Its controls are P4_real and P4_perm at α = 30. If X is the same ridge on the same 2,000 people but with a different α, then d_X ≈ d_P4 + (α − 30)·g. Partial correlation does not depend on scale, so the direction of g yields an "own signal".
  - On IPIP‑4 ridge with α = 1 and α = 10 gives two-control S1p −0.029 [−0.054; −0.003], and with α = 100, 300 (= P4‑CV) and 1,000 — +0.029 [0.003…0.004; 0.054].
  - In synthetic data ridge with α = 100 / 1,000 gives two-control S1p +0.025…+0.027 and an "own signal" in 67–77 % of sets (N1, NL; for N2 — 37–41 %).
  - The verdict "own signal" would be trivial for any otherwise compressed ridge.

### 2.2. Definitions

For each history s and target item j:
- R_a = ridge prediction (standardization, compression parameter a) on 2,000 training IPIP‑4 people based on the actual history of the test person;
- Q_a = mean of R_a over the same 4 permutations within domain and key (`default_rng(1974)`), which define C and d;
- d_X — as in R4: prediction of X on the actual history minus the mean over its permutations.

**S1p (primary for H3)** — Pearson partial correlation of d_X and y on test people controlling for {R_a, Q_a : a ∈ {3, 30, 300, 3,000}} and an intercept. Averaged over 2 histories × 10 items.
- For X whose d_X lies in the linear envelope of the controls (P4, P4‑CV at α = 300), S1p is undefined.
- **Meaning: S1p > 0 means that X has information about the target outside the ridge regularization path on the same cohort**, not outside the cohort (§9).
- **Gain bound:** adding d_X to the controls reduces MSE per item by no more than r²·Var(y | controls). For each X, the mean r² over 20 columns and the mean r²·Var(y | ·) are reported.
  - The noise floor r² ≈ 1/1,600 ≈ 0.0006 per column, so the bound is conservative.
  - The R4 threshold 0.02 corresponds to ≤ 0.02²·1.31 ≈ 0.0005.

**S1c (secondary; calibration gate)** — corr(d_X, y − (a_sj + b_sj·R_30 + c_sj·Q_30)).
- Coefficients are estimated by OLS on exact LOO predictions of ridge (α = 30) on 2,000 training IPIP-4 people. LOO is computed via a closed-form formula under fixed standardization; permutations of training histories are from `default_rng(7341)`.
- IPIP-5 is not included in the calibration.
- Unlike the two-control S1p, S1c is not sensitive to shrinkage: on IPIP-4 for ridge with α = 1…1,000 it lies within [−0.000; +0.004].

**CI (both statistics).** 95% CI = estimate ± 1.96·SE_total, SE²_total = SE²_people + SD²_training.
- SE_people — bootstrap of test people: 10,000 samples, seed 42.
- SD_training — SD of the point estimate over 1,000 bootstrap samples of training people (`default_rng(4343)`). In each, the entire ridge path, permuted predictions, and LOO calibration are refitted. Predictions X are fixed, except X = P4.
- In the people bootstrap, controls of each column are replaced by an orthonormal basis of their envelope (QR). Partial correlation does not change due to this, but poor conditioning of nearly collinear controls (α = 3 and α = 30) disappears.

### 2.3. Rule H3 (three outcomes; replaces table R4 for the verdict, R4 is reported)

H3 is tested for X with a lower bound of the 95% CI C̃̄ > 0 according to the main CI C̄ (§3). p_X = 1 − Φ(S1p_X / SE_total,X); Holm amendment across all X for which H3 is tested.

| Outcome | Condition |
|---|---|
| **confirmed** ("subset within precision"; for "each X" — intersection) | upper bound of 95% CI S1p < 0.02 and lower ≤ 0 (row R4 "subset") |
| **refuted** (own signal outside the regularization path) | p_X by Holm < 0.05 |
| **insufficient precision** | otherwise |

- **Priority (A1).** If for X the conditions «confirmed» and «refuted» are simultaneously met, the verdict is **«refuted»**.
- «Insufficient precision» for H3 is **neutral**: it is interpreted neither as an argument in favor of an intrinsic signal, nor as a «subset».
- Table R4 of four rows by S1p is reported alongside, descriptively.
- **Calibration gates (placebo, main).** On IPIP‑5 S1p is locally computed along the path for two null X — ridge α = 100 and α = 1,000 on the same 2,000 training people. If at least one yields «refuted» (one-sided p < 0.05 without Holm), H3 is declared **exploration**: verdicts are reported, but not as confirming. The first-type error of the gates on synthetic data ≈ 1–8 % per X (recorded in advance).
- **S1c(P4)** is reported as a descriptive check of calibration (at zero, CI output beyond 0 in 4–6 %); it does not affect the status of H3.
- **Residual effect of shrinkage between grid nodes (B1, disclosed).** The path grid α ∈ {3, 30, 300, 3,000} with a ×10 step leaves ridge off-grid with a residual bias of S1p ≈ ±0.004 (synthetic data; sign depends on α) and false «refuted» up to 7.5 % at a nominal 5 %. The grid is not densified (QR without selection of leading columns is stable only at a ×10 step); this limitation is reported in §9 and in the article.
- **Replacements in registered texts.**
  - In the interpretation of H11 v3 (item (a): «S1(T5) — "subset"») the statistic is replaced by **S1p according to the rule of §2.3**.
  - In v3.5 §2 («S1 (and S1c, if v3.4 is registered)») — by **S1p (main), S1c and S1 (reported)**.

### 2.4. Operational characteristics (synthetic data E1, 200 sets per condition, 100 bootstrap samples of training people per set)

**Null X:**
- P4;
- P4 + independent noise N(0; 0.3²) per call (as in LLM / T5);
- ridge on half of the training people;
- **ridge with α = 100 and α = 1,000 on the same training people** (off the path grid);
- at N0 also P3 FA(5).

**Alternatives:**
- **NL‑aware** — signal outside the regularization path: the objective contains products of unique parts of two specific history items (strength κ), and X knows the pairing;
- **ORACLE** — population linear relationship;
- P3 at N1/N2.

Null X «ridge α = 100 / 1,000» are ridge shrunk differently than P4; their α is not included in the path grid. They test that S1p does not take the difference in shrinkage for a signal.

Proportions of «refuted» — one-sided p = 1 − Φ(S1p/SE_full) < 0.05 for one X (nominal 5 %; with Holm across several X the family-wise error ≤ 5 %). «Subset» — row R4. Monte-Carlo SE of the proportion ≈ 1.5 p.p.

**Null X** — mean; proportion of «refuted»; proportion of «subset»:

| Condition | X | S1 (R4) | S1c, full CI | **S1p (path), full CI** | two-control S1p (r1) |
|---|---|---|---|---|---|
| N0 | P4 | −0.077; 0 %; 100 % | +0.004; 10 %; 23 % | not tested | not tested |
| N0 | P4 + noise 0.3 | −0.026; 0 %; 100 % | +0.000; 5.5 %; 90 % | **+0.000; 4.5 %; 94 %** | +0.000; 4.5 %; 94 % |
| N0 | ridge on half | −0.054; 0 %; 100 % | +0.002; 10.5 %; 59 % | **+0.000; 2.5 %; 71 %** | +0.000; 3.5 %; 73 % |
| N0 | ridge α = 100 / 1,000 | −0.077; 0 %; 100 % | +0.004; 17 %; 36 % | **−0.001 / +0.001; 1.0 / 3.0 %; 57 / 56 %** | +0.000; 2.0 / 1.5 % |
| N0 | P3 FA(5) | −0.045; 0 %; 99 % | +0.000; 5.5 %; 39 % | **−0.001; 3.0 %; 60 %** | −0.000; 4.5 % |
| N1 | P4 + noise 0.3 | −0.017; 0 %; 98 % | +0.001; 6.0 %; 50 % | **−0.000; 2.5 %; 93 %** | −0.000; 2.0 % |
| N1 | ridge on half | −0.025; 0 %; 98 % | +0.003; 8.0 %; 28 % | **−0.000; 2.5 %; 61 %** | +0.000; 3.5 % |
| N1 | ridge α = 100 | −0.027; 0 %; 98 % | +0.004; 7.5 %; 23 % | **−0.004; 0.5 %; 52 %** | **+0.026; 70 %; 0 %** |
| N1 | ridge α = 1,000 | −0.025; 0 %; 97 % | +0.006; 10 %; 18 % | **+0.004; 6.5 %; 28 %** | **+0.027; 72 %; 0 %** |
| N2 (λ = 1) | P4 + noise 0.3 / half | −0.016 / −0.023 | +0.000 / +0.001; 5.5 / 7.0 % | **+0.000 / +0.000; 4.5 / 3.5 %; 92 / 57 %** | 5.0 / 4.0 % |
| N2 (λ = 1) | ridge α = 100 / 1,000 | −0.025 / −0.023 | +0.001 / +0.003; 6.5 / 7.5 % | **−0.004 / +0.004; 0.5 / 7.5 %; 56 / 32 %** | **+0.017 / +0.018; 37 / 41 %** |
| NL‑0.18 | P4 + noise / half / α = 100 / α = 1,000 | −0.019…−0.030 | 4.5 / 5.0 / 6.0 / 8.5 % | **2.5 / 3.0 / 0.0 / 6.0 %; "subset" 94 / 62 / 56 / 24 %** | 2.5 / 4.5 / **75 / 77 %** |
| NL‑0.25 | same | −0.019…−0.030 | 6.0 / 6.0 / 6.5 / 8.0 % | **3.5 / 3.0 / 1.0 / 5.5 %; "subset" 92 / 62 / 58 / 24 %** | 3.0 / 3.5 / **67 / 72 %** |

**Alternatives** — mean; proportion "refuted" (power):

| Condition | X | S1 (R4) | S1c | **S1p (path)** |
|---|---|---|---|---|
| NL‑0.18 | **NL‑aware** (signal outside path) | −0.014; 0 % | +0.017; 35 % | **+0.058; 100 %** |
| NL‑0.25 | **NL‑aware** | −0.001; 3 % | +0.029; 76 % | **+0.080; 100 %** |
| N1 | ORACLE (population linear association) | +0.005; 8 % | +0.032; 74 % | **+0.053; 100 %** |
| N2 (λ = 1) | ORACLE | +0.004; 9 % | +0.027; 70 % | **+0.059; 100 %** |
| N1 | P3 FA(5) (generator — 5-factor model) | −0.005; 2 % | +0.023; 51 % | **+0.042; 100 %** |
| N2 (λ = 1) | P3 FA(5) | −0.007; 2 % | +0.014; 29 % | **+0.015; 45 %** |

**Conclusion on suitability.**
- **(a) calibration at zero.** S1p (path): |mean| ≤ 0.0045 in all zero cells, "refuted" in 0–7.5 % at nominal 5 %, lower bound of 95 % CI > 0 — in 0–3.5 % at nominal 2.5 %. Fulfilled. Largest deviations — for ridge α = 1,000: +0.004 and 6.5–7.5 %; this is a point outside the path grid, closest to its edge.
- **Two-control S1p (r1) is unsuitable.** At zero ridge α = 100 / 1,000 under heterogeneous loads it yields a "own signal" in 37–77 % of sets, confirming the review.
- **S1c** is centered (|mean| ≤ 0.006), but false "refuted" up to 17 % for ridge with different α at N0. As a verdict it is unfit; its role is the calibration gate (exit of CI S1c(P4) beyond 0 at zero — 4–6 %).
- **(b) power.** Against signal outside the regularization path (NL‑aware) — 100 % at both strengths. Against population linear association (ORACLE) and structural knowledge (FA in the factorial world) — 100 %. Against FA at N2, where the factorial model is incorrect, — 45 %. The regularization path absorbs neither oracle nor FA: their coefficients differ from the trained ridge not only by shrinkage.

**Expected distribution of H3 verdicts at zero for T5‑like X** (item 8 of the review):

| Zero X | "subset" | "refuted" | "insufficient precision" |
|---|---|---|---|
| X ≈ P4 + call noise (trained on the same cohort, signal as in ridge) | 92–94 % | 2.5–4.5 % | ≈ 3–5 % |
| X ≈ ridge with smaller cohort | 57–71 % | 2.5–3.5 % | 26–40 % |
| X ≈ ridge with different shrinkage (α = 100 / 1,000) | 52–58 % / 24–32 % | 0–1 % / 3–7.5 % | 41–47 % / 61–73 % |

The average outcome "own signal, practically negligible" (lower > 0, upper < 0.02) at n = 1,600 is nearly unattainable: half-width of full CI S1p ≈ 0.012–0.024.

### 2.5. Exploration on open IPIP‑4 (target C; 10,000 bootstrap samples of people, 1,000 training people)

| X | S1 (R4), CI people | S1c, full CI | **S1p (path), full CI** | p / p_Holm | Outcome (§2.3) | mean r²; boundary ΔMSE |
|---|---|---|---|---|---|---|
| P4 | −0.037 [−0.057; −0.017] | −0.000 [−0.027; 0.027] | not tested | — | — | — |
| ridge α = 1 (null) | — | −0.000 [−0.028; 0.027] | +0.008 [−0.015; 0.031] | 0.25 / — | — | 0.0010; 0.0014 |
| ridge α = 100 (null) | — | +0.000 [−0.027; 0.028] | +0.008 [−0.016; 0.031] | 0.25 / — | — | 0.0010; 0.0014 |
| ridge α = 300 = P4‑CV | — | +0.002 [−0.026; 0.029] | not tested (on path) | — | — | — |
| ridge α = 1 000 (null) | — | +0.004 [−0.024; 0.031] | −0.005 [−0.029; 0.020] | 0.64 / — | — | 0.0011; 0.0015 |
| P3 FA(5) | −0.015 [−0.036; 0.008] | +0.017 [−0.012; 0.046] | +0.018 [−0.003; 0.039] | 0.046 / 0.27 | insufficient precision | 0.0016; 0.0021 |
| P5 kNN | −0.010 [−0.029; 0.009] | +0.014 [−0.009; 0.036] | +0.013 [−0.005; 0.030] | 0.077 / 0.32 | insufficient precision | 0.0006; 0.0008 |
| P6 soft-impute | −0.017 [−0.039; 0.005] | +0.011 [−0.018; 0.039] | +0.008 [−0.012; 0.029] | 0.21 / 0.63 | insufficient precision | 0.0008; 0.0010 |
| P7 HGB | −0.008 [−0.024; 0.009] | +0.014 [−0.006; 0.034] | +0.015 [0.001; 0.029] | 0.017 / 0.12 | insufficient precision | 0.0009; 0.0013 |
| H9‑b Abdurahman | −0.002 [−0.016; 0.012] | +0.007 [−0.011; 0.025] | +0.004 [−0.012; 0.020] | 0.30 / 0.63 | insufficient precision | 0.0019; 0.0023 |
| V‑M1 (K = 1) | −0.037 [−0.057; −0.017] | +0.000 [−0.027; 0.027] | −0.016 [−0.042; 0.010] | 0.88 / 0.88 | confirmed (subset) | 0.0007; 0.0009 |
| E1 MFA | −0.015 [−0.036; 0.007] | +0.016 [−0.012; 0.044] | +0.015 [−0.004; 0.034] | 0.064 / 0.32 | insufficient precision | 0.0015; 0.0021 |

Holm — for 7 X (P3, P5, P6, P7, H9‑b, V‑M1, MFA); null ridge values are not included in the family. Var(y | controls) ≈ 1.31.
- The regularization path removes the compression artifact: for null ridge, S1p ≈ 0.
- No X refutes "subset" by S1p after Holm. For P7, the lower bound is above 0, but p_Holm = 0.12.
- Conclusion r1 "FA, kNN, soft-impute, HGB carry their own signal" was an artifact of the two-control S1p and **retracted**.
- This is exploration on an open sample. For T1, T2, and T5 on IPIP‑5, no version of S1 has yet been computed. T1 predictions on IPIP‑4 are lost, so S1p(T1) was not computed.

---

## 3. C̄: pairing contrast, averaged over splits into pairs

### 3.1. Defect (review E2 / V‑M1, item 2; reproduced)

C in v3 is conditional on a single split of test people into pairs (seed 8149). On IPIP‑4 (target C):
- SD C(P4) over 50 splits (8149…8198) — 0.0083 versus bootstrap-SE of a single split 0.0103;
- C(P4) = 0.0902 on split 8149, **C̄(P4) = 0.0936** on average over 50.

### 3.2. Definition

- **C̄(X)** — mean C(X) over 50 partitions. Partition m is constructed by the same algorithm `pairs_and_draws`, seed for halves s = 8149 + m, m = 0…49. **C̃̄ = k·C̄.**
- **Primary CI — by people influence.**
  - φ_i — mean over partitions of the pair value with person i; ψ_i = 2φ_i − C̄ (mean of ψ equals C̄).
  - 95 % (90 %) CI — percentiles of the bootstrap of mean ψ: 10,000 samples of people, seed 42; multiplied by k.
  - **Differences** (H11c: C̃̄(T5) − C̃̄(T5‑perm); H2a: C̃̄(P4) − C̃̄(X)) — bootstrap of mean k₁ψ⁽¹⁾ − k₂ψ⁽²⁾ on the same samples of people.
- **Secondary CI — variance decomposition:** SE² = mean_m SE²_pair,m − (1 − 1/50)·Var_m(C_m), where SE²_pair **is averaged over all 50 partitions**.
- **Verdicts for H2a, H2b, H11c, H12c and condition H3 (lower bound C̃̄ > 0) are issued only based on the primary CI.** Discrepancy with the secondary CI is noted and does not change the verdict.
- Registered C / C̃ (partition 8149, pair bootstrap) is reported alongside.
- **Equivalence boundary H2b for R5 — ±0.25·C̄(P4)**, where C̄(P4) is the point estimate on the same sample (on IPIP‑5 — on IPIP‑5).
- S‑dup (v3.1): all 50 partitions are rebuilt anew on the remaining people.

### 3.3. Verification (open IPIP‑4)

**Actual target, P4.**
- SE by influence — 0.0093.
- Bootstrap of people with re-pairing (M = 10, B = 200; a duplicate is forbidden to be paired with its own copy) — 0.0090.
- Variance decomposition — 0.0064, with SE²_pair from a single partition — 0.0061.

Under signal, the decomposition is anti-conservative, therefore the CI by influence is chosen as primary.

**Null permutations of the target** (zero coverage by 90 % CI, nominal 0.90):

| X | 1,000 perms: single partition (pair bootstrap) | 1,000 perms: C̄ by influence | 100 perms (4041…4140): C̄ by influence | 100 perms: C̄, decomposition (mean over 50) | SD C̄ over 100 perms / SE influence / SE decomposition |
|---|---|---|---|---|---|
| P4 | 0.911 | 0.953 | 0.94 | 0.87 | 0.0075 / 0.0086 / 0.0073 |
| P3 | 0.906 | 0.951 | 0.95 | 0.88 | 0.0087 / 0.0100 / 0.0084 |
| P5 | 0.910 | 0.943 | 0.90 | 0.85 | 0.0056 / 0.0064 / 0.0055 |
| P6 | 0.905 | 0.946 | 0.95 | 0.82 | 0.0084 / 0.0096 / 0.0081 |
| P7 | 0.903 | 0.955 | 0.96 | 0.87 | 0.0067 / 0.0082 / 0.0069 |
| V‑M1 | 0.909 | 0.951 | 0.94 | 0.87 | 0.0073 / 0.0084 / 0.0071 |
| P4 + call noise 0.3 | — | — | 0.96 | 0.93 | 0.0061 / 0.0078 / 0.0066 |
| R5‑like X | — | — | 0.94 | 0.91 | 0.0046 / 0.0055 / 0.0047 |

- CI by influence is conservative by approximately a factor of 1.15.
- Narrowing of CI C̃(P4) relative to a single partition — about 10 % (SE 0.0103 → 0.0093).
- Independence from random partitioning is bought at this price.

---

## 4. Negative control target: new criterion

### 4.1. Defect (E2, reviews)

Criterion v3 — one permutation (seed 4040), 90 % CI C̃ of each X within ±0.25·C(P4). **It was replaced after failing on open IPIP‑4 and IPIP‑1 (R7, E2). New thresholds were estimated on the same R7 v1.1 forecasts.**

With a functioning pipeline (1,000 permutations 4041…5040, registered boundary 0.25·C(P4, 8149) = 0.0226) it passes:

| P4 | P3 | P6 | P7 | V‑M1 | All X at once |
|---|---|---|---|---|---|
| 48 % | 26 % | 31 % | 58 % | 52 % | **13 %** |

The argument "mean of null C̃ ≈ 0, therefore no defect" is untenable: this mean is ≈ 0 by symmetry for almost any formula C (review E2 / V‑M1, item 3). Therefore, the criterion below is justified by power against specific defects.

### 4.2. What a permuted test target can check

| Defect | Detects? | Why |
|---|---|---|
| Incorrect CI (too narrow bootstrap) | **yes, via coverage** | under null, the share of 90 % CIs containing 0 falls below nominal |
| Estimated target falls into forecast on real history but not on permuted | **yes, via mean shift** | C̃ shifts by ε·(s(ỹ) − s(X)) > 0 |
| Same leakage in all calls | no | reduced in C |
| Model memorized **real** answers (training, pretraining) | no | on ỹ shift ≈ 0 (0.0001–0.0005 per unit ε) |
| Error in formula C, symmetric under target permutation | no | mean ≈ 0 by symmetry; caught by R7 check codes (C(P1) = C(PS) = C(P2) = 0, match with R6, C(X̃) = k·C) |

### 4.3. Criterion (main)

**100 permutations** of the target among test people are used: j‑th = `default_rng(4040 + j).permutation(1600)`, j = 1…100 (seeds 4041…4140). Statistic on permutation — **C̃ on partition 8149 with pair bootstrap** (as in v3). For each non-constant X:
- **(a) Coverage.** At least **78 out of 100** 90 % CIs of C̃ contain 0.
- **(b) Mean equivalence.** C̃̄ ± 1.645·SD/√100 lies within **±0.25·C̄(P4)**; C̄(P4) is the estimate on the real target of the same sample.
- **(a′) Coverage of main CI C̄ (B3).** On the same 100 permutations, at least **78 out of 100** 90 % CIs of C̃̄ by influence (ψ, §3.2) contain 0 (on IPIP‑4 coverage 0.90–0.96, `work/v34/part-pairs2.json`).

Violation of (a), (a′) or (b) in at least one X means a defect; analysis H2–H3 stops before review. The mean C̃ over 100 permutations is reported for each X as **bias under null**: on IPIP‑4 for P4 +0.0022, for P3 +0.0024, for P6 +0.0027, for H9‑b +0.0001.

### 4.4. Operating characteristics (IPIP‑4; 1,000 permutations = 10 blocks of 100; boundary 0.25·C̄(P4) = 0.0234)

**Passing with a functioning pipeline.**

| Criterion | P4 | P3 | P6 | P7 | V‑M1 | P4 + noise 0.3 | R5‑like | All X |
|---|---|---|---|---|---|---|---|---|
| v3, one permutation (registered boundary 0.0226) | 0.48 | 0.26 | 0.31 | 0.58 | 0.52 | — | — | 0.13 |
| one permutation, ±0.40·C̄(P4) | 0.98 | 0.91 | 0.92 | 0.99 | 0.99 | 0.99 | 1.00 | 0.88 |
| one permutation, ±0.50·C̄(P4) | 1.00 | — | — | — | — | — | — | 0.99 |
| **(a) coverage** (emp. coverage) | 0.911 | 0.906 | 0.905 | 0.903 | 0.909 | 0.915 | 0.885 | **10/10 blocks** |
| **(b) mean equivalence** | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | 10/10 | **10/10** |

R5‑like X — text forecast without cohort (H9‑a‑substitute) + N(0; 0.5²) on call. Noise is fixed for all target permutations. k is calculated from training forecasts with the same noise.

**Power.**
- **Too narrow CI** (half‑width × f). Proportion of blocks where (a) passes for all X:

  | f | 1.0 | 0.9 | 0.8 | 0.7 | 0.5 |
  |---|---|---|---|---|---|
  | (a) passes | 1.0 | 0.9 | 0.4 | **0.0** | **0.0** |

  Binomially: for X with coverage 0.905 P(≥ 78/100) > 0.999; at 0.755 — 0.33.
- **Leakage of the estimated target into the forecast on the actual history** (X_real + ε(ỹ − X_real)). Shift C̃ equals g·ε, threshold (b) is reached at ε*:

  | X | g | ε* | (b) passes at ε = 0.0075 / 0.01 / 0.0125 / 0.015 | ±0.40, one permutation, at ε = 0.01 / 0.015 / 0.02 |
  |---|---|---|---|---|
  | P4 | 2.53 | 0.0093 | 1.0 / **0.0** / 0.0 / 0.0 | 0.38 / 0.05 / 0.00 |
  | P5 (k = 1.74) | 4.39 | 0.0053 | 0.0 / 0.0 / 0.0 / 0.0 | 0.00 / 0.00 / 0.00 |
  | P4 + noise 0.3 (k = 0.77) | 1.94 | 0.0121 | 1.0 / 1.0 / **0.0** / 0.0 | 0.68 / 0.26 / 0.04 |
  | R5‑like (k = 0.62) | 1.57 | 0.0149 | 1.0 / 1.0 / 1.0 / **0.1** | 0.97 / 0.74 / 0.27 |

  Criterion (b) — a sharp equivalence test at the threshold 0.25·C̄(P4) **in units of C̃**. For X with small k (call noise, R5) the same threshold corresponds to a larger ε. Single criteria miss leakage at the threshold in 38–97 % of cases.
- **Leakage into all calls** and **memorized actual answer** (ε = 0.05) pass the same as at zero: outside coverage by construction (§4.2).

### 4.5. What is reported

The registered criterion v3 (seed 4040, boundary 0.25·C(P4, 8149)) is calculated and reported with a note on its passing at zero (48 % for P4, 13 % for all X). Its failure without failure of (a) or (b) is not considered a defect.

---

## 5. Leakage control in training: target permutation among training people

- **Procedure.** For each of M = 100 seeds 6041…6140:
  1. target vectors of 10 items C are permuted among **training** people before fitting: `default_rng(seed).permutation(2000)`;
  2. X is refitted according to its own recipe, hyperparameters remain the same;
  3. C̃ is calculated (k — from X on real training targets) and MSE on the **real** test target.
- **Rules by X classes.**

  | X Class | Null Hypothesis | Criterion |
  |---|---|---|
  | Local X, learning only from the cohort (P‑competitors, V‑M1) | E[C̃_perm] = 0 exactly | **mandatory:** 99 % CI of mean C̃ over 100 seeds (± 2.576·SD/√100) contains 0. Descriptively: MSE(X_perm) − MSE(P1) ≥ 0 |
  | X taking only marginals from the cohort (T1: personal LoRA with cohort marginals) | "history → target" link from the cohort is not learned at all | **not defined** |
  | R5 (without cohort) | no learning | **not defined** |
  | X with LLM prior and cohort learning (T2, T5, R5‑icl) | prior may yield C̃ > 0 even without cohort | C̃_perm ≤ C̃ of the same base without cohort learning (T5 → base Qwen3.5‑9B without LoRA; R5‑icl → R5); otherwise control is **descriptive**. Rule if control is performed: upper bound of one‑sided 99 % CI of difference C̃_perm − C̃(base) ≤ 0 (B4). Requires new trainings or calls on Adaption — **only by separate user decision** |

- **Memorization during pretraining is not caught by this control.** IPIP archive is public (v3.1 §5).
- **Operating characteristics (IPIP‑4; P3, P4, P5; 100 seeds).** Leakage was modeled as follows: φ·1,600 test people with real histories and targets were added to training.

  | Leakage | P4: mean C̃ [90 % CI of mean]; ΔMSE vs P1 | P3 | P5 |
  |---|---|---|---|
  | none | −0.0001 [−0.0011; 0.0008]; +0.014 | +0.0004 [−0.0010; 0.0017]; +0.008 | +0.0005 [−0.0004; 0.0014]; +0.014 |
  | 80 people (5 %) | **+0.0054** [0.0044; 0.0063]; +0.003 | **+0.0075** [0.0062; 0.0087]; −0.004 | **+0.0043** [0.0034; 0.0052]; +0.007 |
  | 400 (25 %) | +0.017 (0.19·C(P4)); −0.025 | +0.020; −0.028 | +0.018; −0.010 |
  | 1,600 (100 %) | +0.051; −0.078 | +0.054; −0.069 | +0.049; −0.057 |

  - Without leakage, the null test passes for all three X; nominal false alarm rate is 1 % per X.
  - Leakage of 5 % of test people is visible at z ≈ 9–11; 2 % (32 people, P4) — at z ≈ 2.4, on the boundary.
  - The corridor ±0.25 is unsuitable here: it lets through leakage of 25 % of test people.

---

## 6. Secondary benchmark P4‑CV

- **Defect (review E2 / V‑M1, item 1; reproduced).** 5‑fold CV on training IPIP‑4 yields optimum α = 300 in both histories:

| History | α = 30 | α = 100 | α = 300 | α = 1,000 |
|---|---|---|---|---|
| E+A, CV‑MSE | 1.3661 | 1.3641 | **1.3623** | 1.3687 |
| ES+O, CV‑MSE | 1.3171 | 1.3151 | **1.3133** | 1.3200 |

- Out-of-sample slope: 0.82 / 0.88 at α = 30 and 0.98 / 1.01 at α = 300.
- IPIP‑4 test (exploration): Δ(P4‑CV − P4) = −0.0040 [−0.0061; −0.0018]. This is comparable to the threshold −0.005.
- **Decision (symmetric).**
  - **Verdicts H10b, H11b, H12b are issued only against P4** (α = 30) according to v3 rules, including Holm.
  - **P4‑CV** — ridge with standardization, α by 5-fold CV (`KFold(5, shuffle, random_state=0)`) on 2,000 training IPIP‑4 people separately for each history from the grid {1, 3, 10, 30, 100, 300, 1,000, 3,000}. On IPIP‑4 the selection equals 300 / 300; on IPIP‑5 it is transferred. P4‑CV serves as a **qualifier**: Δst against P4‑CV (stacking `P4‑CV + β_j(X − P4‑CV)`, β_j by the same cross-fit) is always reported.
  - **For any divergence** of verdicts against P4 and P4‑CV — in either direction — both are written with the formulation "within reference undercompression".
  - **Consequences of "refuted" against P4 are preserved.** This is scenario D and external repetition D′ on 100NP and HEXACO (v3 §8): they are launched even when the verdict against P4‑CV is different.
  - Δ(P4‑CV − P4) on IPIP‑5 is reported descriptively.

## 7. What Does NOT Change

- Data, samples, lotteries, IPIP‑5 manifest, separate access, reserve, S‑dup (v3.1); approaches, volumes and budget (v3, v3.2, v3.3, v3.5).
- Main reference **P4** (α = 30) in all hypotheses and in S1p/S1c (P4 enters the regularization path as point α = 30).
- Thresholds H1, H1+, H2a, H4, H10a, H10b (−0.005), H11a/b, H12a/b; three-outcome rule and Holm v3.
- Threshold 0.25 in the equivalence boundary H2b for R5 (only the reference estimate changes: C̄(P4) instead of C(P4, 8149) — §1, item 3).
- Threshold R4 0.02.
- Definition of d_X, calibration of C on synthetics (E1, verdict N0) and normalization C̃ = k·C.

## 8. What Is Reported in the Article

- **Previously registered versions**, marked "registered in v3 / R4 / R7" and their known characteristics:
  - S1 and verdict R4: at zero −0.077 / −0.028, "subset" is almost automatic;
  - C / C̃ on partition 8149 with pair bootstrap;
  - negative target on seed 4040 with boundary 0.25·C(P4, 8149): 48% / 13% pass rate at zero;
  - Δ to P4.
- **Versions v3.4** — main ones:
  - H2 by C̃̄ with CI on influence;
  - H3 by S1p (path) with three outcomes;
  - negative target by (a) and (b).

  Alongside: S1c, two-control S1p of revision r1, secondary CI C̄, P4‑CV.
- If verdicts of the old and new version diverge, both are indicated in the article along with the reason (instrument defect, §2–§4).

## 9. Limitations

- **S1p > 0 means information outside the ridge regularization path on the same cohort, not outside the cohort.**
  - Ridge, differing from P4 only by shrinkage (including P4‑CV), does not differ from zero by S1p or is undefined.
  - S1p captures a nonlinear signal and a linear association estimated differently than ridge on this cohort: population (oracle) or structural (FA in the factor world).
  - S1p > 0 does not mean that X is more accurate than ridge. Accuracy is tested by H10b, H11b and H12b (§6).
- **Thresholds 78/100 and 0.25 are fixed by this amendment.** Recalculation of operating characteristics on R7 v1.2 predictions (parallel session, `work/r7/`) is purely descriptive and does not change the thresholds. All numbers in §2–§5 were obtained on R7 v1.1 predictions (`work/r7/superseded-v1.1/r7-ipip4.npy`, SHA‑256 `c07b0f77…`) and V‑M1 (`3e2ba45f…`).
- Synthetics are a linear factor model E1 with rounding. The power of S1p against other forms of signal outside the path has not been measured.
- Monte Carlo SE of proportions in synthetics ≈ 1.1 p.p. (200 sets); OC of the negative control — over 10 blocks with binomial and normal approximations; coverage of C̄ over 100 permutations has SE ≈ 3 p.p.
- T1 predictions on IPIP‑4 are lost; S1p(T1) on IPIP‑4 has not been calculated.
- The choice of the main statistic H3 and the negative-target criterion was made after viewing the unsealed IPIP‑1/IPIP‑4 (see chronology). The confirmatory strength of v3.4 relies entirely on the fact that IPIP‑5 is not unsealed.
