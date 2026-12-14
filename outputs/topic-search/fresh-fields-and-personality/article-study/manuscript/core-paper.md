## Abstract

Language models are increasingly asked to stand in for survey respondents. We ask what such a reader of people gets wrong, using an exact decomposition of forecast error over the person tree (population, group, individual) and a programme of tests whose targets stayed sealed until every forecast was committed: personality items, the 2024 General Social Survey, the 2024 American National Election Studies and the IPIP-NEO item tree, nine open-weight models, about 70,000 sealed model calls in the last five tests alone, and a ledger of 99 registered hypotheses of which 51 were confirmed and 25 refuted. Two errors recur. First, the models carry little information about the level of each item, and their level errors are shared: across models they form a nearly rank-one matrix (first component 75–78 %), they are the same errors when the questions are asked in Spanish (correlation 0.79–0.99 on unread items), and they do not transfer through facets of the Big Five, so only answers to the item repair them. Second, single models spread individuals further apart than their accuracy warrants: the person-level calibration slope was below one for 8 of 9 models in sealed English and Spanish tests that resampled items as well as people, a miscalibration that missing information cannot produce and that averaging models removes. A full-cohort regression on the same persona beat every model, but structure and level can be separated: an ensemble whose item levels are reset by a 50-person pilot beat a regression fitted on the same pilot (sealed, −0.034 [−0.038, −0.029] Brier), and once levels were reset the models were worth more respondents for individuals than for subgroup gaps. The same decomposition, applied post hoc to adapters trained through Adaption, a personal LoRA, published digital twins and generated images, shows where the two errors arise: training on cohort answers learns the item levels, training on one person's history produces the most over-dispersed reader, and image generators amplify group contrasts instead. We also report what did not survive review or sealed tests, including three mathematical readings of our own.

**How this document is organised.** Part I (this part) states the common theme and the main numbers. Part II reproduces every experiment of the main text in full, and Part III the full preprint with every confirmatory result, the ledger of all 99 registered hypotheses and all appendices, so that no experiment or number of the project is left out.

## 1 Introduction

A language model given a persona and a questionnaire returns a distribution over answers. Studies that use such "silicon samples" [@argyle2023silicon] ask whether the distributions match real people; critics show that they often do not [@bisbee2024synthetic; @santurkar2023opinions; @dominguezolmedo2024questioning], and that the item mean of real respondents can beat released model predictions [@ahn2026itemmean]. Between "the models are good" and "the models are bad" lies a more useful question: which part of a forecast is wrong, and what repairs it?

We answer it with two tools. The first is an exact decomposition of squared error along the tree of persons (population → party-by-ideology cell → individual) and of items, which assigns every part of a forecast's error to a level and to the repair that removes it (Section 2). The second is a discipline: each claim that enters this paper as a finding was registered before the targets it is tested on were read, the forecasts were committed before any answer was opened, and the analysis ran once. Analyses made after data were open are labelled post hoc; three of our own interpretations did not survive adversarial review and are reported as withdrawn (Section 6).

The result is a description with two terms. About items, the models are uninformed in a shared way: what they get wrong about an item's level is largely the same for every model and every language we tried, and only answers to that item fix it. About individuals, the models are over-confident: their forecasts separate people more than their knowledge of those people justifies. Everything else in our programme—exchange rates, survey estimators, priors, fine-tuning, digital twins and images—can be read as variations on these two terms.

## 2 The error ledger

For item j, test people p and answer options k, write the forecast and the answer as their mean over people plus a deviation, F = μ_F + D_F and Y = μ_Y + D_Y. Because deviations average to zero within an item, the error splits exactly into a population term Σ_k (μ_F − μ_Y)² and a person term. Splitting the person term again at the cell of a person (party × ideology for opinions; tertiles of the history for personality) gives Doob-martingale increments that are orthogonal across levels, so

  MSE = Σ_levels [ W_l (1 − ρ_l²) + V_l (1 − b_l)² ],

where at level l, W_l and V_l are the variances of the answer and forecast increments, ρ_l their correlation and b_l = Cov/V_l the calibration slope of the answer on the forecast [@murphy1973partition; @murphy1987framework]. The first term is what the reader does not know at that level; the second, which the best rescaling of its deviations removes, is how far it mis-spreads what it does know. For a reader whose information is a subset of a calibrated reference, b = 1 at every level however little it knows (Appendix E.0, Proposition 2); b < 1 means the reader separates units more than its knowledge warrants. The regression direction matters: slopes of forecast on answer are below one for any calibrated forecaster with less information, a fact that misled our own first reading (Section 6) and that has a long history in judgement research [@kahneman1973prediction; @erev1994simultaneous; @juslin2000naive]. For populations we use the analogous slope of observed on forecast item shares, centred at the uniform answer.

