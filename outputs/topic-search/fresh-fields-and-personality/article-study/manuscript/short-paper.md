<!--
Short version of the preprint. Every number is taken from the full version (Section 5 and its tables) and its result files.
-->

## Abstract

Claims that language models can stand in for survey respondents are rarely tested against what a survey researcher already has: the item mean and a regression on the same answers. In sealed, pre-registered tests on 5,600 people from a personality archive, no prompted model beat a cross-validated ridge on identical input for any of three traits, and no in-context or fine-tuned model did so for Conscientiousness; prompted models were worth 10–20 surveyed people on the registered grid. On opinions in the sealed 2024 General Social Survey, a logistic regression on the same 14-attribute persona beat all four models; descriptively, one fitted on only 50 people was also more accurate than each of them. One hybrid did beat a cohort model in a registered, replicated test, but only because our frozen baseline was under-regularised; in a later, unregistered analysis with a tuned penalty the advantage reversed. In the published Twin-2K-500 digital twins (13 specifications, including GPT-4.1), every twin was less accurate than copying the person's earlier answer, which was in its own prompt. Their judged item correlations, used as a prior, let 50 people forecast personality answers as accurately as a tuned ridge on about 100 in a registered sealed test (−0.026 [−0.038, −0.016] in mean squared error), but a second sealed test on opinions failed, where the models' judged correlations matched an earlier cohort among the known answers (r = 0.91) but not between them and the targets (r = 0.15). Language models were poor respondents and only conditionally useful priors; sealing and replication protect against chance, not against a weak rival.

## 1 Introduction

Language models are used as stand-ins for survey respondents, as "silicon samples" [@argyle2023silicon], as agents built from interviews [@park2024generative] and as digital twins built from earlier answers [@toubia2025twin]. Critics show that such samples vary too little and depend on wording and configuration [@bisbee2024synthetic; @cummins2026flexibility]. Both sides often leave out the alternative that a survey researcher already has. Someone who holds a person's answers to some items, and other people's answers to all items, can fit a regression.

The closest earlier study found that the plain average answer to an item is more accurate than the released language-model predictions in four data sets, and reported ridge only as a reference [@ahn2026itemmean]. Others compare fine-tuned models with matrix factorisation and graph models [@suh2026graph], in-context models with multiple imputation [@holtdirk2026imputation], or personal adapters with other language models only [@li2026aplaud]. We ask a narrower question under stricter conditions: with the same 20 answers as input, how many surveyed people is a language model worth?

This paper reports six results. First, in a sealed test, no language-model approach beat a ridge regression on the same input. Second, one hybrid did appear to beat the cohort, in a registered test that replicated, and the advantage disappeared when we tuned the baseline. Third, prompted models stay less accurate than the averages of the cohort even when these averages are in the prompt. The first result also holds for two other target traits. Fourth, in the published digital twins of Twin-2K-500, including GPT-4.1 and Gemini-2.5-Flash, every one of the 13 released specifications was less accurate than simply copying each person's earlier answer, which was in the twin's own prompt. Fifth, the same holds for opinions: on the sealed 2024 General Social Survey, a regression on the persona beat all four models. Sixth, the models' knowledge is useful in another role, within limits: their judged item correlations, used as a prior, let a cohort of 50 people forecast as well as a tuned regression on about 100, in a registered test on sealed people. The full version of the preprint documents all 18 original hypotheses, the calibration of the instruments, the exploratory analyses and every plan amendment.

## 2 Design

**Data and task.** The data are public answers to the 50-item IPIP Big Five markers [@goldberg1992markers], on a scale from 1 to 5. The input is a person's 20 answers on two domains, either Extraversion and Agreeableness or Emotional Stability and Openness (Intellect); each person is scored with both histories. The target is the ten Conscientiousness items. The cohort is 2,000 other people who answered all items.

**Sealed samples.** The first sealed sample has 1,600 people. A reserve of 4,317 people was drawn at the same time. We used five blocks of 800 of them, in a fixed order, for later registered tests. For every block, the code refused to load target answers until a file with the hashes of all forecasts had been committed. The plan, its amendments and the forecasts are git commits, not entries in an external registry.

