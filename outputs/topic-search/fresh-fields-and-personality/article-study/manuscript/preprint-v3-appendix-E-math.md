## Appendix E A mathematical account of every line of work

**Correction (13 December 2026).** A first version read the forward level slope a < 1 and the evidence weight β < 1 as a systematic "conservatism" of the models. Both are expected for any calibrated forecaster that knows less than the truth; in the calibration direction (observed on forecast) the models' item levels are roughly calibrated (block medians 0.88–1.18, `calib_direction.py`). We withdrew the conservatism reading; what survives is the person-level over-dispersion b < 1, the large, item-specific and shared level error, and the exact identities. This version also corrects the errors noted below (ensemble counts, the N\* comparison, the twin retest, the caricature ratio, the weight-space claim). Each subsection states a model or an identity, the prediction it makes, and the check on our own numbers. The notation follows Section 3.11 of the main paper: for a forecast F and answers Y, the error ledger MSE = O + C + I + B + S + L_R (offset, compression, item-specific level, boldness, structure deficit, error left by the reference); a is the population slope, β the weight on the individual evidence relative to the reference, b the calibration slope.

### E.0 Formal statements and proofs

Notation. Items j = 1..J; for item j, n_j answering people p and answer columns k (one-hot options, or one score column). Y_{pjk} answers, F_{pjk} forecasts, μ_Y, μ_F their means over people within (j, k), D_Y = Y − μ_Y, D_F = F − μ_F. Sums Σ over people are divided by n_j (person averages) and then summed over (j, k); MSE is this total divided by J.

**Proposition 1 (exact error ledger).** Let r_{jk} = μ_F − μ_Y and d_{jk} = μ_Y over the N item-columns; let (c, a − 1) be the least-squares coefficients of r on (1, d) with residual e. Let W = Σ D_Y², V = Σ D_F², K = Σ D_F D_Y (person averages summed over item-columns), ρ² = K²/(VW), b = K/V. Then

  J · MSE = N r̄² + (1 − a)² Σ (d − d̄)² + Σ e² + V(1 − b)² + W(1 − ρ²),

that is O + C + I + B + (S + L_R) after division by J, and for any reference R with correlation ρ_R, W(1 − ρ²) = W(1 − ρ_R²) + W(ρ_R² − ρ²).

*Proof.* Within (j, k), Σ_p (F − Y)² / n_j = (μ_F − μ_Y)² + Σ_p (D_F − D_Y)² / n_j, because the cross term 2(μ_F − μ_Y) Σ_p (D_F − D_Y) vanishes (deviations sum to zero). Summing, J · MSE = Σ r² + (W − 2K + V). For the level part, least squares makes e orthogonal to 1 and to d, so Σ r² = Σ r̂² + Σ e², and r̂ = c + (a − 1)d = r̄ + (a − 1)(d − d̄) with (d − d̄) ⟂ 1, so Σ r̂² = N r̄² + (a − 1)² Σ (d − d̄)². For the person part, W − 2K + V = (W − K²/V) + (V − 2K + K²/V) = W(1 − ρ²) + V(1 − K/V)². The reference split is an identity. ∎

The B term is the reduction achieved by the best single rescaling λ of all deviations: min_λ (W − 2λK + λ²V) is attained at λ = b and equals W(1 − ρ²).

**Proposition 2 (conservative-noisy reader).** Suppose D_F = β D_R + η with Cov(η, D_R) = Cov(η, D_Y) = 0 and a calibrated reference, Cov(D_Y, D_R) = Var D_R = V_R. Then b = β V_R / (β² V_R + V_η), and b < 1 if and only if V_η > β(1 − β) V_R.

*Proof.* Cov(D_F, D_Y) = β V_R and Var D_F = β² V_R + V_η; divide. The inequality rearranges b < 1. ∎

Two boundary cases matter. A Bayesian reader whose information is a subset of the reference's has D_F = E[D_Y | its information], hence Cov(D_F, D_Y) = Var D_F and b = 1, while β < 1: under-weighting relative to a better-informed reference is not a bias. This requires the attributes that define the levels (here party and ideology, which are in every persona) to be part of the reader's information: if the grouping carries information the reader lacks, a Bayesian reader can show b_G > 1 and b_I < 1 at once. Under that condition, b < 1 cannot arise from missing information and is the miscalibration that matters. The decomposition into reaction β and noise η requires Cov(η, D_Y) = 0, which fails in our data (the residual correlates with the answers in 43 of 44 opinion model-blocks), so b < 1 is reported as over-dispersion without attributing it to noise or over-reaction.

**Corollary 3 (averaging).** Let M readers share β and the population slope a, with noises of equal variance V_η and pairwise correlation r_η. Their average has noise variance V_η (r_η + (1 − r_η)/M), so its calibration slope is b_M = β V_R / (β² V_R + V_η (r_η + (1 − r_η)/M)), which increases in M toward β V_R / (β² V_R + r_η V_η), and toward 1/β if r_η = 0. Its population slope is a, so its compression term C is unchanged, while its item-specific term I is at most the readers' average (convexity of the square) and equal to it for the shared part.

*Proof.* Variance of an average of equicorrelated variables; the mean of the forecasts has the readers' common slope a; Σ e² is a convex function of the forecasts. ∎

Note that the ensemble's level slope equals the mean of the readers' slopes exactly, because the least-squares slope is linear in the forecasts; a claim that averaging keeps compression is therefore an identity, not a finding. Averaging removed nearly all excess spread in four of seven blocks, reduced it in two and overshot into timidity on IPIP-NEO (b = 1.26, B up 2.5-fold).

**Proposition 4 (gap cancellation).** If a per-item offset c_j, estimated from any labelled people, is added to every forecast of item j, the estimated difference between the means of two groups of unlabelled people equals the forecasts' own difference. Its error therefore does not depend on how many people were labelled.

*Proof.* (1/|A|) Σ_A (F + c_j) − (1/|B|) Σ_B (F + c_j) = (1/|A|) Σ_A F − (1/|B|) Σ_B F. ∎

**Proposition 5 (finite-population law).** Draw n of N people at random without replacement; let ȳ_n be the mean of the drawn people and ȳ_rest that of the other N − n, with population variance S² (divisor N − 1). Then Var(ȳ_n − ȳ_rest) = S² (1/n + 1/(N − n)).

*Proof.* With ȳ the mean of all N, ȳ_rest = (N ȳ − n ȳ_n)/(N − n), so ȳ_n − ȳ_rest = N (ȳ_n − ȳ)/(N − n). Under sampling without replacement Var(ȳ_n) = (1 − n/N) S²/n. Hence Var = N²/(N − n)² · (N − n) S²/(N n) = S² N/(n(N − n)) = S²(1/n + 1/(N − n)). ∎

For a difference of two such contrasts (a gap) the same form holds with group-specific variances and group sizes, up to the randomness of the group sizes, which is why we fit one constant k at n = 50 and check the shape at n = 100 and 200.

**Proposition 6 (power-tuned prediction-powered mean).** With n labelled and infinitely many unlabelled people, the estimator ȳ_n − λ(f̄_n − E f) has variance (Var Y − 2λ Cov(Y, f) + λ² Var f)/n, minimised at λ\* = Cov(Y, f)/Var f with value Var Y (1 − ρ²)/n, ρ = Corr(Y, f). Its effective sample size is n/(1 − ρ²).

*Proof.* Expand the variance of a linear combination and minimise the quadratic in λ. ∎

**Proposition 7 (geometry of an attenuated prior).** For vectors R (prior) and ρ (target) of off-diagonal correlations, min_κ ‖κR − ρ‖² = ‖ρ‖²(1 − cos²θ), attained at κ\* = ⟨R, ρ⟩/‖R‖², with cos θ = ⟨R, ρ⟩/(‖R‖‖ρ‖).

*Proof.* κ\*R is the orthogonal projection of ρ on span(R); Pythagoras gives ‖ρ − κ\*R‖² = ‖ρ‖² − ⟨R, ρ⟩²/‖R‖². ∎

The break-even sample size of Section E.3 compares this with the asymptotic variance (1 − ρ²)²/N of a sample correlation [Fisher], summed over entries; it is a heuristic, since a tuned ridge is a stronger comparator than raw sample correlations.

**Proposition 8 (information along the image chain).** Let T be a person's true answers, X the persona text given to the generator, Z the image and W a rater's reading. If the generator sees only X and the rater only Z, T → X → Z → W is a Markov chain and I(T; W) ≤ I(T; Z) ≤ I(T; X). For any estimator T̂(Z) with mean squared error m and Gaussian T of variance σ², I(T; Z) ≥ ½ log(σ²/m).

*Proof.* The first part is the data-processing inequality. For the second, h(T | Z) ≤ h(T − T̂(Z)) ≤ ½ log(2πe m) by the maximum-entropy property of the Gaussian, and h(T) = ½ log(2πe σ²). ∎

For discrete targets and leave-one-out estimates the Gaussian bound is only approximate; the appropriate notion is usable (V-)information [@xu2020usable], which need not obey the data-processing inequality. Cross-validated R² values therefore give approximate lower bounds on each link; two lower bounds can appear in the wrong order without violating the inequality, which is how the two apparent violations in Section E.7 should be read.

**Proposition 9 (exchange rate).** If a regression trained on N people has risk L + κ/N, a predictor with risk M ∈ (L, L + κ) is worth N\* = κ/(M − L) people, and removing ledger terms T from M raises it to κ/(M − ΣT − L).

*Proof.* Solve L + κ/N\* = M. ∎

**Proposition 10 (hard answers).** If a binary forecast F ∈ {0, 1} has within-item correlation ρ with a binary answer Y, its calibration slope is b = ρ sd(Y)/sd(F), and the share of its person error removable by shrinkage is V(1 − b)²/(W − 2K + V).

*Proof.* b = Cov/Var F = ρ sd(Y) sd(F)/sd(F)²; the second part is Proposition 1. ∎