The ledger also yields closed forms used below: a per-item offset cancels exactly in any subgroup gap; prediction-powered inference with optimal tuning gains n_eff/n = 1/(1 − ρ²) for a mean [@angelopoulos2023ppi]; and a regression with learning curve L + κ/N makes a predictor of error M worth N\* = κ/(M − L) respondents (Appendix E.1–E.2).

## 3 Data and protocol

**Surveys and models.** Personality: IPIP-50 samples (IPIP-4 open, IPIP-5 sealed) and Johnson's IPIP-NEO item tree. Opinions: GSS 2021–22 as the cohort and 800-person sealed GSS 2024 test samples (blocks v3.33–v3.58), and ANES 2024 with 969 cohort and 800 sealed test people (v3.41, v3.53, v3.55). Nine open-weight models served through Adaption (Qwen3.5-397B, Qwen3.8-27B, DeepSeek-V4-Flash, GLM-5.2, GLM-5.3-Flash, Gemma-4-31B, Gemma-4-26B, Nemotron-SEA-LION-120B, Qwen-SEA-LION-397B) received a persona of 11–14 attributes and returned a probability for every option of every item in one call.

**The rival.** COH is a persona logistic regression with the penalty chosen by cross-validation, fitted on the whole cohort with exactly the persona the models saw. Weak rivals mislead: an under-regularised regression once produced a replicated false win for a model (main paper, Section 4), and an averaging error in our own learning curves understated the models' worth up to tenfold before an erratum.

**Sealing.** For every registered test, the plan and code were committed before any model call, the forecasts and a validity gate were committed in a manifest before any target was read (loaders refuse targets until then), and one run produced the result. The ledger (Appendix D) lists every hypothesis with its data, sealing and outcome.

| Test | Items and people | Calls | Main hypotheses | Outcome |
|---|---|---:|---|---|
| v3.51, v3.52 | 24 GSS items, 800 + 800 | 14,400 | worth by task; level reset | H60, H61, H63–H66 confirmed; H62 refuted |
| v3.53 | 12 ANES items, 800 | 7,200 | level-corrected ensemble vs strongest rival | H68, H70 confirmed; H67, H69 refuted |
| v3.54 | IPIP-NEO, 30 facets, 800 + 400 | 10,800 | correction through facets | H71, H72 refuted; H73 confirmed |
| v3.55 | 12 ANES items, 800 | 7,200 | shared errors; structure vs level | H74–H80 met their rules; several uninformative (Section 6) |
| v3.56 | 12 GSS items, 800 + 400 pilot | 10,800 | over-dispersion; pilot repair | H81, H85, H86 confirmed; H82–H84 refuted |
| v3.57 | v3.56 in Spanish (opened targets) | 7,200 | language transfer | H87, H88 confirmed |
| v3.58 | 12 GSS items, 800, English and Spanish | 14,400 | independent language transfer | H89–H92 confirmed |

**Table 1.** The sealed tests behind the main claims (full list in Appendix D).

## 4 What the models get wrong about items

**Uninformed levels.** The slope of the models' item shares on the observed shares was 0.29–0.76 by block and as low as 0.08–0.46 on the v3.56 items, against 0.92–1.10 for COH: the models know little about how common each answer is. Whether they are biased varies. The calibration slope (observed on forecast) had block medians of 0.88–1.18 in the opened blocks but 0.58 in the severe sealed test v3.56, with intervals spanning zero to one and a half when items were resampled (H82 refuted). The robust statement is about information, not direction.

**Shared, rank-one errors.** The item-level errors of different models were strongly correlated in every block (median pairwise 0.55–0.85; 0.89 on the unread v3.55 items) and remained so after removing each model's own linear fit (0.61 on v3.56, H86; 0.60 on v3.58, H92). On the v3.58 items the model × item-option error matrix had a first principal component carrying 75 % (English) and 78 % (Spanish) of its square, the second 9 %, and an item profile estimated on half the models predicted the other half's errors up to a scale with R² 0.64–0.68 (post hoc). Language models do not merely miss the same items; they miss them in the same direction on every option.