**Language-model approaches.** (a) *Prompted*: Qwen3.5-397B, DeepSeek-V4-Flash, GLM-5.2 and Gemma-4-31B receive the 20 answers as text and return probabilities for the ratings 1 to 5 of each target item; the forecast is their mean. (b) *In context*: the same models also see 50 complete cohort rows. (c) *Fine-tuned*: Qwen models of 2B to 27B parameters, trained with LoRA on the 2,000 cohort members. (d) *Personal adapter*: a LoRA trained on one person's answers on top of a shared one. (e) *Recalibrated hybrid*: the prompted forecast, linearly recalibrated on N cohort members with a shrunken slope.

**Cohort rivals.** The *item mean* ignores the person. The *frozen ridge* predicts each target item from the 20 answers with penalty α = 30, a value fixed in the plan without tuning. The *tuned ridge* chooses the penalty by five-fold cross-validation within the cohort it is fitted on. With 2,000 people it selects α = 300.

**Measures.** The error is the mean squared error (MSE) over ten items and two histories, with the person as the unit. Differences above zero mean that the language model is less accurate. Intervals are 95% bootstrap intervals over people, and over cohort subsamples where these are drawn. The *worth in people* of an approach is the cohort size at which the best cohort rival reaches its error. *Level* is the part of the error that disappears when the approach's average forecast for each item is replaced by the cohort average.

## 3 Results

### 3.1 No approach beat the ridge

**Table 1.** Sealed sample of 1,600 people (800 for the in-context models and the 27B model). Differences in MSE to the frozen and to the tuned ridge, both fitted on 2,000 people. Worth in people: interpolated, against the best of five cohort rivals including the tuned ridge. For models trained on the cohort, this number is bounded by its 2,000 people.

| Approach | Minus frozen ridge [95% CI] | Minus tuned ridge | Worth in people |
|---|---:|---:|---:|
| Prompted GLM-5.2 | +0.1622 [+0.1427, +0.1816] | +0.1667 | 17 |
| Prompted Qwen3.5-397B | +0.2758 [+0.2450, +0.3066] | +0.2803 | 7 |
| Prompted DeepSeek-V4-Flash | +0.2922 [+0.2696, +0.3151] | +0.2967 | 6 |
| Prompted Gemma-4-31B | +0.3004 [+0.2795, +0.3214] | +0.3049 | 6 |
| In context, Gemma-4-31B | +0.1717 [+0.1455, +0.1984] | +0.1777 | 15 |
| In context, GLM-5.2 | +0.2755 [+0.2344, +0.3164] | +0.2816 | 7 |
| In context, Qwen3.5-397B | +0.2782 [+0.2393, +0.3176] | +0.2843 | 7 |
| In context, DeepSeek-V4-Flash | +0.2853 [+0.2524, +0.3192] | +0.2914 | 6 |
| Fine-tuned 27B | +0.0098 [−0.0035, +0.0231] | +0.0159 | 552 |
| Fine-tuned 9B | +0.0177 [+0.0076, +0.0276] | +0.0222 | 448 |
| Personal adapter | +0.5760 [+0.5419, +0.6115] | +0.5805 | 3 |

Every registered comparison with the ridge went against the language model (Table 1). Prompted models were worth about as much as the first 6 to 17 respondents. On the coarser grid of cohort sizes that the plan had registered, this is 10 to 20. Between 44% and 73% of their loss to the frozen ridge is level: they misjudge the average answer to an item, whatever the person. Fifty complete rows from other respondents in the prompt did not bring any model near the ridge.

Fine-tuning on the cohort removes the level error and nearly closes the gap, but the models did not pass a regression on the same people. They learned which answer goes with which item only from histories and targets that belonged to the same person. A twin of the 9B model trained on permuted histories had much weaker item pairing (difference +0.0535 [+0.0412, +0.0661]). Whether stacking the fine-tuned 9B model onto the ridge helps remained open (−0.0023 [−0.0076, +0.0028]).

