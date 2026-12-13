## Appendix E A mathematical account of every line of work (post hoc)

All results in this appendix were derived after the data were opened and are exploratory. Each subsection states a model or an identity, the prediction it makes, and the check on our own numbers. The notation follows Section 3.11 of the main paper: for a forecast F and answers Y, the error ledger MSE = O + C + I + B + S + L_R (offset, compression, item-specific level, boldness, structure deficit, error left by the reference); a is the population slope, β the weight on the individual evidence relative to the reference, b the calibration slope.

### E.1 The exchange rate has a closed form

**Model.** A regression trained on N people has the learning curve MSE(N) = L + κ/N (the classical O(1/N) excess risk). A predictor with error M is then worth N\* = κ / (M − L) people. Combined with the ledger, a repair that removes the terms T ⊂ {O, C, I, B} raises the exchange rate to N\*_T = κ / (M − ΣT − L); the level repair (T = {O, C, I}) is the ceiling that a pilot survey approaches as it grows.

**Check (IPIP-NEO, `nstar_law.py`, `nstar-law-ipipneo.json`).** Fitted on the ridge curve for N = 20–400: L = 0.832, κ = 8.67, largest residual 0.017. The law reproduces the interpolated N\* of the uncorrected models (for example 38 against 41 for GLM-5.2, 40 against 42 for the ensemble). The ledger, computed on the test people, predicts the ceiling after a level repair; a pilot of 50 people drawn from the separate calibration pool reaches it: GLM-5.2 84 predicted against 84 observed, Gemma-4-31B 105 against 108, the ensemble 88 against 88, Qwen3.8-27B 22 against 22, Nemotron 23 against 23, DeepSeek 36 against 37; the largest gap is Qwen-SEA-LION, 61 against 55. The exchange rate is therefore not a free parameter: it is fixed by κ and by the part of the model's error that a repair cannot remove.

**Consequence for tasks (Section 3.7).** For a population margin the person terms B and S do not enter the error, so N\* for margins is governed by O + C + I alone and is large after a level repair; for individuals it is bounded by S. This is the task dependence of N\* that the sealed tests H60–H66 found.

### E.2 Survey estimators: two exact laws

**Gap cancellation.** A per-item level offset estimated from n labelled people is the same for Democrats and Republicans, so it cancels exactly in the Democrat-minus-Republican gap. The level-corrected gap equals the model's own gap; its error e_m is a pure structure bias and does not shrink with n. The classical gap estimator, whose target is the mean of the other 800 − n people, has error k·√(1/n + 1/(800 − n)) (finite-population law). Hence the crossover sample size n× solves k·√(1/n + 1/(800 − n)) = e_m.

**Check (`survey_laws.py`, `survey-laws-*.json`).** With k fitted at n = 50 only, the law predicts the classical error at n = 100 and 200 within 2.2 % (median 1.3 % and 0.9 %) across 30 model-blocks of v3.51–v3.53, and the predicted crossover falls in the observed interval (≤ 100, 100–200, > 200) for 26 of 30; the four misses lie within six people of a boundary or at 210 against 100–200. The level-corrected gap error is indeed flat (for example 9.96, 9.99, 10.06 points at n = 50, 100, 200 for Qwen3.5-397B in v3.52).

**PPI++ effective sample size.** For a population mean with many unlabelled people and the optimal power-tuning weight, the variance falls by the factor 1 − ρ², ρ the correlation of answer and forecast across people, so n_eff / n = 1/(1 − ρ²). Computed from the sealed forecasts per item and option, this predicts the reported n_eff / n (1.01–1.10) with correlation 0.91 and mean absolute difference 0.01. Because the models' person-level correlations are small (ρ² below 0.1 for most item-options), power tuning can add only 5–10 % to n for margins, which is what Section 3.8 found. Prediction-powered inference does not use the model's structure for subgroup contrasts; the level correction does, which is why it wins for the gap at small n and loses its edge exactly where the finite-population law says.

### E.3 Structure priors: a geometry