**The same errors in another language.** Asked the same twelve items in Spanish, the models' item errors correlated with their English errors at 0.58–0.98 on opened targets (v3.57, H88) and at 0.79–0.99 on items and people never used (v3.58, H91, 9 of 9 models). The level error is a property of the model and the item, not of the prompt language.

**No transfer along the item tree.** On the Big Five item tree, a correction learned on one item of a facet made forecasts for its sibling item worse than a single global offset for all eight tested models (H71, H72 refuted). The level error lives at the item, the lowest node of the tree, which is why it must be learned from answers to the item itself; a calibration curve across items recovered a median of 37 % of an item's own offset (post hoc).

## 5 What the models get wrong about individuals

**Over-dispersion.** Within party-by-ideology cells, single models' forecasts were more spread out than their accuracy warrants. The person-level calibration slope b was below one for 53 of 62 single model-blocks across the opened and the first unread blocks; with items and people both resampled, its upper bound was below one for 7 of 9 models on v3.56 (H81), and for 8 of 9 in English and 8 of 9 in Spanish on v3.58 (H89, H90). Because a reader that simply knows less than a calibrated reference has b = 1, this is a miscalibration, not missing information. It is a small spread: the models' person-level deviations were only 13–19 % as large as the answers', about twice what a calibrated predictor with their correlation would use. A deterministic regression fitted on the cohort also shows b < 1 at this level (0.63–0.90), from estimation noise [@copas1983regression]; the models are further from one than the regression in most blocks.

**Averaging removes it.** The nine-model average had b = 1.11 (v3.55) and 1.02 (v3.56): averaging reduces the variance of the deviations more than their covariance with the answers, the known effect of linear pooling [@ranjan2010combining; @hora2004linear; @baron2014extreme]. Its level errors, being shared, do not average away.

**Group structure is the strength.** Relative to what COH recovers from the same people, the models reproduced a larger share of the differences between party-by-ideology cells than of the distance of item shares from uniform (median 0.87 against 0.66 across six blocks; 9 of 9 models on v3.55, H79). Swapping one persona attribute moved forecasts by 0.72 of the observed group difference (H37): in text, group contrasts are damped, not caricatured.

## 6 What a model is worth, and how to use one

**Exchange rates by task.** On 24 unread GSS items, every model was worth more respondents for the Democrat–Republican gap than for individuals; once each model's item levels were reset to those of the surveyed people at hand, every model was worth more for individuals, and with 100 respondents seven of nine beat a regression fitted on the same people (H60–H66). Against a stronger rival family including a party-by-ideology regression, the corrected ensemble and the two best models added the equivalent of 200 to 300 respondents to a sample of 100. On unread ANES items the level-corrected ensemble beat the strongest rival on the same 100 people (H70: −0.011 [−0.015, −0.007]).

**Pilot repair.** On the v3.56 items, an ensemble whose levels were reset by 50 pilot people beat the persona regression fitted on those same 50 people (H85: −0.034 [−0.038, −0.029] Brier). Adding a person-level shrinkage estimated on the pilot helped only the four models whose shrinkage factor was far below one (H84 refuted as a general claim), as the ledger predicts. On the Big Five, the corrected ensemble beat the person's own facet score for unseen items by −0.144 [−0.161, −0.128] (H73).

**Survey estimators.** Because a per-item offset cancels in a gap, the level-corrected gap estimate does not improve with n while the classical estimate follows the finite-population law k√(1/n + 1/(800 − n)) (within 2.2 % at n = 100 and 200); the predicted crossover fell in the observed interval for 26 of 30 model-blocks, and the level correction cut the gap error by 14–46 % at n = 50. Prediction-powered inference adds only 5–10 % to the effective sample for population means, as 1/(1 − ρ²) predicts with correlation 0.91 (post hoc, Appendix E.2).

**Structure priors.** Language-model item correlations helped a small personality cohort (H26, H27 confirmed: −0.0265 and −0.0380 MSE at N = 50) and failed on GSS opinions (H30). The difference is one number: the share of the cohort's history-to-target correlation structure the prior knew in advance was 0.88 for personality and 0.06 for opinions (post hoc).

## 7 The same two errors in other channels (post hoc)