### 3.2 A win that replicated, and why it was not one

After unsealing, one row in a descriptive table stood out. Gemma-4-31B, recalibrated on 50 to 200 people, was more accurate than the better of the item mean and the frozen ridge fitted on as many people. We had found this row after seeing the data, so we registered one test on 800 reserve people, with N = 100 as the primary size. It was confirmed: −0.0186 [−0.0319, −0.0039]. A second registered test used another questionnaire corpus, with 245 test people and targets from a retest. It was confirmed as well: −0.0338 [−0.0487, −0.0100].

The second test also contained a registered sensitivity analysis with a stronger cohort model, and there the sign changed: +0.0147 [−0.0003, +0.0309]. We then ran the same comparison on the first two samples. It is post hoc, but its rule was fixed before the calculation.

![Cohort curves with frozen and tuned penalty](../figures/short-fig1-weak-rival.png)

**Figure 1.** The apparent win depends on the baseline. MSE (median over 200 cohort subsamples) at cohort sizes 50, 100 and 200. Recalibrated Gemma is below the item mean and the ridge with the frozen penalty, and above the ridge with a tuned penalty. The first sealed sample is where the effect was found. The vertical axis does not start at zero.

**Table 2.** Recalibrated Gemma-4-31B minus the cohort model on the reserve sample (800 people). The tuned comparison takes the best of five cohort models, including the tuned ridge; it was computed post hoc, after the registered verdict, with its rule fixed before the calculation (`h16g-wide-ipip.json`, v3.23).

| Cohort size N | Minus original baseline [95% CI] | Minus tuned baseline [95% CI] |
|---:|---:|---:|
| 50 | −0.0097 [−0.0250, +0.0054] | +0.0073 [−0.0021, +0.0187] |
| 100 | −0.0186 [−0.0319, −0.0039] | +0.0126 [+0.0032, +0.0226] |
| 200 | −0.0200 [−0.0302, −0.0064] | +0.0250 [+0.0147, +0.0350] |

With the tuned baseline, the gain reversed (Table 2, Figure 1). With 100 people and 20 predictors, a penalty of 30 is far too weak. The frozen ridge (MSE 1.468) is then worse than ignoring the person altogether (1.424), so the original baseline amounted to little more than the item mean. Cross-validation brings the ridge to 1.392, below the hybrid's 1.405. The same penalty had done almost no harm with 2,000 people, where tuning gains about 0.005. We knew from exploration that it was under-regularised there, kept it as the registered benchmark and reported the tuned ridge beside it. We did not ask what the same penalty does with 100 people, which is where the hybrid test was run.

Replication alone did not catch the error. The hypothesis was registered, the people were new, the forecasts were sealed, the effect was confirmed, and it carried over to another questionnaire. All these steps ask whether a difference is real. What caught it was the one registered step that asked whether the rival was fair: a sensitivity analysis with a stronger cohort model. The lesson is familiar from information retrieval, recommender systems and language modelling [@armstrong2009improvements; @lin2019neuralhype; @dacrema2019progress; @melis2018state]; here it survived sealing and replication.

Might the model still add something to a tuned regression? We registered this question for 800 further people. With a cohort of 50, we gave the tuned ridge Gemma's ten forecasts as additional predictors. The ridge became slightly less accurate, by +0.0052 [+0.0002, +0.0134].

### 3.3 Telling the model the averages

If prompted models fail mainly on averages, the remedy seems obvious: put the averages in the prompt. On the same 800 further people, we added to each history and target statement its average rating among the 2,000 cohort members. Before the test we expected at least two of the four models to become more accurate than these averages.

**Table 3.** Cohort averages in the prompt, 800 sealed people. The item mean has MSE 1.4062 and the tuned ridge 1.3005.