**Model.** Write the off-diagonal correlations of a block as vectors: ρ (the cohort) and R (the elicited prior). A prior attenuated by κ\* = ⟨R, ρ⟩ / ⟨R, R⟩, as our methods choose κ by cross-validation, leaves squared error |ρ|²(1 − cos²θ), θ the uncentred angle between R and ρ; the zero target that a ridge shrinks toward leaves |ρ|². So cos²θ is the share of the cohort's correlation structure the prior knows in advance. Against a sample of N people, whose correlations have variance about (1 − ρ²)²/N, the attenuated prior helps while N < N_b = Σ(1 − ρ²)² / (|ρ|²(1 − cos²θ)).

**Check (`prior_geometry.py`, `prior-geometry-*.json`).** For the IPIP item prior cos²θ = 0.88 (κ\* = 0.70, sign agreement 84 %), N_b ≈ 210; the prior beat the tuned ridge at N = 10–100 in 90–100 % of subsamples and lost at N = 200 (H26 and H27 confirmed at N = 50). For GSS v3.34 the prior knew the structure within the history block (cos²θ = 0.80) and within the target block (0.90), but not the block that predicts a target from a history: cos²θ = 0.06 and sign agreement 47 %, no better than chance. There N_b ≈ 28 for the prior against 26 for the zero target, so the prior added nothing a ridge does not already do, and H30 failed at every N. The geometry separates the two results of Section 5 with one number.

### E.4 Group stereotypes: the caricature ratio is the evidence weight

Swapping one attribute of a persona changes the forecast by β times the true group difference in the reader model of Section 3.11. The registered caricature ratio R (H37: group-swap effect of the model over the observed difference, 144 cells, four models) is therefore an estimate of β for one attribute at a time. It was R = 0.72 [0.67, 0.76], refuting caricature; the evidence weights estimated in Section 3.11 from whole personas on other data have median 0.65 (0.58–0.89 by block). Two independent designs agree that text models damp group evidence by about a third.

### E.5 Telling the model the level

If the prompt states a cohort's item average π, a reader with population weight a reports about u + a(π − u) for the mid-scale u and keeps a level error of order (1 − a)|π − u| plus its item-specific error. With a ≈ 0.6 the stated averages cannot be reproduced, which is the direction of H19 (refuted: all four models were less accurate than the printed averages). The level has to be applied to the output, not described in the input.

### E.6 Apparent personalisation from structure alone (E1)

For a linear reader f(x_H) = Σ_TH Σ_HH⁻¹ x_H (centred data) and a shuffled history x′ with the same covariance but independent of the target, the real history gives error tr Σ_TT − tr(Σ_TH Σ_HH⁻¹ Σ_HT) and the shuffled one tr Σ_TT + tr(Σ_TH Σ_HH⁻¹ Σ_HT), so the pairing gain is 2 tr(Σ_TH Σ_HH⁻¹ Σ_HT) ≥ 0, strictly positive whenever history and target covary. Our within-key shuffles keep part of the person (answers move only among items of the same domain and key), so the gain they measure is the item-specific part of the same quantity, but the conclusion is unchanged. A reader that knows only population structure therefore shows a positive pairing contrast; the contrast is evidence of structure, not of knowledge about the individual. This is what the synthetic five-factor control (E1) showed by simulation, and it is why Appendix A reports pairing gains next to ordinary error.

### E.7 Images: pixels, ratings and the information chain

*Tree node: person group nodes (religion, race, nativity, politics) and the leaf, read through a second output channel. Every number below comes from `img_math_pixels.py`, `img_math_ratings.py` and `img_math_chain.py` (`img-math-pixels.json`, `img-math-ratings.json`, `img-math-chain.json`). Nothing here was registered.*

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

**Limits.** The analyses are post hoc, on 220 controlled and 60 + 60 v3.35 images. Groups are small: 20 base persons; 13 Muslim women images; 40 and 20 profiles in v3.35. Benchmarks are external and measure related but different constructs: obesity rather than rated overweight, and head-covering wear rather than any Muslim marker. Body size is the least reliable rating (ICC 0.33). The pixel statistics are deliberately interpretable, not exhaustive; a learned image embedding could find more structure, but none was available locally and none was downloaded. The images were generated through consumer interfaces whose settings we could not control.