| Reader | Item level | Individuals | Evidence |
|---|---|---|---|
| Adapters trained on cohort answers through Adaption (Qwen 2B–27B) | learned (slope 0.95–1.05 on training rows) | near calibrated (b 0.82–0.95); one recipe matches the tuned ridge (MSE 1.327 vs 1.326) | Appendix E.8 |
| Personal LoRA trained on one person's history (Qwen3-0.6B) | shared offset 0.097 per item | most over-dispersed (b 0.14–0.25); noise grows 3–5-fold with how atypical the history is | Appendix E.9 |
| Published digital twins, hard answers (Twin-2K-500) | offer level tracked (product shares correlate 0.90) | almost no person signal (weight 0.01–0.07 on the person's own retest answer) | Appendix E.10–E.11 |
| Image generators (persona → portrait) | large offsets (body size −2.2 logits) | group contrasts amplified (Black–white body size 3.97 [1.95, 7.16]; Muslim marker 13 of 13), hidden traits absent | Appendix E.7 |

**Table 2.** The two errors outside prompted text. All post hoc, on opened data.

Training on cohort answers repairs the item level that prompting misses; training on a single person's history is the extreme of over-dispersion. Inside the 2B adapter, merging its update only into the first third of the layers restored 81 % [48, 102] of its person signal and all of its level repair on 80 people, and an adapter trained on shuffled answers behaved alike (71 %), so the early layers mostly read trait level; an adapter trained on permuted item texts had no localised update (Appendix E.8). Image generators fail differently: attributes leave 2.6–4.7 % of pixel variance but nearly all the variance of the few objects that mark them, and group contrasts are amplified rather than damped (Appendix E.7).

## 8 What did not hold

| Claim (where it came from) | What happened |
|---|---|
| Models are "conservative" about populations and persons (our first mathematical reading) | regression-direction artefact; withdrawn after adversarial review |
| Item levels are calibrated (opened blocks) | refuted in a severe sealed test (H82: median 0.58) |
| An exponent law b = ρ^(1−γ) with γ a constant of each model (our second reading) | an identity once γ is defined by the spread ratio; withdrawn after review; its sealed tests (H93, H94) beat only weak rivals |
| Averaging follows a quantitative law with an out-of-block noise correlation | refuted (H83: predicted 0.90, observed 1.02) |
| Two-parameter pilot repair is generally better than resetting the level | refuted (H84: 4 of 9) |
| Level corrections transfer through Big Five facets | refuted (H71, H72) |
| Models caricature group differences in text | refuted (H37: 0.72) |
| An opinion item-correlation prior helps a GSS cohort | refuted (H30) |
| A personal LoRA reads its owner better than a shared regression | not supported (Appendix A) |

**Table 3.** Claims we tested or proposed and did not keep. AI-assisted adversarial reviews (`review-math-adversarial.md`, `review-exponent-law.md`) found the two mathematical errors.

## 9 Related work, limitations and conclusion

**Related work.** We extend comparisons of language-model respondents with real ones [@argyle2023silicon; @bisbee2024synthetic; @santurkar2023opinions; @dominguezolmedo2024questioning; @ahn2026itemmean; @toubia2025twin] by making a tuned regression on identical input the registered rival and by decomposing the gap by level. Bisbee et al. report too little variance in synthetic samples; our over-dispersion concerns a different quantity, the spread of person-level forecasts relative to their accuracy, which can be too large even when the overall spread is too small. The ledger is a hierarchical version of the Murphy and Mincer–Zarnowitz decompositions [@murphy1973partition; @murphy1987framework]; non-regressive prediction [@kahneman1973prediction], estimation shrinkage [@copas1983regression] and linear pooling [@ranjan2010combining] supply the interpretations. Our estimator results connect to prediction-powered inference [@angelopoulos2023ppi] and to work on how many respondents a model is worth [@huang2025howmany; @krsteski2026rectification].

**Limitations.** Open-weight models only, through one provider; two survey programmes, one personality archive and two languages, with respondents interviewed in English; a persona of 11–14 attributes. The other-channel results are post hoc and small (20 base persons for images, 80 people for the layer ablation, one adapter size). Over-dispersion is measured within coarse cells and is partly shared with any estimated predictor. The models' item levels may reflect training data from earlier survey years; we could not separate this from other item-specific error.

**Conclusion.** A language model asked to answer as a person is wrong about items in the same way as other models and in every language we tried, and it separates individuals more than its knowledge allows. Both errors are measurable with one exact ledger, and both have cheap repairs: a small pilot fixes the level, an ensemble or shrinkage fixes the spread. Used this way, models add respondents to small surveys; used alone, they do not replace them.

**Data and code.** Code, plans, manifests and aggregate results are in the public repository; individual survey responses stay with their providers. **Use of AI.** Analyses, code and drafts were produced with AI assistance under the author's direction; two AI-assisted adversarial reviews are included and credited above.