| Model | MSE | Minus the averages it was shown [95% CI] | Minus tuned ridge [95% CI] |
|---|---:|---:|---:|
| DeepSeek-V4-Flash | 1.4885 | +0.0822 [+0.0666, +0.0978] | +0.1880 [+0.1603, +0.2162] |
| GLM-5.2 | 1.5058 | +0.0996 [+0.0719, +0.1288] | +0.2053 [+0.1711, +0.2416] |
| Gemma-4-31B | 1.5456 | +0.1393 [+0.1114, +0.1661] | +0.2451 [+0.2180, +0.2723] |
| Qwen3.5-397B | 1.5595 | +0.1533 [+0.1241, +0.1832] | +0.2590 [+0.2211, +0.2979] |

None did (Table 3). A respondent-blind copy of the numbers in the prompt would have been more accurate than any of the four models. The averages were not ignored: Gemma improved on its original prompt (−0.0734 [−0.0890, −0.0582]). But the models' mean forecasts still lay 0.20 to 0.31 scale points away from the printed averages. When we corrected the level afterwards by arithmetic, three models remained behind the item mean, and Gemma passed it by 0.022. Scoring the full predicted distributions instead of their means changes nothing: on the ranked probability score every model is behind both the item distribution of the cohort and a logistic regression on the same 20 answers, by 0.026 to 0.099 (post hoc).

On the next 800 sealed people we told the models that the printed average is the best forecast for someone they know nothing about, and that they should move away from it only as far as the person's ratings justify. Without reasoning, all four were again less accurate than the averages, by 0.017 to 0.119. With reasoning (three models, 400 people), their mean forecasts came within 0.013–0.022 of the printed averages, and their error came close to the item mean: none was distinguishable from it (Qwen −0.016 [−0.037, +0.004]), and each remained behind the tuned ridge by 0.061 to 0.083. Once the models get the level right, we could not detect anything they add about the person (three models, 400 people, one prompt).

### 3.4 Other traits

Every test so far predicted Conscientiousness, the trait with the smallest person signal here. On the next 800 sealed people we asked the four prompted models, with the original prompt, to predict the ten Agreeableness items from the Extraversion and Conscientiousness answers, and the ten Emotional-stability items from the Conscientiousness and Openness answers. Neither history contains a target trait. The tuned ridge improves on the item mean by 0.143 and 0.191 here, against about 0.09 for Conscientiousness, so there is more to gain.

**Table 4.** Other target traits, 800 sealed people. Ranges over the four models.

| Target | Item mean MSE | Tuned ridge MSE | Models minus tuned ridge | Models minus item mean |
|---|---:|---:|---:|---:|
| Agreeableness | 1.3005 | 1.1575 | +0.294 to +0.448 | +0.151 to +0.305 |
| Emotional stability | 1.5836 | 1.3921 | +0.304 to +0.382 | +0.113 to +0.190 |

The registered hypothesis that the ridge is ahead was confirmed in all eight cells (every 95% lower bound above +0.25, Holm over eight), and every model was also behind the item mean, as we had forecast. In this test, a larger person signal did not help the models; their error in the item averages alone was about as large as the whole advantage of the ridge.

### 3.5 The published digital twins

Our own tests use one questionnaire and open-weight models. Twin-2K-500 is a public benchmark of digital twins: 2,058 people answered over 500 questions in three waves, and a fourth wave repeated heuristics-and-biases experiments and a pricing study [@toubia2025twin]. Its authors released the answers of twins built from each person's earlier answers in 13 specifications. These include GPT-4.1, GPT-4.1-mini and Gemini-2.5-Flash, with text, JSON or summarised personas, reasoning, and a GPT-4.1-mini fine-tuned on 500 people. The paper reports 72% accuracy for the twins, against 59% for random guessing and 82% for test–retest.

We registered a re-analysis before comparing any twin with any rival: wave-4 answers on 78 numeric columns from 54 questions, with rivals cross-fitted over people. Our accuracy for the text-persona GPT-4.1-mini twin, 71.0%, is close to the published 71.7%. A twin gives one concrete answer per question, so after an internal review we compared it with rivals that also give one answer (post hoc). These are the most common answer or the median among other people; the person's own earlier answer to the same question, which was in the twin's persona; and a regression toward the mean, a + b · earlier answer, rounded to an allowed value. Each specification is scored on all of its people (999 to 2,056).