---
title: "Mathematical anatomy of the cohort-trained LoRA adapters (T5 series), post hoc"
status: draft for the main paper / Appendix A; post hoc on the opened IPIP-4 test; no IPIP-5 target read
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

**(iv) Data and recipe set a bias–variance regime.** The platform's own recipe (auto) reaches the ridge in error (1.327 against 1.326), with S ≈ 0, β = 0.96 and 0.044 nats of pairing, and adds 0.008 of information beyond the ridge. A stronger recipe (hp: r 64, 4 epochs) extracts the most pairing information (0.069 nats) but overfits: its train-to-test NLL gap is 0.145 against 0.012–0.028 for the other real-data adapters, b = 0.53, and boldness B = 0.062 makes it the worst Qwen adapter in MSE. That is the noisy-reader regime of the personal LoRA (main paper: β 1.12, b 0.20, two thirds of its excess error is B), reached here by capacity instead of by training on one person's data. Data per parameter decides the regime: one person gives noise; a cohort with a modest recipe gives a conservative, well-calibrated reader; a cohort with a large recipe moves back toward noise.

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

- Post hoc, on the opened IPIP-4 test, first 400 people.
- No local weights for rep, perm or the larger sizes (only their hashes). So the real-versus-relabel weight divergence has no same-data, different-seed baseline: part of it may be run-to-run noise, and only the depth gradient, not the level of cosine, is interpretable.
- β uses the ridge as the signal, so information beyond the ridge (auto: 0.008) is not counted in β.
- Platform loss values mix template tokens and cannot be compared across tokenisers.
- Scaling rests on four sizes from one family.


### E.9 The personal LoRA, person by person

*Status: exploratory, on opened data (IPIP-4 per person; other corpora from saved aggregates only). Scripts `plora_math_person.py`, `plora_math_noise.py`, `plora_math_r2.py`, `plora_math_corpora.py`; outputs `plora-math-*.json`. No IPIP-5 target was read.*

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

- Post hoc throughout.
- Per-person forecasts exist only for IPIP-4. Other corpora enter only through means, so their β and b cannot be computed.
- The ridge is the reference signal. Where the adapter knows something the ridge does not, β is understated and the noise overstated.
- The structure part of the per-person decomposition contains the ridge's own gain; its strong dependence on ridge predictability is partly mechanical.
- The "linear information" is a Gaussian approximation from squared errors, not an entropy estimate and not an upper bound.
- Thirteen runs share recipes and partly data; the correlation of 0.72 is descriptive.

### E.10 Published digital twins (Twin-2K-500)

**Setting.** The released twins answer the 40 purchase decisions of wave 4 with hard yes/no answers; the reference is the same person's earlier answer to the same offer (the retest), a noisy measurement of the person. On the 16,387 records of 447 people that have every released specification and an earlier answer (419 offers with at least 30 people), we apply the ledger and reader model of Section 3.11 with offers as items (`twin_ledger.py`, `twin-ledger.json`).

**Results.** The retest is the calibrated reader (β = 1 by construction, b = 0.54, error 0.166). The thirteen released specifications reproduce the level of each offer reasonably, several of them more than fully (population slope a = 0.89–1.35 for the persona prompts, 0.19 for the fine-tuned GPT-4.1-mini), but carry almost no person information relative to the retest: β = 0.01–0.07 and calibration slopes b = −0.00 to 0.11. Because the answers are hard, the person part is almost all boldness: B is 26–61 % (median 40 %) of each twin's excess error over the retest and the level terms 22–43 % (median 31 %). The best twin (JSON persona, GPT-4.1; error 0.289) adds 0.0001 per offer beyond the person's earlier answer.

**Reading.** A hard answer is a forecast with maximal spread, so a twin that knows little about the person is necessarily bold: b ≈ ρ · sd(Y) / sd(F), with ρ ≈ 0.05. Shrinking each twin answer toward the offer's mean, or releasing probabilities, would remove B without any new information; what is left is the level of the offer (O + C + I) and a structure deficit that only the person's own data close. This is the arithmetic behind Section 3.2: twins know the offer, not the person.