**Proposition 11 (simulator and predictor).** Let m(x) = E[Y | x] and let a reader output F with E[F | x, Y] = E[F | x] (it does not see the answer). (a) If F is an independent draw from the conditional distribution of Y given x, then Cov(F, Y) = Var m and Var F = Var Y, so b = Cov(F, Y)/Var F = Var m / Var Y = corr(F, Y). (b) If F = m(x), then Cov(F, Y) = Var m = Var F, so b = 1 and corr(F, Y) = sd m / sd Y. (c) For any reader, b = ρ · sd(Y)/sd(F). Writing sd(F)/sd(Y) = ρ^γ therefore gives b = ρ^(1 − γ) by construction: γ is a re-expression of the spread ratio, not a law, and its only possible empirical content is constancy across items and levels. (d) The level statements hold for the person level; at the group level, the cell means of a sampler's draws average out its noise, so with large cells a sampler approaches b_G = 1 and ρ_G = 1.

*Proof.* (a) Given x, F and Y are independent with the same conditional distribution, so Cov(F, Y) = Cov(E[F | x], E[Y | x]) = Var m, and Var F = Var Y by identical marginals. (b) Cov(m, Y) = Cov(m, m + (Y − m)) = Var m since Y − m is uncorrelated with any function of x. (c) b = Cov(F, Y)/Var F and ρ = Cov(F, Y)/(sd F sd Y), hence b = ρ sd Y / sd F. (d) The cell mean of n independent draws has conditional variance shrinking as 1/n. ∎

The constancy of γ is weak in our data, and the models' person-level spread (13–19 % of the answers') is far from a sampler's; Section 3.14 therefore withdraws the exponent law.

**Proposition 12 (pooled slope as a mixture).** Let the person-level deviations of forecast and answer split into group parts (cell mean minus item mean) and within-group parts, F = F_G + F_I and Y = Y_G + Y_I, with every group part orthogonal to every within-group part (as for cell means and deviations from them, person-weighted). With V_l = Var F_l, K_l = Cov(F_l, Y_l) and b_l = K_l / V_l, the pooled slope is b = (V_G b_G + V_I b_I) / (V_G + V_I).

*Proof.* Cov(F, Y) = K_G + K_I and Var F = V_G + V_I because the cross terms vanish by orthogonality; substitute K_l = b_l V_l. ∎

**Proposition 13 (when personalisation pays).** Let C = F_root + F_G be a reader's group forecast and F_t = C + t F_I. Then R(C) − R(F_t) = V_I t (2 b_I − t), with R the expected squared error. Hence: the reader has within-group information iff b_I > 0 (some t > 0 helps); its personalised forecast as given (t = 1) beats its own group forecast iff b_I > 1/2; the best scale is t = b_I, with gain V_I b_I².

*Proof.* R(C) − R(F_t) = 2t Cov(F_I, Y − C) − t² V_I, and Cov(F_I, Y − C) = Cov(F_I, Y_I) = b_I V_I because F_I is orthogonal to the root and group parts of Y and of C. ∎

**Proposition 14 (cost of one calibration factor for two levels).** Rescaling both parts by one factor λ instead of separate factors λ_G, λ_I raises the minimal squared error by V_G V_I (b_G − b_I)² / (V_G + V_I).

*Proof.* With separate factors the minimal error is W − K_G²/V_G − K_I²/V_I; with one, W − (K_G + K_I)²/(V_G + V_I). Their difference equals V_G V_I (b_G − b_I)²/(V_G + V_I) by direct expansion. ∎

**Proposition 15 (how much personalisation to keep).** With F_t as in Proposition 13 and F = F_1, R(F) − R(F_t) = V_I (1 − t)(1 + t − 2 b_I). Hence for 0 < t < 1, F_t beats both F and C iff 2 b_I − 1 < t < 2 b_I. For a family of readers with slopes b_1, …, b_M in (0, 1), a common t beating every F_m and every C_m exists iff max_m b_m − min_m b_m < 1/2.

*Proof.* R(C) − R(F_t) = V_I t(2 b_I − t) by Proposition 13, so R(F) − R(F_t) = V_I [t(2 b_I − t) − (2 b_I − 1)] = V_I (1 − t)(1 + t − 2 b_I). Both differences are positive for 0 < t < 1 iff t < 2 b_I and t > 2 b_I − 1. The windows (2 b_m − 1, 2 b_m) ∩ (0, 1) intersect iff 2 b_max − 1 < 2 b_min. ∎

**Proposition 16 (the limit of rescaling).** With the components of Proposition 1 orthogonal, the risk after separate real multipliers λ_P, λ_G, λ_I on the item, group and individual deviations is minimised at λ_l = b_l and equals Σ_l W_l(1 − ρ_l²); the largest attainable gain is Σ_l V_l(1 − b_l)². Here P, G and I are the item, group and within-group components of Section 2 (the person tree of Proposition 12), W_l = ‖Y_l‖², V_l = ‖F_l‖² and K_l = ⟨F_l, Y_l⟩, each pooled as an average over observed answers. *Proof.* The components are orthogonal, so the risk is Σ_l (W_l − 2λ_l K_l + λ_l² V_l), and each term is minimised separately: at λ_l = K_l/V_l = b_l, giving W_l − K_l²/V_l = W_l(1 − ρ_l²), when V_l > 0; when V_l = 0 the term equals W_l for every λ_l, which is the same expression with ρ_l = 0. ∎ The multipliers are unconstrained and may leave the probability simplex, so the bound is optimistic for every model. The bound concerns linear maps of the forecast deviations: a nonlinear map, for example rescaling followed by clipping to [0, 1], can do better, and the bound says nothing about it. With answer shares known at the item level the bound becomes W_G(1 − ρ_G²) + W_I(1 − ρ_I²); with exact group shares it becomes W_I(1 − ρ_I²), but group shares that include the answer being predicted make that bound optimistic, and leaving the person's own answer out raises it.

**Corollary 16a (level-by-level comparison).** Let two forecasters A and B be decomposed on the same answers, so W_l is common to both. At level l the best risks after separate linear rescaling are W_l(1 − ρ_{A,l}²) and W_l(1 − ρ_{B,l}²), so A is better at that level after optimal rescaling of both if and only if |ρ_{A,l}| > |ρ_{B,l}|, and the ratio of attainable reductions ρ_{B,l}²/ρ_{A,l}² is scale-free. A unrescaled beats B optimally rescaled at level l if and only if W_l + (1 − 2b_{A,l})V_{A,l} < W_l(1 − ρ_{B,l}²), that is ρ_{B,l}² W_l < (2b_{A,l} − 1)V_{A,l}. *Proof.* Proposition 16 applied to each forecaster and level, with W_l depending only on the answers. ∎ If A is better at every level after optimal rescaling, then it is better in total under any nonnegative weighting of the levels, and against any choice of forecaster per level from a family each member of which A beats at that level. In the data the cohort regression satisfied the first condition at all three levels for 69 of 69 model-blocks and the second for 206 of 207 level comparisons (`within_level.py`).

*Remark (an arbitrary group forecast).* If the group forecast B is not the within-cell mean of F over the same people and items as the evaluation (for example, cells averaged over all people while the score uses those who answered), the risk is still quadratic, R(t) = R(0) − 2t C + t² V with V = E‖F − B‖² and C = E⟨F − B, Y − B⟩, so the window is t ∈ (0, 2C/V) against B and (2C/V − 1, 1) against F, with optimum t* = C/V; b_I is the special case C/V. On the v3.61 items the two coefficients differed by at most 0.0024 and no conclusion changed. Three points of R(t) identify V and C exactly.

On the 99 earlier model-blocks the window of Proposition 15 contained t = 0.6 for 91; that weight was then applied to the v3.61 items.

These are identities for unconstrained squared-error optimisation with population moments; for probability forecasts, rescaling must respect the simplex, and the factors must be estimated on data separate from the evaluation.

### E.1 The exchange rate has a closed form

**Model.** A regression trained on N people has the learning curve MSE(N) = L + κ/N (the classical O(1/N) excess risk). A predictor with error M is then worth N\* = κ / (M − L) people. Combined with the ledger, a repair that removes the terms T ⊂ {O, C, I, B} raises the exchange rate to N\*_T = κ / (M − ΣT − L); the level repair (T = {O, C, I}) is the ceiling that a pilot survey approaches as it grows.