**Table 5.** Twin-2K-500 by block. Binary questions: share of answers matched exactly (higher is better). Ordinal and continuous questions: mean absolute error on a 0–1 scale (lower is better). Range over the 13 twin specifications.

| Block (columns) | Twins (13) | Most common answer or median | Copy of earlier answer | Regression toward the mean |
|---|---:|---:|---:|---:|
| Binary choices (44) | 0.520–0.712 | 0.570 | 0.837 | 0.837 |
| Ordinal ratings (21) | 0.214–0.272 | 0.229 | 0.135 | 0.139 |
| Continuous estimates and prices (13) | 0.181–0.269 | 0.165 | 0.143 | 0.134 |

Copying the person's earlier answer, and the rounded regression toward the mean, beat all 13 twins in every block (all 95% intervals exclude zero). On binary choices, 11 of the 13 twins beat the most common answer, which is why a comparison with random guessing looked favourable. On continuous estimates and prices, the median of other people beat all 13. The best twin, GPT-4.1 with a JSON persona, did capture something about the person: it beat the twin built from demographics alone on every block. The person's earlier answer, copied unchanged, was more accurate than what it produced; that answer was not in the twins' input (earlier versions said it was), so this is a test–retest benchmark, not a same-input rival. The fine-tuned twin did worst. The benchmark reports test–retest as a ceiling for twins. Our point is that the same number is a rival that any twin built from the earlier waves should first be compared with.

### 3.6 Opinions: the General Social Survey

The silicon-sample literature concerns opinions, not personality. We therefore repeated the comparison on the General Social Survey, with the persona used in that literature: 14 attributes, including demographics, religion, political views and party [cf. @argyle2023silicon, who used ANES with a similar attribute set]. Models fine-tuned on the GSS itself can predict individual opinions on questions a person was not asked [@kim2026augmented]; our question is whether prompted models add anything to a regression on the same cohort. The models predicted six opinions: the death penalty, gun permits, and four spending questions. The cohort was the 2021–2022 respondents (4,755). The test was the 2024 wave (809 people), which stayed sealed until the forecasts were committed. The rival was a multinomial logistic regression on the same persona.

**Table 6.** GSS 2024, 809 sealed people. Brier score over the response options (lower is better).

| Method | Brier | Minus cohort model [95% CI] |
|---|---:|---:|
| Cohort model (4,755 people) | 0.472 | — |
| Cohort model fitted on 50 people | 0.491 | +0.019 |
| GLM-5.2 | 0.498 | +0.026 [+0.019, +0.033] |
| Cohort marginals | 0.510 | +0.038 |
| DeepSeek-V4-Flash | 0.516 | +0.045 [+0.036, +0.053] |
| Qwen3.5-397B | 0.520 | +0.048 [+0.040, +0.056] |
| Gemma-4-31B | 0.545 | +0.074 [+0.064, +0.083] |

The cohort model was ahead of all four models, and a version fitted on 50 people was ahead of all four as well. Only GLM-5.2 beat the cohort marginals. On the two questions tied to ideology, the models knew something real: all four beat the marginals on the death penalty. On most spending questions they were behind the marginals, which is the level error seen for personality items. The silicon-sample claim is about distributions and subgroup patterns rather than individuals, so we also scored those (post hoc). Across the 2024 test people, the cohort model's predicted answer distributions were off by a total variation distance of 0.037, against 0.066 to 0.159 for the models; within the nine party × ideology cells, 0.054 against 0.091 to 0.173; and it reproduced the Republican–Democrat difference in each option's share with an error of 0.025, against 0.047 to 0.138. Every model was behind the cohort model on all three measures.

### 3.7 What the models do know

For personality items, the failure concerns the person, not the questionnaire (Section 3.8 shows where this stops holding). In an exploratory analysis we asked the four hosted models to judge how each of the 1,225 pairs of items correlates in the population. Their judgments agreed with human data better than the published scoring key did, on all three similarity measures we used, and the key alone already matched the information in about 40 to 110 respondents, depending on the measure. Recovering item correlations from text has been shown before [@hommel2025surveybot]. Knowing how items hang together did not turn into an accurate forecast of where a given person stands.

Text-to-image models show the same split between knowing the questionnaire and knowing the person. In an exploratory audit (full preprint, Appendix B.0c), GPT Image 2.6 and Nano Banana 2.1 drew a photograph and an abstract painting for GSS profiles that gave attitudes but not demographics (GPT Image 2.6 for 40 profiles, Nano Banana 2.1 for 20). The photographs did not recover respondents' hidden age or income; instead they followed stereotypes. GPT Image drew all 14 liberal profiles as women (true share 36 %) but only 3 of the 13 conservative profiles (true share 62 %), and its people were whiter and younger than the respondents. The prompt stated political views, and paintings forbidden to use symbols rendered them in the U.S. party colours: the share of red minus blue pixels correlated 0.73 with political views. We then registered the same question for the text models (600 fresh GSS respondents; full preprint, Section 5.21). Asked to estimate the hidden sex, race and age of a person from the same ten answers, the four models showed the same direction of stereotype at a smaller size: their imagined conservative–liberal difference in the share of women was about −0.18, against −0.77 in the GPT images and −0.09 in truth. The registered gap (imagined minus true difference) was −0.097 [−0.200, −0.005], a narrow confirmation; a regression on the same answers showed none. Measured against that regression on the same people, which removes the noise of the true difference (post hoc), the gap is −0.090 [−0.106, −0.076], and every model's interval excludes zero. Three of the four models also predicted sex less accurately than that regression, and all four predicted race and age less accurately. A registered replication on 900 GSS 2016–18 respondents with nine models (full preprint, Section 5.22) confirmed the gap again: −0.085 [−0.166, −0.004] for the nine-model mean, −0.101 for the same four models (−0.097 before), and −0.095 [−0.106, −0.082] against the regression on the same people; all nine point estimates were negative. The stereotype is stable; its cost in accuracy for sex is small (one of nine models significantly worse than the regression after Holm), while every model was worse on race and age. The reverse question gave the opposite failure. Told a person's religion, race and ethnicity, place of birth or sex and asked for 12 attitudes, the four models did not caricature group differences but shrank them to 0.72 [0.67, 0.76] of their survey size (registered on 150 GSS 2016–22 persons and 1,950 counterfactual profiles; full preprint, Section 5.23), almost ignored place of birth, and reversed the sign for Asian Americans on three attitudes. A counterfactual ChatGPT image audit drew every Muslim woman with a head covering, against about 40 % in the Pew survey (exploratory; Appendix B.0d).

### 3.8 The models as priors, not respondents

If the models know how items hang together, that knowledge can be given to a regression instead of asking the model for a forecast. Using language models to elicit priors for statistical models has been proposed before [@choi2022lmpriors; @requeima2024llmprocesses; @selby2025experts; @capstick2024autoelicit]; here we test it against a tuned regression on sealed survey data. We took the four models' judged correlations, averaged them and attenuated them by a factor κ chosen by cross-validation inside the small cohort, because the judged correlations are too strong (mean |r| 0.19 against 0.135 in people). We then forecast the targets as the Gaussian conditional mean given the person's 20 answers. The means and standard deviations come from the N cohort members, and the correlations from the models. No model sees any person. The first version we tried on open data, shrinking the sample covariance toward the judged correlations, lost to the ridge at every N. The attenuated version, the κ grid and the size N = 50 were chosen after seeing open test people. We then registered one test at N = 50 on the last 800 sealed reserve people, against the tuned ridge fitted on the same 50 people.

**Table 7.** Language-model correlations as a prior, 800 sealed people. Median MSE over 200 cohort subsamples; the difference is the median over subsamples of the paired difference, prior minus tuned ridge on the same people, so it need not equal the difference of the two medians; with 95% intervals over people and subsamples. A tuned ridge on all 2,000 cohort members reaches 1.316.