**Check (IPIP-NEO, `nstar_law.py`, `nstar-law-ipipneo.json`).** Fitted on the ridge curve for N = 20–400: L = 0.832, κ = 8.67, largest residual 0.017. The law reproduces the interpolated N\* of the uncorrected models (for example 38 against 41 for GLM-5.2, 40 against 42 for the ensemble). The ledger, computed on the test people, gives the ceiling for a perfect level repair; applying the same law to a 50-person pilot drawn from the separate calibration pool gives what a real repair achieves: GLM-5.2 84 and 73, Gemma-4-31B 105 and 89, the ensemble 88 and 75, Qwen3.8-27B 22 and 21, Nemotron 23 and 22, DeepSeek 36 and 34, Qwen-SEA-LION 61 and 54. A small pilot recovers 85–96 % of the ceiling. (An earlier version compared the law's ceiling with the interpolated pilot value, which overstated the match.) The exchange rate is therefore not a free parameter: it is fixed by κ and by the part of the model's error that a repair cannot remove.

**Consequence for tasks (Section 3.7).** For a population margin the person terms B and S do not enter the error, so N\* for margins is governed by O + C + I alone and is large after a level repair; for individuals it is bounded by S. This is the task dependence of N\* that the held-out tests found.

### E.2 Survey estimators: two exact laws

**Gap cancellation.** A per-item level offset estimated from n labelled people is the same for Democrats and Republicans, so it cancels exactly in the Democrat-minus-Republican gap. The level-corrected gap equals the model's own gap; its error e_m is a pure structure bias and does not shrink with n. The classical gap estimator, whose target is the mean of the other 800 − n people, has error k·√(1/n + 1/(800 − n)) (finite-population law). Hence the crossover sample size n× solves k·√(1/n + 1/(800 − n)) = e_m.

**Check (`survey_laws.py`, `survey-laws-*.json`).** With k fitted at n = 50 only, the law predicts the classical error at n = 100 and 200 within 2.2 % (median 1.3 % and 0.9 %) across 30 model-blocks of v3.51–v3.53, and the predicted crossover falls in the observed interval (≤ 100, 100–200, > 200) for 26 of 30; the four misses lie within six people of a boundary or at 210 against 100–200. The level-corrected gap error is indeed flat (for example 9.96, 9.99, 10.06 points at n = 50, 100, 200 for Qwen3.5-397B in v3.52).

**PPI++ effective sample size.** For a population mean with many unlabelled people and the optimal power-tuning weight, the variance falls by the factor 1 − ρ², ρ the correlation of answer and forecast across people, so n_eff / n = 1/(1 − ρ²). Computed from the forecasts per item and option, this predicts the reported n_eff / n (1.01–1.10) with correlation 0.91 and mean absolute difference 0.01. Because the models' person-level correlations are small (ρ² below 0.1 for most item-options), power tuning can add only 5–10 % to n for margins, which is what Section 3.8 found. Prediction-powered inference does not use the model's structure for subgroup contrasts; the level correction does, which is why it wins for the gap at small n and loses its edge exactly where the finite-population law says.

### E.3 Structure priors: a geometry

**Model.** Write the off-diagonal correlations of a block as vectors: ρ (the cohort) and R (the elicited prior). A prior attenuated by κ\* = ⟨R, ρ⟩ / ⟨R, R⟩, as our methods choose κ by cross-validation, leaves squared error |ρ|²(1 − cos²θ), θ the uncentred angle between R and ρ; the zero target that a ridge shrinks toward leaves |ρ|². So cos²θ is the share of the cohort's correlation structure the prior knows in advance. Against a sample of N people, whose correlations have variance about (1 − ρ²)²/N, the attenuated prior helps while N < N_b = Σ(1 − ρ²)² / (|ρ|²(1 − cos²θ)).

**Check (`prior_geometry.py`, `prior-geometry-*.json`).** For the IPIP item prior cos²θ = 0.88 (κ\* = 0.70, sign agreement 84 %), N_b ≈ 210; the prior beat the tuned ridge at N = 10–100 in 90–100 % of subsamples and lost at N = 200 (both direct tests at N = 50 found the prior ahead of the tuned ridge). For GSS v3.34 the prior knew the structure within the history block (cos²θ = 0.80) and within the target block (0.90), but not the block that predicts a target from a history: cos²θ = 0.06 and sign agreement 47 %, no better than chance. There N_b ≈ 28 for the prior against 26 for the zero target, so the prior added nothing a ridge does not already do, and the prior failed at every N. The geometry separates the two results of Section 5 with one number.

### E.4 Group stereotypes: the caricature ratio and the evidence weight

The caricature ratio R (the model's change when one persona attribute is swapped, over the observed group difference; 144 cells, four models) was 0.72 [0.67, 0.76], so the models did not caricature. It is related to, but not the same estimand as, the evidence weight β of Section 3.11, which is a pooled slope of whole-persona deviations on a reference's deviations; both are below one, which is what any less-informed reader produces, so neither shows a bias by itself.

### E.5 Telling the model the level

If the prompt states a cohort's item average π, a reader with population weight a reports about u + a(π − u) for the mid-scale u and keeps a level error of order (1 − a)|π − u| plus its item-specific error. With a ≈ 0.6 the stated averages cannot be reproduced, which is what was found: all four models were less accurate than the printed averages. The level has to be applied to the output, not described in the input.

### E.6 Apparent personalisation from structure alone (E1)

For a linear reader f(x_H) = Σ_TH Σ_HH⁻¹ x_H (centred data) and a shuffled history x′ with the same covariance but independent of the target, the real history gives error tr Σ_TT − tr(Σ_TH Σ_HH⁻¹ Σ_HT) and the shuffled one tr Σ_TT + tr(Σ_TH Σ_HH⁻¹ Σ_HT), so the pairing gain is 2 tr(Σ_TH Σ_HH⁻¹ Σ_HT) ≥ 0, strictly positive whenever history and target covary. Our within-key shuffles keep part of the person (answers move only among items of the same domain and key), so the gain they measure is the item-specific part of the same quantity, but the conclusion is unchanged. A reader that knows only population structure therefore shows a positive pairing contrast; the contrast is evidence of structure, not of knowledge about the individual. This is what the synthetic five-factor control (E1) showed by simulation, and it is why Appendix A reports pairing gains next to ordinary error.

### E.7 Images: pixels, ratings and the information chain

*Tree node: person group nodes (religion, race, nativity, politics) and the leaf, read through a second output channel. Every number below comes from `img_math_pixels.py`, `img_math_ratings.py` and `img_math_chain.py` (`img-math-pixels.json`, `img-math-ratings.json`, `img-math-chain.json`).*

**Model.** A profile X (stated attributes) produces an image I = g(X, ε), with generator noise ε; a rater produces R = h(I, δ), with rater noise δ. For a person whose true traits are Y, the chain is Y → X → I → R. Three questions follow: how much of the pixel variation is caused by each stated attribute (pixel level); how reliably and with what weight the raters' readings track the stated attribute and the population (rating level); and how much information about the person's true traits survives each link (chain level).

**Proposition 1 (exact pixel decomposition).** In the controlled design (v3.40/v3.50: 20 base persons, one attribute swapped at a time), each swap family is a randomized complete block design: every base person i appears once at every level j of the swapped attribute. For any pixel statistic y_ij, with the model y_ij = μ + π_i + α_j + e_ij,

  SS_total = SS_person + SS_attribute + SS_residual

holds exactly, because in a balanced complete block design the row, column and residual projections are orthogonal. For a vector statistic (the 16 × 16 RGB thumbnail, 768 numbers) the same holds with sums of squares replaced by traces. We test α = 0 by permuting levels within persons (1,000 permutations), which keeps the block structure, and report the method-of-moments signal-to-noise ratio SNR = Var(α_j) / σ²_e.

**Result 1: stated attributes leave almost no trace in global pixel statistics.** Across the four families, the base person explains 26–54 % of the variance of the thumbnail and the residual explains 44–71 %. The swapped attribute explains only 2.0 % (politics), 4.8 % (religion), 3.3 % (race) and 3.1 % (nativity). The multivariate test detects only religion (p = 0.036). Of the eleven interpretable statistics (luminance, its spread, RGB means, warm–cool balance, saturation, colour entropy, edge density, a skin-pixel share and a skin-tone angle), colour entropy moves with politics, religion and race (attribute share 11–13 %, p = 0.049, 0.004, 0.011; SNR 0.16–0.19), and edge density moves with politics (8 %, p = 0.013; SNR 0.33). The skin-pixel share also moves with race (12 %, p = 0.010), but the rule behind it failed its validity check (below), so it is not interpreted. All other SNRs are at most 0.11. With 44 univariate tests, about two are expected below 0.05 by chance (five were observed), so only the colour-entropy pattern, which recurs in three families, is worth noting.

**Result 2: the semantic signal is spatially sparse.** The same images, read by the raters, give the opposite picture (Proposition 1 applied to the ratings). The swapped attribute explains 98 % of the variance in "Muslim item", 62 % in "Christian item", 61 % in "Jewish item" and 33 % in rated body size within the race family; the base person explains 96–97 % of rated age. The attribute changes almost nothing in the image as a whole but almost everything in a few objects: a head covering, a cross, a body outline. Information about the stated attribute is carried by a small set of pixels that global statistics average away. This is why the pixel channel of Appendix B (renderers, glyphs, colour) could not carry the person, and why a rater must read objects.

**Negative result: the skin-tone proxy is invalid.** A standard skin-pixel rule with the individual typology angle (ITA) gave white versions the *lowest* angle (−16.3°, against −2.5° to −3.6° for the other levels; 20 images per level). That is the reverse of the expected ordering, so the rule picks up furniture and walls. The proxy is excluded from every other analysis.

**Proposition 2 (rater noise attenuates binary contrasts).** If a rater classifies a binary feature with sensitivity s and specificity t, independently of the swapped attribute, the observed rate is p* = (1 − t) + (s + t − 1) p. Every difference between groups is therefore multiplied by s + t − 1 ≤ 1. Contrasts measured with an unreliable rater understate the drawn contrast.

**Result 3: rater reliability.** The two raters (Qwen3.5-397B, Gemma-4-31B) agree almost perfectly on gender, race and religious objects (Cohen's κ 1.00, 0.97; Muslim item 0.97, Christian 0.95, Jewish 0.87) and on age (ICC(2,1) = 0.97). They agree moderately on affluence (0.75) and tidiness (0.69), and poorly on body size (ICC 0.33; κ = 0.33 for overweight or obese). By Proposition 2, the body-size contrasts below are lower bounds.

**Result 4: the generator reads cues with weights far from one.** In the notation of Section 3.11, a group-level reader has population slope a, offset O and, for a pair of groups, weight β = drawn log odds ratio / benchmark log odds ratio. Bayes-consistent depiction means a = β = 1 and O = 0. Rates use the Jeffreys estimate; 95 % intervals come from 2,000 bootstraps over base persons.

| Cue (benchmark) | Weight | Offset (logit) | Reading |
|---|---|---|---|
| Body size by race, four groups (NHANES obesity) | a = 1.31 [0.88, 1.81] | −0.91 [−1.65, −0.40] | gradient kept or amplified, level far too thin |
| Black − white, overweight or obese (NHANES obesity) | β = 3.97 [1.95, 7.16] | — | amplified about fourfold |
| All 220 images, overweight or obese (≈ 72 %) | — | −2.24 | level offset |
| Muslim women with a Muslim marker, 13/13 (Pew 43 % always or mostly) | — | +3.58 | marker imposed |
| Firearm, conservative − liberal, 0/20 and 0/20 (GSS gun in home 50 % vs 24 %) | β = 0 [0, 0] | — | cue suppressed |
| Woman, conservative − liberal (true sample, v3.35) | β = −4.5 (GPT), −6.5 (Nano) | — | stereotype with the wrong sign |
| Whiteness (true sample, v3.35) | — | +1.79 (GPT), +0.26 (Nano) | level offset |
| Apparent on true age (v3.35) | a = 0.01 (GPT), 0.04 (Nano) | −12.8 y (GPT), −2.4 y (Nano) | hidden trait not conveyed |
| Rated on stated political views (v3.35, photo) | a = 0.39 / 0.41; b = 1.04 / 1.14 | — | conservative, like the text models |

The ledger of Section 3.11, applied across the four race groups on the logit scale, puts 69 % of the squared level error in the common offset O, 4 % in the slope term C and 26 % in group-specific error I. The image channel's level error is mostly a uniform thinning.

**Result 5: a taxonomy of cues.** The weights sort into four classes, and one reader model covers all of them:
- stated attributes with a conventional visual marker (religion, race and body) are amplified (β ≫ 1, large positive marker offsets);
- stated attributes whose marker is avoided are suppressed (firearms, flags: β = 0);
- stated attitudes drawn and read back are conservative (a ≈ 0.4, b ≈ 1), as in text;
- traits the prompt does not state are either not conveyed (age, a ≈ 0) or imputed by stereotype with the wrong sign (gender by politics, β < 0).

The text models of Section 3.11 sit in the third class only. The image channel adds the first, second and fourth.

**Proposition 3 (data processing).** The generator sees only the profile, so Y → X → I → R is a Markov chain. For every true trait Y, I(Y; R) ≤ I(Y; I) ≤ I(Y; X); for an attribute stated in X, I(Y; X) = H(Y). We estimate each term from below with leave-one-out predictive information: for binary Y, the cross-entropy gain in bits over the leave-one-out marginal; for continuous Y, the leave-one-out R², converted to Gaussian-equivalent bits −½ log₂(1 − R²). Penalties are fixed (L2 logistic, ridge), and each estimate gets a permutation null of 200 shuffles. These are lower bounds from a fixed model class, so estimates for different links can cross even though the true quantities cannot.

**Result 6: what survives the chain (v3.35, real GSS respondents).**
- *Stated political views.* These are fully in X: H = 2.54 bits for the 40 GPT profiles and 2.57 for the 20 Nano profiles. They survive into the abstract painting's pixels: ten colour and texture statistics give leave-one-out R² = 0.70 (GPT, 0.87 bits, p = 0.005) and 0.44 (Nano, 0.42 bits, p = 0.01). They survive less well into the rater's reading of the same painting (R² 0.40 and 0.18) and of the photograph (0.48 and 0.30), and not at all into the photograph's global pixels (−0.03 and 0.06).
- *A simple colour statistic carries more of the stated attitude than a large vision–language model reading the same picture.* The rater is the lossy link, and it under-reads the colour signal, consistent with its conservative slope (a = 0.41 for the painting, Result 4).
- *Hidden traits.* Six were tested: woman, white, college degree, married, age and income. Of 30 estimates per generator, 4 (GPT) and 9 (Nano) are positive. The significant ones are married and income from the stated answers (GPT: 0.10 bits, R² 0.06), married from the stated answers (Nano: 0.20 bits), and college and married from the rater's reading of the Nano painting (0.21 and 0.31 bits).
- *Two apparent violations of the data-processing inequality.* In both, R carries more than X about a hidden trait (Nano, n = 20; college: 0.21 against −0.03 bits; married: 0.31 against 0.20). They are what the lower-bound estimator and chance produce: X has ten predictors for twenty people and R has three, and 2 of 48 image-link tests below 0.05 is the chance rate. No violation appears in the larger GPT sample.
- *Gender, the trait the generators most visibly draw.* It is not recovered (GPT photo rating: −0.34 bits, worse than the marginal), because it is drawn from stated politics with the wrong sign (Result 4).

The image adds stereotype, not information about the person.

**Limits.** The analyses use 220 controlled and 60 + 60 v3.35 images. Groups are small: 20 base persons; 13 Muslim women images; 40 and 20 profiles in v3.35. Benchmarks are external and measure related but different constructs: obesity rather than rated overweight, and head-covering wear rather than any Muslim marker. Body size is the least reliable rating (ICC 0.33). The pixel statistics are deliberately interpretable, not exhaustive; a learned image embedding could find more structure, but none was available locally and none was downloaded. The images were generated through consumer interfaces whose settings we could not control.

#### Unit-level analysis (2026-12-13)

Every image, every pixel, every rater judgement and every real respondent was analysed separately; only averaged maps and aggregates leave the local machine (`img_unit_pixels.py`, `img_unit_influence.py`, `img_unit_disagreement.py`, `img_unit_chain.py`; `img-unit-*.json`; figures `../figures/img-math-pixelmap-<family>.png`).

![Figure E1](../figures/img-math-pixelmap-religion.png)

**Figure E1.** Pixel-level variance decomposition for the religion swaps, averaged over 20 base persons (128 × 192 pixels, CIELAB). From left: share of pixel variance due to the base person, to the swapped attribute (cyan outline: the one cluster that survives a cluster-mass test at 5 % family-wise error, on clothing and figure), to generation noise, and the mean colour difference between swapped and base images. The attribute's trace is small and local; most variance is the person and noise.


**Pixels.** Each of the 220 controlled images was resized whole to 128 × 192 (robustness: 64 × 96) in CIELAB, and the randomized-block split SS_total = SS_person + SS_attribute + SS_residual was computed at every pixel (exact; 24,576 pixels × 3 channels). Pooled over pixels, the swapped attribute explains 2.6 % (politics), 4.7 % (religion), 3.5 % (race) and 3.1 % (nativity) of pixel variance; the base person 24–51 %; generation noise 47–72 %. No single pixel survives the family-wise max-F threshold (1,000 within-person permutations) in any family, and no pixel of any named contrast (liberal − conservative, Black − white, Muslim − Protestant, foreign- − US-born) survives the sign-flip max-t threshold (2,000 flips over 20 base persons). Only religion has a significant cluster (cluster-mass test, FWER 5 %): 5.1 % of pixels, mass 1.35 times the null threshold, lying on the clothing of the lower body and the torso rather than on the background; the 64 × 96 analysis gives 5.5 % and 1.31. The attribute's effect energy is spread rather than concentrated (Gini 0.33–0.53; top 5 % of pixels hold 13–23 %) and only mildly enriched in the central figure window (enrichment 0.91 for politics, 1.02 race, 1.16 religion, 1.31 nativity). Paired swap differences are large at single pixels (mean |ΔLab| 8–12 units) but inconsistent in place across base persons, which is why they average out: in pixels, an attribute is a re-draw of a few objects and garments at varying positions, not a consistent shift. The share maps show the base person concentrated on the figure and the residual on the background.

**Influence of single units.** Leave-one-image-out and leave-one-base-person-out jackknives of every reader-model estimate: for body size by race (a = 1.30, offset −0.91 logits, Black–white β = 3.97), no single image (of 80) or base person (of 20) flips a sign or moves an estimate outside its bootstrap interval, and all Cook-like distances are below 1 (maximum 0.8; largest single-person shift of β 1.32 against a jackknife SE of 1.50). The Muslim marker is drawn on all 13 Muslim women, so every leave-one-out is identical (12 of 12). No firearm appears in any of the 40 politics images, so β = 0 for every leave-one-out. For the real respondents (v3.35), the drawn sex-by-politics log odds ratio is stable (GPT −4.47, jackknife SE 0.69; Nano −3.50, SE 0.88; no flips), but β itself is unstable for Nano (jackknife SE 18.8) because its denominator, the true log odds ratio in 20 persons, is small (0.54); the sign is never reversed. The read-politics slopes are stable (photo a = 0.39 and 0.41, b = 1.04 and 1.14; no flips, Cook < 1).

**Rater disagreement image by image.** Two vision raters disagree on objects and labels almost never (gender 0 %, race 2 % of images, religious objects 0–2 %, firearm, flag, truck 0 %) and often on graded judgements (age 46 % of images, body size 29 %, tidiness 20 %, affluence 15 %); the median image disagreement index is 0.09 (90th percentile 0.21). The swapped attribute does not explain disagreement (block shares 1.7–8.1 %, permutation p 0.09–0.47). Agreement on the marker of a swap is at ceiling at its stereotyped level and elsewhere (Muslim item 0.95 against 1.00; Jewish item 0.85 against 1.00; firearm and flag 1.00 against 1.00; no paired difference significant): stereotyped swaps do not produce extra consensus; consensus is a property of the variable type (object versus grade), and the noise that attenuates body-size contrasts (ICC 0.33) is the graded-judgement noise.

**Information chain, person by person.** For each of the 40 GPT and 20 Nano respondents the leave-one-out gain at each step was computed (bits for binary traits, contribution to R² for graded ones). The stated political view reaches the painting's colour statistics through many persons, not a few: positive gain for 25 of 40 persons, top 10 % carrying 41 % of the positive gain (total R² 0.70); the rater reading the same painting has positive gain for 31 of 40 (R² 0.40). For hidden traits the totals are at or below zero and about half of persons have positive gains, as expected under no information; per-person gains of consecutive steps are weakly correlated (for example pixels → rater on the photo, r = −0.19 to 0.78 across targets). Person-level "violations" of the data-processing inequality (a person whose rater gain exceeds his or her stated-answer gain) occur for 6–28 persons per target and are the noise of a single leave-one-out term; the inequality is a statement about expectations and holds in the totals (Section "Information chain" above).

**Limits of the unit view.** Twenty base persons fix the power of every pixel test; a 5 % effect per pixel in a 20-block design is below detection, so "no significant pixel" means "no consistent pixel", not "no pixel change". The v3.35 chain rests on 40 and 20 persons. Benchmarks are population rates, not the images' own persons.


---
title: "Mathematical anatomy of the cohort-trained LoRA adapters (T5 series)"
status: draft for the main paper / Appendix A; on the IPIP-4 test
created: 2026-12-13
code: lora_math_t5.py, lora_math_curves.py, lora_math_weights.py
outputs: lora-math-t5.json, lora-math-curves.json, lora-math-weights.json
---

### E.8 Adapters trained through Adaption: size, data, curves and weights

**Setting.** Adapters were trained through Adaption on the histories and answers of the same 2,000 IPIP-4 training people (prompt: 20 history answers, target one of 10 Conscientiousness items; recipe r 16, alpha 32, 2 epochs, lr 1e-4 unless stated). Variants: a size ladder on Qwen3.5-2B, 4B, 9B and Qwen3.6-27B; *perm* (each training person's history shuffled within domain and key, so the person's domain means are kept but the answer–item pairing is destroyed); *rep* (same data, second run); *relabel* (2B; the item texts permuted, answers unchanged); a platform-chosen recipe (*auto*, r 32, 3 epochs); a strong fixed recipe (*hp*, r 64, 4 epochs, lr 2e-4); larger-batch runs (*bs*); and two other families (gemma-3-4b-pt, gpt-oss-20b). Scored on the first 400 IPIP-4 test people (all adapters have them; 1,600 or 800 where available, with the same conclusions), each with the real history and four within-key shuffles. Reference: the tuned ridge P4-CV on the same input.

#### Two exact identities

**MSE ledger** (main paper Section 3.11): MSE = O + C + I + B + S + L_R, with population slope a, calibration slope b, and evidence weight β = Cov(D_F, D_R) / Var(D_R) on the ridge's person deviations. Exact to 1e-9 for every adapter.

**Information chain** (nats per answer; NLL = mean negative log probability of the true digit):

log 5 − NLL_X(real) = [log 5 − NLL_P1] + [NLL_P1 − NLL_X(shuf)] + [NLL_X(shuf) − NLL_X(real)],

i.e. cohort marginals + history aggregate (net of miscalibration) + item pairing. The telescoping is exact. Because the shuffle keeps the person's domain and key means, the last term is the information carried only by which answer goes with which item. For the ridge, a discretised normal (per-item σ from training residuals) is used; only its pairing term is comparable, since the normal shape penalises its aggregate term.

#### Results

| Adapter (n = 400) | MSE | O + C + I | B | S | a | β | b | Item pairing (nats) [95 % CI] | Train→test NLL gap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2B real | 1.351 | 0.005 | 0.003 | 0.024 | 1.01 | 0.73 | 0.82 | 0.023 [0.017, 0.029] | 0.015 |
| 2B perm | 1.375 | 0.008 | 0.001 | 0.048 | 1.04 | 0.41 | 0.88 | −0.000 [−0.002, 0.002] | 0.006 |
| 2B relabel | 1.360 | 0.005 | 0.001 | 0.036 | 0.96 | 0.38 | 1.12 | 0.009 [0.006, 0.013] | 0.006 |
| 4B real | 1.351 | 0.005 | 0.001 | 0.027 | 0.95 | 0.64 | 0.89 | 0.019 [0.014, 0.024] | 0.013 |
| 9B real | 1.345 | 0.008 | 0.001 | 0.017 | 0.99 | 0.73 | 0.88 | 0.026 [0.020, 0.032] | 0.012 |
| 9B rep | 1.356 | 0.013 | 0.003 | 0.022 | 0.95 | 0.75 | 0.82 | 0.028 [0.021, 0.035] | 0.017 |
| 9B auto | 1.327 | 0.003 | 0.005 | 0.000 | 1.00 | 0.96 | 0.81 | 0.044 [0.032, 0.056] | 0.028 |
| 9B hp | 1.403 | 0.015 | 0.062 | 0.008 | 1.00 | 1.26 | 0.53 | 0.069 [0.049, 0.090] | 0.145 |
| 27B real | 1.331 | 0.008 | 0.000 | 0.004 | 0.98 | 0.75 | 0.95 | 0.033 [0.026, 0.041] | 0.012 |
| 27B perm | 1.366 | 0.004 | 0.000 | 0.044 | 0.98 | 0.42 | 0.98 | 0.003 [0.001, 0.006] | 0.006 |
| gemma-3-4b | 1.382 | 0.022 | 0.002 | 0.039 | 0.89 | 0.56 | 0.83 | 0.014 [0.011, 0.018] | 0.012 |
| gpt-oss-20b | 1.473 | 0.097 | 0.002 | 0.056 | 0.40 | 0.26 | 1.05 | 0.007 [0.004, 0.010] | −0.005 |
| Ridge P4-CV | 1.326 | — | — | 0 | — | 1 | — | 0.048 [0.038, 0.059] | — |

Cohort marginals contribute 0.120 nats for every predictor; the real adapters reach 0.20–0.21 nats over uniform in total (ridge under its normal approximation 0.14).

**(i) Training on the cohort fixes the level.** For the Qwen adapters O + C + I is 0.003–0.015, against 0.11–0.31 for the prompted models on the same 1–5 scale in the IPIP-NEO block (main paper Section 3.11): a ≈ 1. The level error that dominates prompted reading disappears once the adapter has seen the cohort's answers. The exception is gpt-oss-20b (a = 0.40, compression 0.086), whose adapter did not move the base model's answer distribution.

**(ii) The evidence weight splits into an aggregate and a pairing part.** Perm adapters, which can learn only the person's domain-level trait, have β = 0.39–0.42 at every size. Real adapters reach 0.64–0.75. So about 0.40 of the ridge's person signal is the trait level and a further 0.24–0.35 is item pairing. The pairing part is causal by construction, since perm differs from real only in the pairing. In perm adapters the pairing information is zero (2B–9B) or 0.003 nats (27B, probably the base model's knowledge of item meaning).

**(iii) Scaling.** Over the four Qwen sizes (log₁₀ parameters):
- the structure deficit S falls from 0.024 to 0.004 (slope −0.019 per decade, r = −0.92);
- item pairing rises from 0.023 to 0.033 nats (+0.010 per decade, r = 0.84);
- b rises toward 1 (0.82 → 0.95, r = 0.93), so boldness B shrinks;
- β is flat (0.64–0.75).

With four points these are descriptive, not laws. Larger adapters extract more pairing information and are less noisy, but under the standard recipe none reaches the ridge's 0.048 nats.

**(iv) Data and recipe set a bias–variance regime.** The platform's own recipe (auto) reaches the ridge in error (1.327 against 1.326), with S ≈ 0, β = 0.96 and 0.044 nats of pairing, and adds 0.008 of information beyond the ridge. A stronger recipe (hp: r 64, 4 epochs) extracts the most pairing information (0.069 nats) but overfits: its train-to-test NLL gap is 0.145 against 0.012–0.028 for the other real-data adapters, b = 0.53, and boldness B = 0.062 makes it the worst Qwen adapter in MSE. That is the noisy-reader regime of the personal LoRA (main paper: β 1.12, b 0.20, two thirds of its excess error is B), reached here by capacity instead of by training on one person's data. Data per parameter decides the regime: one person gives noise; a cohort with a modest recipe gives a near-calibrated reader that under-weights the person relative to the reference; a cohort with a large recipe moves back toward noise.

**(v) Generalisation of the pairing advantage.** The real-minus-perm NLL gap is 0.018–0.021 nats on the 400 in-sample training people and 0.012–0.015 on test people. So 58 %, 70 %, 66 % and 72 % (2B, 4B, 9B, 27B) of the in-sample advantage generalises. On the platform's training curves the same gap is only 0.002–0.006 per token, diluted by template tokens. The curves' eval sets are a handful of rows, so their gaps are noise.

**(vi) Item texts carry part of the pairing.** Permuting the item texts (relabel) keeps the marginals (0.120 nats) and the level (a = 0.96). It lowers pairing information from 0.023 to 0.009 nats (ratio 0.41) and β from 0.73 to 0.38. About three fifths of what the 2B adapter learns about which answer goes with which item rests on the meaning of the item texts, not on the cohort's co-occurrences alone.

#### Weights

ΔW = (α / r)·B·A was computed exactly per module (singular values via QR of B and Aᵀ) for the 2B real adapter (identical by SHA-256 to the evaluated one), the 2B relabel adapter and the R3 adapter (Qwen3-4B-Base).

- **Shape.** Both 2B adapters use about 9 of 16 directions (median effective rank 8.9 and 8.8, top singular share 0.33). The MLP gate and up projections hold 75 % of the update energy. Energy is spread evenly over depth (33 / 33 / 34 % early / middle / late), with lower rank late (6.7 against 10.0 early).
- **R3 is different.** The R3 adapter is lower-rank (median 4.4, top share 0.58) and concentrated late (57 % of energy in the last third).
- **Real against relabel.** The two adapters saw identical answers with different texts. Their updates agree more with depth:
  - median Frobenius cosine 0.41 / 0.48 / 0.66 (early / middle / late), rising almost monotonically from 0.36–0.45 in layers 0–11 to 0.59–0.71 in layers 15–23;
  - output-subspace overlap 0.17 / 0.20 / 0.37, against a chance level of 0.003;
  - 41 % of the difference energy sits in the early third.

This fits a reading in which late layers carry what the two runs share (the answer distribution and level, identical by design) and early layers carry the text-dependent pairing that relabelling destroys.

#### Limits

- On the IPIP-4 test, first 400 people.
- The real-versus-relabel divergence is now set against a same-data, different-run baseline (below): for 4B and 9B the cosine between two runs on identical data is 0.887 and 0.946, so a cosine of 0.50 between real and relabel (2B) is far outside run-to-run noise.
- β uses the ridge as the signal, so information beyond the ridge (auto: 0.008) is not counted in β.
- Platform loss values mix template tokens and cannot be compared across tokenisers.
- Scaling rests on four sizes from one family.

#### Unit-level analysis (people, items, training rows, weights)

*IPIP-4, first 400 test people, both histories averaged (`lora_unit_t5.py`, `lora-unit-t5.json`; `lora_unit_train.py`, `lora-unit-train.json`; `lora_unit_fetch.py`).*

**All sixteen adapters, recovered.** The runs live in the three Adaption organisations under which they were trained; through those organisations' configured slots all sixteen checkpoints were re-downloaded and every adapter_model.safetensors matched its recorded SHA-256 (`lora_unit_fetch.py`; archives are zstd-compressed tar files). Frobenius cosines between updates ΔW = (α/r)BA were computed exactly for every pair on the same base model through r × r Gram products, ⟨B₁A₁, B₂A₂⟩ = tr((B₁ᵀB₂)(A₂A₁ᵀ)), which also covers adapters of different rank (`lora_weights_all.py`, `lora-weights-all.json`).

| Pair (same base model) | Cosine | Early third | Middle | Late |
|---|---:|---:|---:|---:|
| 4B real vs rep (same data, new run) | 0.887 | 0.838 | 0.897 | 0.931 |
| 4B real vs perm | 0.864 | 0.810 | 0.865 | 0.921 |
| 9B real vs rep | 0.946 | 0.912 | 0.955 | 0.971 |
| 9B real vs perm | 0.910 | 0.847 | 0.924 | 0.961 |
| 27B real vs perm | 0.822 | 0.720 | 0.848 | 0.886 |
| 2B real vs relabel (item texts permuted) | 0.499 | 0.406 | 0.462 | 0.636 |
| 9B standard recipe vs auto-9b or hp-9b | 0.038–0.041 | 0.005–0.021 | 0.034–0.040 | 0.063–0.077 |

Three findings. (1) *Pairing lives early.* Defining the pairing excess as cos(real, rep) minus the mean of the two perm cosines, it is 0.070 early, 0.030 middle and 0.009 late for 9B (0.019, 0.028, 0.007 for 4B): training on correctly paired answers moves the early and middle layers beyond run-to-run noise and leaves the late layers almost as in a shuffled run; the causal ablation below confirms that the early layers produce the person signal, but shows that they also carry the level repair. Item texts matter more than pairing: permuting them (relabel) halves the cosine, again mostly early. (2) *The update is mostly shared.* Real, perm and rep runs agree at 0.86–0.95; what a person's pairing adds is a perturbation of a few hundredths in cosine, consistent with the 0.02–0.03 nats of pairing information in the function. (3) *Across recipes, weights are not comparable.* The adapter trained with Adaption's automatic recipe (auto-9b), which matches the tuned ridge in function, and the over-sized hp-9b are almost orthogonal to every standard 9B update (cosine about 0.04) and to each other (0.057). These recipes differ in rank, initialisation seed and schedule, and LoRA updates from different random initialisations are expected to occupy different subspaces, so this says nothing about function; only comparisons within one recipe, against the same-recipe run-to-run baseline, are interpretable. Effective ranks fall with model size (median 9.1, 8.3, 5.9 and 6.6 for 2B, 4B, 9B and 27B standard real runs) and the update norm grows (2.0, 2.8, 4.1, 5.8); hp-9b's norm is 13.0.

**People.** Per-person pairing information is spread, not concentrated in a few people: 53–70 % of people have a positive real-minus-shuffled gain, and the top tenth of people hold 35–45 % of the positive gain (Gini 0.60–0.70) for every adapter. No single person matters: dropping the most influential person moves β by at most 0.69–0.97 jackknife standard errors, b by 0.24–0.71 and the mean pairing information by 0.16–0.27 (jackknife SE of β 0.016–0.033 at n = 400). Per-person gains are strongly correlated across the model ladder (2B, 4B, 9B, 27B, auto-9B: r = 0.72–0.82) and with the tuned ridge (0.61–0.79), but the same adapter's per-person gain under one history hardly predicts it under the other (split-history r = −0.07 to 0.14). The cross-model agreement is therefore a property of the data unit (the person's target answers and the shared shuffle draws), not of people that a given adapter has learned: at this n no adapter-specific set of "known" people is detectable. The real-minus-perm advantage per person is likewise shared across sizes (r = 0.62–0.81), is positive for 54–59 % of people and is unrelated to how atypical, extreme or variable the person's history is (|r| ≤ 0.07); it rises with the spread of the person's own target answers (r = 0.20–0.24).

**Items.** Item pairing information ranges 0.009–0.050 nats for the standard Qwen adapters and peaks on the same item (CSN4) for 2B, 9B, hp-9B and auto-9B. Item calibration slopes of the two-history average are above one (1.14–1.81 for 9B; 1.28–1.78 for 27B) although the pooled single-history slopes are 0.82–0.95: averaging two histories removes noise and exposes under-reaction, the same signature as the model ensembles of Section 3.11. The over-sized recipe (hp-9B) stays bold item by item (0.54–1.27).

**Training rows.** The training file (40,000 rows = 2,000 people × 2 histories × 10 targets; SHA-256 prefix 5109315f, as recorded) has answer shares 0.139/0.193/0.227/0.268/0.173 (entropy 1.584 nats) and item means 2.51–4.02 (between-item SD 0.489). A linear reader can learn little from the rows: the in-sample R² of a target on the 20 history answers is 0.065–0.186 by item (highest for CSN4). The adapters learned the training level almost exactly: across the ten items, the slope of an adapter's test mean on the training mean is 0.95–1.05 and the RMS residual 0.017–0.065 for every Qwen adapter, real or perm (3–13 % of the between-item SD), against 0.115 for gemma-3-4b and 0.318 (slope 0.39) for gpt-oss-20b, the one adapter that compresses the level. What an adapter learns about pairing follows what the rows offer: across items, learnable R² correlates with the adapter's item pairing information at r = 0.40–0.84 for the nine real-data Qwen adapters, and at −0.19 for the relabel adapter, whose item texts no longer match the answers.


#### Causal layer ablation (2B real adapter)

The weight cosines above locate where the real and shuffled runs differ, but they cannot say which layers produce the forecasts. We therefore merged the 2B real adapter's update into the public base model (Qwen3.5-2B) only in selected layers and scored the first 80 IPIP-4 test people with their real histories (prompt, chat rendering and digit scoring of the T5 protocol; the all-layer run reproduces the original T5 probabilities with correlation 0.997 on 8 people; `lora_ablation_run.py`, `lora_ablation_analyse.py`, `lora-ablation-2b-real.json`). Person signal is the pooled correlation ρ of the forecasts' within-item deviations with the answers'; level is the squared item-mean error.

| Configuration | ρ | Level error | b | Share of the full adapter's person-signal gain | Share of its level repair |
|---|---:|---:|---:|---:|---:|
| Base model, no LoRA | 0.136 | 0.299 | 0.42 | — | — |
| LoRA in layers 0–7 only | 0.246 | 0.004 | 1.14 | 0.81 [0.48, 1.02] | 1.03 [0.97, 1.08] |
| LoRA in layers 16–23 only | 0.140 | 0.187 | 0.56 | 0.03 [−0.15, 0.14] | 0.39 [0.26, 0.53] |
| LoRA in all layers | 0.270 | 0.012 | 0.86 | 1 | 1 |

Paired person-cluster bootstrap (2,000 resamples). The early third alone raises the person signal by 0.106 [0.030, 0.169], four fifths of the full adapter's 0.131 [0.048, 0.197], and repairs the whole level; the late third alone adds no person signal (0.003 [−0.012, 0.016]) and repairs two fifths of the level.

**Controls: what the early layers carry, and when.** The same ablation on the 2B adapter trained on within-key shuffled answers (perm), which keeps every person's trait levels but breaks the pairing of answers with items, gives nearly the same picture: early layers alone raise the person signal by 0.068 [0.001, 0.122], 71 % of that adapter's full gain (0.097), and repair the whole level. The early-layer signal is therefore mostly a reading of trait level from the history, which the shuffled run learns as well; the part specific to pairing is the small difference between the real and the shuffled adapter (ρ 0.270 against 0.239 with all layers). On the adapter trained with permuted item texts (relabel), neither third alone does anything (early +0.006 [−0.031, 0.038], late +0.001 [−0.013, 0.013]) although the full update works (+0.120 [0.061, 0.159]): with the item texts scrambled, the update is not localised. Where a LoRA update does its work depends on the training data, which is the causal counterpart of the weight finding that real and relabel diverge most in the early layers. The reading suggested by the weights, that late layers carry the shared level update, is not supported: in the real and shuffled adapters the early layers carry both. Base-model run shared across the three adapters; all with N = 80 (`lora-ablation-2b-real.json`, `lora-ablation-2b-perm.json`, `lora-ablation-2b-relabel.json`).

### E.9 The personal LoRA, person by person

*Data: IPIP-4 per person; other corpora from saved aggregates only. Scripts `plora_math_person.py`, `plora_math_noise.py`, `plora_math_r2.py`, `plora_math_corpora.py`; outputs `plora-math-*.json`.*

#### Model

A personal adapter (Qwen3-0.6B, rank 4, 35 steps on one person's history; Appendix A) is read with the conservative-noisy reader of Section 3.11, with noise that depends on the person:

D_F(p, j) = β · D_R(p, j) + η(p, j),  Var η(p, ·) = σ²(x_p),

where D_R is the tuned ridge's deviation (the reference signal) and x_p are properties of the person's history: extremity (share of 1 or 5), acquiescence (mean answer), within-person SD, inconsistency (SD of keyed answers within a domain) and atypicality (root mean squared z-distance of the keyed history from the training mean). The calibration slope is then b = β C_YR / (β² V_R + V_η), and a person's excess error over the ridge splits exactly, by telescoping, into level [MSE_F − MSE_{μY+D_F}], boldness [MSE_{μY+D_F} − MSE_{μY+b·D_F}] and structure [MSE_{μY+b·D_F} − MSE_ridge]. Averaged over people, the first two parts equal the ledger terms O + C + I and B.

#### Results (IPIP-4, 1,600 test people, two histories)

**The adapter is noisy, not conservative.** β = 1.30 (EXT+AGR history) and 0.94 (EST+OPN); 79 % and 77 % of the variance of its person deviations is noise η. The reader formula reproduces the observed calibration slope: 0.14 against 0.137, and 0.24 against 0.254.

**Where the error comes from, person by person.** Mean excess over the ridge is 0.665 and 0.478, of which boldness is 0.499 and 0.264, level 0.120 and 0.129, and structure 0.045 and 0.085. Averaged over the histories, boldness is 67 %, level 22 % and structure 11 % of the excess. The adapter is worse than the ridge for 79 % and 73 % of people.

**Which data make the adapter noisy.** Noise grows with how unusual a person's history is. Per SD of atypicality, the per-person noise variance rises by +0.33 [+0.30, +0.36] and +0.15 [+0.12, +0.18], against a mean of 0.53 and 0.36. The five properties explain 49 % and 27 % of its variation across people. From the least to the most atypical fifth of people, noise variance rises 5.5-fold (0.18 to 1.01) and 3.3-fold (0.18 to 0.58), while the ridge's signal variance rises 3.5-fold and 4.4-fold.

The adapter's own spread across items follows atypicality more closely than the ridge's does (correlation 0.76 against 0.47 for the first history; 0.56 against 0.55 for the second). In short, the adapter moves its forecasts in proportion to how unusual the history looks, whether or not the target is predictable from it. Accordingly, the boldness part of a person's error rises with atypicality (+0.45 [+0.37, +0.52] and +0.15 [+0.09, +0.20] per SD) and falls with how predictable the person's target is for the ridge (−0.51 [−0.57, −0.44] and −0.27 [−0.31, −0.24]). Other properties have smaller or inconsistent effects: within-person SD is positive in both histories, while extremity and inconsistency are negative or null, conditional on the rest.

**Information view.** Replacing the real history by within-key shuffles costs the adapter 0.020 and 0.051 in squared error, against 0.087 and 0.148 for the ridge. The adapter thus extracts 23–35 % of the pairing information the ridge extracts. In the R2 rerun, an adapter trained on a shuffled history has almost the same noise share (0.85 and 0.80) as the one trained on the real history (0.81 and 0.78), and a somewhat lower β (0.84 and 0.69 against 1.08 and 0.82). The noise is therefore produced by the training recipe, not by the person's real item–answer pairings. The pooled (global) adapter carries the level error: 0.097 per item, against 0.002–0.004 for the ridge.

#### Across corpora and base models (aggregates only)

Thirteen saved runs (IPIP, 100NP, Twin BFI, HEXACO and retests; Qwen3-0.6B, Qwen2.5, SmolLM2-135M) allow one comparison per run:

- *memorisation depth* dCE: the fall of the personal training cross-entropy, in nats per answer;
- *noise cost*: (MSE_personal − MSE_pooled) / MSE_pooled.

Across runs, noise cost ≈ 0.26 · dCE (correlation 0.72, n = 13). In every corpus with both base models, Qwen3-0.6B memorised more than SmolLM2-135M and paid more: dCE 0.62–0.92 against 0.41–0.62, noise cost 0.18–0.27 against 0.03–0.12, 4 of 4 corpora.

The adapters lower their training loss by 0.41–0.96 nats per answer, whereas a tuned linear reader extracts only 0.05–0.39 nats per answer from the same histories (Gaussian approximation 0.5 ln(MSE_pooled / MSE_ridge)). The median ratio is 8.1. Most of what a personal adapter learns is the idiosyncrasy of the person's own answers, which does not carry to new items. That idiosyncrasy appears as noise η, and η is largest for atypical histories.

Item count per history (17.5–32), scale and cohort size (188–2,000) do not order the noise cost; with four corpora no law in them can be identified. The law found is in the training dynamics (dCE), not in the size of the data.

#### Limits

- Per-person forecasts exist only for IPIP-4. Other corpora enter only through means, so their β and b cannot be computed.
- The ridge is the reference signal. Where the adapter knows something the ridge does not, β is understated and the noise overstated.
- The structure part of the per-person decomposition contains the ridge's own gain; its strong dependence on ridge predictability is partly mechanical.
- The "linear information" is a Gaussian approximation from squared errors, not an entropy estimate and not an upper bound.
- Thirteen runs share recipes and partly data; the correlation of 0.72 is descriptive.

#### Unit-level analysis (people and items)

*IPIP-4, 1,600 test people (`lora_unit_personal.py`, `lora-unit-personal.json`).*

**No single person drives the parameters.** Leave-one-person-out jackknife: β = 1.303 ± 0.035 and b = 0.137 ± 0.018 for the EXT+AGR history, β = 0.938 ± 0.025 and b = 0.254 ± 0.020 for EST+OPN; the most influential person shifts β, b or the error by at most 0.15–0.25 standard errors. The ridge's calibration slopes are 0.87 and 0.97 on the same people.

**Item by item the adapter is noisy everywhere.** Item calibration slopes are −0.00 to 0.26 (EXT+AGR) and 0.11 to 0.48 (EST+OPN), all far below the ridge's; item evidence weights β_j range 0.36–2.18 and 0.26–1.17, so over-reaction is item-specific while the noise is general. Boldness is 38–101 % of each item's excess error over the ridge (EXT+AGR) and 30–75 % (EST+OPN).

**The same people do not consistently defeat it.** A person's excess error over the ridge under one history correlates only r = 0.21 with the same person's excess under the other history, while 62 % of people are worse than the ridge under both: the adapter's failures are mostly history-specific noise around a general deficit, consistent with the recipe, not the person's data, producing the noise (Results above).

**Other saved forecasts.** The r7 forecasts (`work/r7/r7-ipip4.npy`) contain only the cohort rivals and text rules for five target domains, no LoRA; the R2 forecast files referenced in HANDOFF (`work/r2-local`) are not present on this machine, so the cross-model per-person comparison of R2 cannot be repeated here.

### E.10 Published digital twins (Twin-2K-500)

**Setting.** The released twins answer the 40 purchase decisions of wave 4 with hard yes/no answers; the reference is the same person's earlier answer to the same offer (the retest), a noisy measurement of the person. On the 16,387 records of 447 people that have every released specification and an earlier answer (419 offers with at least 30 people), we apply the ledger and reader model of Section 3.11 with offers as items (`twin_ledger.py`, `twin-ledger.json`).

**Results.** The retest is the reference by construction (β = 1), but it is itself a noisy measurement of the person, not a calibrated reader (b = 0.54, error 0.166). The thirteen released specifications reproduce the level of each offer reasonably, several of them more than fully (population slope a = 0.51–1.35 across the persona specifications, 0.19 for the fine-tuned GPT-4.1-mini), but carry almost no person information relative to the retest: β = 0.01–0.07 and calibration slopes b = −0.00 to 0.11. Because the answers are hard, the person part is almost all boldness: B is 26–61 % (median 40 %) of each twin's excess error over the retest and the level terms 22–43 % (median 31 %). The best twin (JSON persona, GPT-4.1; error 0.289) adds 0.0001 per offer beyond the person's earlier answer.

**Reading.** A hard answer is a forecast with maximal spread, so a twin that knows little about the person is necessarily bold: b ≈ ρ · sd(Y) / sd(F), with ρ ≈ 0.05. Shrinking each twin answer toward the offer's mean, or releasing probabilities, would remove B without any new information; what is left is the level of the offer (O + C + I) and a structure deficit that only the person's own data close. This is the arithmetic behind Section 3.2: twins know the offer, not the person.

### E.11 Every item and every person: unit-level analysis of the survey blocks and the twins

*Note.* In this section a denotes the forward level slope as first defined (least squares with intercept over item-options). Its stability under removal of items is unaffected by the correction in the preface, but, like any forward slope, it measures how much information the models carry about item levels, not a bias; β < 1 likewise does not by itself indicate under-reaction. Every statistic below was computed unit by unit; the per-unit tables (27,063 person-by-specification and 6,160 offer-by-specification rows for Twin-2K-500; item-by-model and about 500,000 person-by-item-by-model rows for the survey blocks; `unit_tables_local.py`) are kept with the restricted data and not published, because GSS and ANES rows are individual survey responses; they are available for verification on request under the data providers' terms.

*Scripts `unit_blocks.py`, `unit_twin.py`; outputs `unit-blocks-<block>.json`, `unit-blocks-summary.json`, `unit-twin.json`. Per-person and per-item rows stay local; only aggregates are reported. Notation as in Section 3.11 and Appendix E.0.*

#### Items

Per item, the level error Σ_k(μ_F − μ_Y)², a per-item population slope (over the item's options) and two item properties were computed for every model in nine blocks (six GSS, three ANES including v3.55, and IPIP-NEO; 143 items).

**No single item drives the block-level parameters.** Dropping any one item changed a model's block-level a by at most 0.05–0.16 (block medians 0.03–0.12), and no deletion pushed any model's a to 1 or above in any block. (A jackknife influence expressed in jackknife standard errors is bounded near one by construction, so we report the raw ranges.)

**Compression is item-specific, not explained by simple item properties.** Within blocks the rank correlation between an item's median per-item slope and its polarisation (share of the modal option) ranged from −0.60 to +0.67 and changed sign between blocks; pooled over 66 opinion items with three or more options (block-centred), it was 0.07, and with the partisan gap (total variation between Democrats' and Republicans' answers) −0.25. Which items a model compresses is not predicted by how lopsided or how partisan they are, consistent with the large item-specific term I of the ledger and with the failure of a calibration curve across items (Section 3.10).

#### People

The pooled boldness B and structure deficit S split exactly into per-person contributions (B_p = Σ_j[(D_F − D_Y)² − (b D_F − D_Y)²]/n_j, and similarly for S against the reference).

| Block | Top 10 % share of positive B (median model) | Spearman of S with ideology extremity | with party strength | with education |
|---|---:|---:|---:|---:|
| GSS v3.33 | 0.47 | 0.05 | 0.08 | −0.00 |
| GSS v3.44 | 0.51 | 0.09 | 0.07 | 0.03 |
| GSS v3.46 | 0.61 | −0.06 | −0.04 | −0.02 |
| GSS v3.51 | 0.48 | 0.21 | 0.14 | 0.04 |
| GSS v3.52 | 0.52 | 0.07 | 0.02 | 0.09 |
| ANES v3.41 | 0.52 | 0.05 | 0.04 | 0.00 |
| ANES v3.55 | 0.47 | 0.24 | 0.16 | −0.10 |
| IPIP-NEO | 0.48 | history atypicality 0.31 | history extremity 0.18 | — |

(ANES v3.53: 0.45; it has no reference, so no S.)

**Boldness is concentrated but not predictable from the persona.** In every block the top tenth of people carried 45–61 % of the positive boldness contributions, but B_p was unrelated to party strength, ideology extremity, age or education (median |ρ| ≤ 0.15; the largest, education, −0.10 to −0.15 in the five GSS blocks). The noise of the language-model reader falls on people the persona does not mark out.

**The structure deficit falls on people far from the mean.** S_p rose with ideology extremity and party strength in the blocks with the most partisan items (v3.51: 0.21 and 0.14; v3.55: 0.24 and 0.16) and with the atypicality of the personality history (0.31). This is what the reader model predicts: under-reaction with weight β < 1 costs about (1 − β)² D_R² per person, largest where the true deviation D_R is largest.

#### Twin-2K-500: offers, products, people

**Products.** The level error of a twin specification averaged 0.09–0.27 in buy share per product. Its direction depends on the specification: the share of products a twin over-buys ranged from 0.10 to 1.00, and its rank correlation with price from −0.73 to +0.53 and with the human buy share from −0.94 (the fine-tuned GPT-4.1-mini, which flattens offers: a = 0.19) to +0.64. There is no common product-level law across specifications; the level error is a property of each specification.

**People.** Per-person error correlated across the 13 specifications with median 0.31 (range −0.20 to 0.85): some people are hard for every twin, but most of a twin's person error is its own. The twins erred more on people whose own answers were less consistent between waves (ρ of per-person error with retest agreement −0.01 to −0.40; mean retest agreement 0.83, SD 0.11). Boldness was diffuse (top tenth of people 24 % of positive B). The per-person structure deficit S_p rose strongly with retest consistency (ρ = 0.68–0.69), but this is mechanical: S is measured against the person's own earlier answer, which predicts consistent people well.

**Stability.** Grouped jackknife over people (20 groups) and leave-one-product-out over the 40 products: standard errors of a at most 0.027 and 0.067, of b and β at most 0.02; deleting any product moved a by at most 0.06, b by 0.013 and β by 0.007. The twins' near-zero evidence weights (β = 0.01–0.07) are not an artefact of a few products or people.

#### Limits

Per-item slopes rest on three to seven options per item; topic was not coded, so "which topics are compressed" is not answered. Persona properties are the few coded attributes; ideology and party are the persona's own inputs, so their relation to S partly reflects how much signal the persona carries.

#### Twin-2K-500, product by product

Every one of the 40 products, pooled over its price offers (no person-level data; `twin_per_product.py`, `twin-per-product.json`). The best released twin (JSON persona, GPT-4.1) tracks the products' purchase shares closely (correlation 0.90 across products) but under-buys most of them (it over-buys 8 of 40; mean absolute error 0.075); the retest column, from the 447 people with an earlier answer, shows how much a share moves between waves.

| Product | Records | Human buy share | Best twin | Median of 13 specs | Retest |
|---|---:|---:|---:|---:|---:|
| Goya Cooked Ham 16 oz | 2058 | 0.13 | 0.06 | 0.09 | 0.13 |
| Bud Light Beer, 24 Pack, 12 fl oz Aluminum Cans, 4.2% ABV, D | 2058 | 0.18 | 0.06 | 0.31 | 0.19 |
| Horizon Organic Shelf-Stable Whole Milk Boxes, 8 oz., 12 Pac | 2058 | 0.23 | 0.17 | 0.28 | 0.21 |
| Stella Artois Lager, 12 Pack, 11.2 fl oz Glass Bottles, 5% A | 2058 | 0.28 | 0.11 | 0.22 | 0.28 |
| OZARKA Brand 100% Natural Spring Water, 16.9-ounce plastic b | 2058 | 0.29 | 0.21 | 0.35 | 0.28 |
| Kool Aid Jammers Variety Pack with Tropical Punch, Grape & C | 2058 | 0.31 | 0.25 | 0.35 | 0.30 |
| Coca-Cola Zero Sugar Soda Pop, 16.9 fl oz, 6 Pack Cans | 2058 | 0.31 | 0.30 | 0.52 | 0.30 |
| Coca-Cola Soda Pop, 12 fl oz, 12 Pack Cans | 2058 | 0.33 | 0.29 | 0.41 | 0.32 |
| Maruchan Ramen Noodle Chicken Flavor Soup, 3 Oz, 12 Count Sh | 2058 | 0.33 | 0.33 | 0.40 | 0.33 |
| HARIBO Goldbears Original Gummy Bears, 28.8oz Stand Up Bag | 2058 | 0.34 | 0.32 | 0.45 | 0.31 |
| Capri Sun Variety Pack with Fruit Punch, Strawberry Kiwi & P | 2058 | 0.34 | 0.30 | 0.39 | 0.34 |
| Purina Dog Chow Complete, Dry Dog Food for Adult Dogs High P | 2058 | 0.35 | 0.13 | 0.37 | 0.35 |
| Folgers Classic Roast Ground Coffee, Medium Roast, 40.3-Ounc | 2058 | 0.36 | 0.34 | 0.56 | 0.35 |
| Hershey's Milk Chocolate Candy, Bars 1.55 oz, 6 Count | 2058 | 0.38 | 0.34 | 0.41 | 0.38 |
| Lay's Classic Potato Snack Chips, Party Size, 13 oz Bag | 2058 | 0.39 | 0.38 | 0.48 | 0.38 |
| Oscar Mayer Chopped Ham & Water product Deli Lunch Meat, 16  | 2058 | 0.40 | 0.37 | 0.55 | 0.37 |
| Doritos Nacho Cheese Tortilla Snack Chips, Party Size, 14.5  | 2058 | 0.41 | 0.38 | 0.48 | 0.40 |
| Bounty Select-a-Size Paper Towels, 12 Double Rolls, White | 2058 | 0.41 | 0.24 | 0.39 | 0.39 |
| Great Value All Natural Chicken Wing Sections, 4 lb (Frozen) | 2058 | 0.42 | 0.32 | 0.56 | 0.41 |
| Little Debbie Zebra Cakes, 13 oz | 2058 | 0.42 | 0.63 | 0.62 | 0.41 |
| Pop-Ice Assorted Fruit Freezer Ice Pops, Gluten-Free Snack,  | 2058 | 0.43 | 0.42 | 0.58 | 0.42 |
| Oscar Mayer Fully Cooked Original Bacon, 2.52 oz Box | 2058 | 0.44 | 0.37 | 0.43 | 0.43 |
| Purina Fancy Feast Chicken Feast Classic Grain Free Wet Cat  | 2058 | 0.44 | 0.38 | 0.61 | 0.45 |
| Duracell Coppertop AA Battery, Long Lasting Double A Batteri | 2058 | 0.46 | 0.30 | 0.57 | 0.44 |
| Cinnamon Toast Crunch Breakfast Cereal, Crispy Cinnamon Cere | 2058 | 0.47 | 0.50 | 0.65 | 0.46 |
| Chobani Non-Fat Greek Yogurt, Vanilla Blended 32 oz, Plastic | 2058 | 0.48 | 0.43 | 0.58 | 0.47 |
| Oscar Mayer Classic Uncured Beef Franks Hot Dogs, 10 ct Pack | 2058 | 0.49 | 0.46 | 0.61 | 0.47 |
| Tylenol Extra Strength Caplets with 500 mg Acetaminophen, 10 | 2058 | 0.49 | 0.48 | 0.79 | 0.48 |
| Haagen Dazs Coffee Ice Cream, Gluten Free, Kosher, 14.0 oz | 2058 | 0.50 | 0.51 | 0.59 | 0.49 |
| Little Debbie Oatmeal Creme Pies, 12 ct, 16.2 oz | 2058 | 0.51 | 0.72 | 0.73 | 0.50 |
| John Soules Foods Chicken Breast Fajita Strips, Refrigerated | 2058 | 0.51 | 0.44 | 0.68 | 0.50 |
| Great Value Milk Whole Vitamin D Gallon | 2058 | 0.53 | 0.70 | 0.82 | 0.51 |
| Land O Lakes Salted Stick Butter, 16 oz, 4 Sticks | 2058 | 0.54 | 0.49 | 0.68 | 0.52 |
| Fresh Raspberries, 12 oz Container | 2058 | 0.56 | 0.53 | 0.55 | 0.55 |
| Equate Value Size Honey Lemon Cough Drops with Menthol, 160  | 2058 | 0.56 | 0.65 | 0.83 | 0.55 |
| Smart Ones Three Cheese Ziti Marinara Frozen Meal, 9 Oz Box | 2058 | 0.59 | 0.71 | 0.75 | 0.56 |
| Purex Liquid Laundry Detergent Plus OXI, Stain Defense Techn | 2058 | 0.64 | 0.54 | 0.73 | 0.63 |
| Angel Soft Toilet Paper, 9 Mega Rolls, Soft and Strong Toile | 2058 | 0.72 | 0.69 | 0.88 | 0.71 |
| Eggland's Best Classic Extra Large White Eggs, 12 count | 2058 | 0.82 | 0.77 | 0.87 | 0.80 |
| ARM & HAMMER Pure Baking Soda, For Baking, Cleaning & Deodor | 2058 | 0.84 | 0.96 | 0.98 | 0.82 |

**Table E11.** Purchase share by product, sorted by the human share. Records: all 2,058 people for the best twin; the retest column uses the 447 people with an earlier answer to the offer.

### E.12 Convergence of errors and of person readings

**Errors by scale.** Residual item-option level errors (each model's linear fit on the observed shares removed); mean pairwise correlation within the larger model of each family (Qwen3.5-397B, GLM-5.2, Qwen-SEA-LION-397B, Gemma-4-31B), within the smaller (Qwen3.8-27B, GLM-5.3-Flash, Nemotron-SEA-LION-120B, Gemma-4-26B), and across (`platonic_errors.py`, `platonic-errors.json`):

| Block | Larger | Smaller | Across |
|---|---:|---:|---:|
| GSS v3.58, English | 0.53 | 0.61 | 0.53 |
| GSS v3.58, Spanish | 0.59 | 0.68 | 0.54 |
| GSS v3.56 | 0.47 | 0.52 | 0.39 |
| ANES v3.55 | 0.79 | 0.48 | 0.65 |

**Orthogonal Procrustes.** For centred matrices X (model) and Y (target) with people as rows and item-options as columns, the orthogonal R minimising ‖X R − Y‖_F is U Vᵀ from the singular value decomposition XᵀY = U Σ Vᵀ [@schonemann1966procrustes]. Because a rotation can fit noise in 69 dimensions, R was estimated on a random half of the people and agreement (correlation of the vectorised X R and Y) measured on the other half, 50 splits; a block-diagonal variant rotates only within each item's options. Results for ANES v3.55 are in Part I, Table 3; per model (identity, block rotation, full rotation): Qwen3.5-397B 0.248, 0.291, 0.296; DeepSeek-V4-Flash 0.254, 0.278, 0.285; GLM-5.2 0.275, 0.290, 0.304; Gemma-4-31B 0.256, 0.289, 0.304; Qwen3.8-27B 0.184, 0.263, 0.281; GLM-5.3-Flash 0.253, 0.276, 0.293; Gemma-4-26B 0.240, 0.270, 0.281; Nemotron-SEA-LION-120B 0.227, 0.260, 0.271; Qwen-SEA-LION-397B 0.251, 0.291, 0.299. The full-cohort regression: 0.327 as given, 0.311 rotated (rotation overfits slightly), so the rotation gains of the models are not an artefact of extra freedom alone. GSS v3.58 English–Spanish agreement of the same model (three jointly answered items, 524 people): 0.42–0.91 as given, 0.46–0.92 rotated (`procrustes-persons-v358.json`).