| Cohort size N | Item mean | Tuned ridge | With the language-model prior | Difference [95% CI] |
|---:|---:|---:|---:|---:|
| 20 | 1.456 | 1.458 | 1.415 | −0.042 [−0.056, −0.030] |
| 50 | 1.421 | 1.404 | 1.375 | −0.026 [−0.038, −0.016] |
| 100 | 1.411 | 1.376 | 1.363 | −0.013 [−0.023, −0.003] |
| 200 | 1.405 | 1.353 | 1.355 | +0.002 [−0.007, +0.012] |

The registered test was confirmed. The gain is modest in absolute terms but closes about a third of the distance between a tuned ridge on 50 people (1.404) and one on 2,000 (1.316). With 50 people, the prior was more accurate than the tuned ridge on the same people, as accurate as a tuned ridge on about 100 people, and better in 98% of subsamples. The gain shrinks as the cohort grows and is gone at 200, as we had forecast. The published scoring key cannot play this role, because it says nothing about how items of different domains relate. As a respondent, a prompted model was worth about 6 to 17 people; as a prior on the questionnaire's structure, at N = 50, the same models were worth about 50 more people.

IPIP-50 items and their correlations are public, so the models might simply recall them. We therefore registered the same method, unchanged, on a second questionnaire with less widely published items, on open data that had been analysed before with other methods: the 100NP nuance items [@henry2025nuances; @henry2021nuancesdata], with 188 cohort and 245 test people. The four models judged the 1,225 item pairs anew. The prior beat the tuned ridge on the same 50 people by 0.038 [0.023, 0.053] (P4-CV 0.859, prior 0.821; better in 99% of subsamples), and on 20 and 100 people as well. The effect was not smaller on these items; it was larger, although the ridge is also weaker relative to the item mean there.

Is this the language model, or just any structure? After both registered tests, we replaced the judged correlations with other priors, with the same estimator, the same people and an attenuation that can switch a prior off (post hoc). The data-only priors, estimated from the N people inside each cross-validation fold, were the domain blocks of the scoring key, a two-factor model and a Ledoit–Wolf estimate. We also tried the similarity of the item texts in a sentence-embedding model. Tuned fairly, the data-only priors reached about the level of the tuned ridge, and none reached the language-model prior. On both questionnaires and at every N, the language-model prior was ahead of each of them, by at least 0.024 [0.015, 0.034] at N = 50. A real correlation table did better. Correlations from 1,600 separate IPIP respondents beat the language-model prior by 0.034. The models' judgements are therefore useful where no large correlation table exists, as for a new or rarely used questionnaire, not where one can be downloaded. A second sealed test, on opinions, did not confirm the prior. In the 2024 General Social Survey, eight items on ideology, religion and the role of government were used to forecast confidence in eight institutions. There the prior was behind the tuned ridge at N = 50 by 0.017 [0.015, 0.020], at the level of the item means. The models judged the correlations within the history items well (r = 0.91 with the cohort's), but not those between ideology and confidence in institutions (r = 0.15). In 2021–2022, conservatives trusted the executive branch, the press and science less but the military and business more. The models judged weak, same-signed links instead. The prior works where a questionnaire's structure is stable, as for personality items, and fails where it depends on the political moment. On the personality items (descriptive, post hoc), the benefit does not hinge on one model: the prior from each of nine hosted models was ahead of the tuned ridge at N = 50 (by 0.009 to 0.026 in point estimate; eight of the nine intervals exclude zero).

## 4 Discussion

As a respondent, a language model was never the better choice among the cohort sizes we tested, from 50 people up. With a cohort, a tuned regression was more accurate and cheaper. Without one, a prompted model gave what roughly 6 to 17 respondents would give. For digital twins built from a person's earlier answers, the first rival is those answers themselves. As a prior, the same models were useful for personality items, at least where no large correlation table exists, but not for opinions whose structure shifts with politics. At N = 50, their knowledge of how items hang together roughly doubled the effective size of the cohort. We could not detect that their knowledge of where a particular person stands added anything. This suggests a division of labour for small samples: people supply levels and their own answers, and the model supplies structure, attenuated and checked by cross-validation inside the sample. The method and the primary size were chosen on open data, and one sealed test confirmed them. The gain was as large on the less public 100NP items as on IPIP-50, which argues against simple recall of published correlations, although the 100NP items, too, may resemble text the models have seen.

We think the second result travels further than the first. Frozen analysis plans are meant to prevent researchers from adjusting an analysis until it works. In our case the plan also froze a weak rival, and later tests inherited it. Sealed data and replication then made a misleading claim look better supported. Three practices would have prevented this. First, tune the baseline at every sample size at which it is used, inside the training data, and register the tuning procedure and not a constant. Second, plot the baseline against the trivial predictor. A regression that is worse than the item mean is a warning about the regression. Third, when a language model wins, spend the next test on a stronger rival before spending it on more people.

The third result has a practical side. A prompt is a poor place to enforce a known average. If the population averages are known, correcting the output by arithmetic may be more reliable than asking the model to respect them; our evidence for this is post hoc.

**Limitations.** The sealed personality results concern one questionnaire, three target domains (two of them in a single registered test of prompted models) and volunteers from one public archive; the opinion tests concern one survey (six forecast questions, eight prior targets, and the demographic-imputation test) and up to nine open-weight models, which may have seen the survey in training. No current proprietary frontier model was run by us; closed models enter only through the released Twin-2K-500 answers. The second personality questionnaire (100NP) was tested on open data. The models were run with a small number of prompts; other wordings could score differently. The tuned comparison on the first two samples is post hoc. The tuned rival was fitted down to N = 20 in the prior tests (N = 10 in the full version); below that we make no claim. The Twin-2K-500 re-analysis extends the result to another panel, to judgment and pricing questions and to closed models, but it uses the authors' released twin answers, not twins we built, and wave 4 repeats earlier questions, so a person's earlier answer is informative; the twins had that answer in their persona too. Stronger tabular or item-response models were not run; any that beat our ridge would widen the gap. Drawing the answers as pictures for eight independent vision models did not help either (full version, Appendix B.0). Plan, code and text were produced with AI coding agents, and the internal reviews are not independent peer review.

## Data, code and disclosure

The study uses public, anonymous archives; no new data were collected from people. Prompts contained questionnaire answers without names or other identifiers. Code, plan amendments, forecast hashes and aggregate results are in the companion repository, https://github.com/yafufig/text-vs-cohort-clean, with the full version of this preprint. Individual predictions and model outputs are not public. A ledger of every registered hypothesis, with its data, sealing status and outcome, is Appendix D of the full version: of 51 tests run, 37 used sealed targets; all 7 inconclusive results and 10 of the 12 refutations are on sealed data, and the other two refutations (Section 5.23) were registered before any model call. The full working history, including every plan, manifest and code commit in the order they were made, has been public since 11 December 2026 at https://github.com/yafufig/adaption, so the order of registration can be checked commit by commit; commit times themselves are not certified by a third party. The plans, prediction manifests, code and aggregate results were deposited with an external timestamp on Zenodo on 10 December 2026 (https://doi.org/10.5281/zenodo.25036400); this certifies their contents as of that date, not the earlier commit times. Amendments v3.35–v3.49, their manifests and results were added as version 3.0 of the same deposit on 12 December 2026 (https://doi.org/10.5281/zenodo.25110112). AI coding agents, including Claude Code, wrote most of the code, drafted the text and operated the sealing procedure under the authors' direction. The loaders refused to return sealed target answers unless the block's prediction manifest was tracked and committed in git HEAD (`ipip5_access.predictions_committed`), so an agent could not read targets early without leaving a visible change to that code in the history.

**Acknowledgements.** Access to the hosted language models was provided through Adaption API credits.
