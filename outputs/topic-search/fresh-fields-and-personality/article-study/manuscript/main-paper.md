<!--
Main submission version (NeurIPS-style, ~9 pages). Title: "Beat the Regression First: Sealed Tests of Language Models as Survey Respondents and as Priors".
Every number is copied from short-paper.md or the full preprint (preprint-v3-S3-design.md, preprint-v3-S5-confirmatory.md incl. Tables 9-32 and 29b, preprint-v3-S6-discussion.md, preprint-v3-appendix-D-ledger.md).

-->

## Abstract

Claims that language models can stand in for survey respondents are rarely tested against a regression on the same input. We ran such tests with a tuned regression as a registered rival and with targets sealed until all forecasts were committed. On sealed samples from a public personality archive (1,600 people; 800 for the in-context and 27B models), no prompted, in-context or fine-tuned model beat a cross-validated ridge on identical answers; prompted models were worth 10–20 surveyed people, an upper bound because it is measured against the item mean and the frozen ridge. On the sealed 2024 General Social Survey, a logistic regression on a 14-attribute persona beat all four models. In the released Twin-2K-500 digital twins, all 13 specifications were less accurate than the person's earlier answer, which was in their own prompt. On ANES 2024, the home data of silicon samples, a regression on the same 12-attribute persona beat each of four registered open-weight models and a nine-model ensemble; GPT-6.2, run through the ChatGPT website on 200 people, was level with it (−0.003 [−0.014, +0.009] in Brier score; registered verdict: insufficient precision). One hybrid beat a cohort model in a registered, sealed test and again on new reserve people, but only because the frozen baseline was under-regularised; with a tuned penalty the advantage reversed (post hoc). In another role the models helped: their judged item correlations, used as a prior, let 50 people forecast personality answers about as well as a tuned ridge on 100 (−0.026 [−0.038, −0.016] in mean squared error, sealed), but the same prior failed on opinions. Sealing and replication protect against chance, not against a weak rival.

## 1 Introduction

Language models are used as stand-ins for survey respondents: as "silicon samples" conditioned on a demographic persona [@argyle2023silicon], as agents built from interviews [@park2024generative] and as digital twins built from a person's earlier answers [@toubia2025twin]. Critics show that such samples vary too little and depend on wording and configuration [@bisbee2024synthetic; @santurkar2023opinions; @cummins2026flexibility]. Both sides usually leave out the rival a survey researcher already has. Whoever holds some of a person's answers, and other people's answers to all items, can fit a regression on exactly the input the language model receives.

Parts of our respondent result have been anticipated. Ahn et al. find that the plain item mean scores higher than the released language-model predictions in all four data sets they study; they report a ridge regression only "as a reference for the signal in the records when such answers are available, not as a competitor on the same information" [@ahn2026itemmean]. Toubia et al. report test–retest agreement (82%) alongside twin accuracy (72%) and random guessing (59%) in Twin-2K-500, treating test–retest as a ceiling [@toubia2025twin]. Other comparisons pit fine-tuned models against matrix factorisation and graph models [@suh2026graph], in-context imputation against multiple imputation [@holtdirk2026imputation], or personal adapters against other language models only [@li2026aplaud]. None makes a tuned regression on identical input a registered rival with sealed targets.

We ask a narrow question under strict conditions: with the same input, does a language model beat a tuned regression, and if not, how many surveyed people is it worth? Our contributions are:

- **A registered regression rival on identical input, across four data sources.** On a personality archive, the General Social Survey and the American National Election Studies, targets stayed sealed in code until the forecasts were committed; on Twin-2K-500 we registered a re-analysis of the released twins before comparing any twin with any rival. Every open-weight model, and every released twin, lost to a regression on the same input; the one closed model we ran ourselves, GPT-6.2, was level with it on ANES (Section 3).
- **A documented false win.** A hybrid of a prompted model and a small cohort beat the cohort model in a registered test on new people and again on a second questionnaire. The win was an artefact of the frozen, under-regularised baseline: with a cross-validated penalty it reversed (Section 4).
- **Language models as structure priors.** The models' judged item correlations, used as a prior for a Gaussian regression, made 50 respondents worth about 100 on personality items in a sealed test, but failed in a second sealed test on politically shifting opinions (Section 5).

## 2 Protocol

**Data.** *Personality.* The IPIP-FFM archive of the Open-Source Psychometrics Project (1,015,341 records) holds answers to the 50 IPIP Big-Five markers on a 1–5 scale [@goldberg1992markers]. The input is a person's 20 answers on two domains, either Extraversion and Agreeableness or Emotional Stability and Openness; each person is scored with both histories, and the target is their ten Conscientiousness answers. The cohort is 2,000 open respondents (IPIP-4). The sealed sample, IPIP-5, comes from a separate lottery over the same archive: 1,600 test people and a reserve of 4,317, used later in fixed blocks of 800 for further registered tests. A second questionnaire, the 100 Nuances of Personality items (100NP; 188 cohort and 245 test people, retest targets), was already open [@henry2025nuances; @henry2021nuancesdata]. *Opinions.* In the General Social Survey (GSS), the 2021–2022 respondents form the cohort (4,755) and the 2024 wave (809 complete respondents) the sealed test. *Digital twins.* Twin-2K-500 surveyed 2,058 people in four waves; its authors released the wave-4 answers of twins built from waves 1–3 in 13 specifications, including GPT-4.1, GPT-4.1-mini and Gemini-2.5-Flash [@toubia2025twin]. *ANES 2024.* The 2024 American National Election Studies, public release of 19 May 2026; the comparison was registered as amendment v3.41 before any model call and before any test answer was read (Section 3.4).

**Sealing.** Access to sealed data is split in code. A history loader returns only the input columns. The target loader raises an error until a predictions manifest has been committed that lists every approach in the plan, each with the SHA-256 digest of its forecasts or marked "not tested" with a dated reason. Every hypothesis, decision rule and forecast of the outcome was committed before the data it governs were read; later changes are separate amendments, each labelled with what had been seen when it was written. The plans, manifests, code and history are public at https://github.com/yafufig/adaption, and the plans, manifests, code and aggregate results were deposited with an external timestamp on Zenodo on 10 December 2026 (https://doi.org/10.5281/zenodo.25036400). The seal is procedural: the archives are public, and the models may have seen them in pre-training.

**Rival hierarchy.** *P1*, the cohort item mean, ignores the person. *P4*, a ridge regression on the 20 standardised answers with penalty α = 30 fixed in the plan without tuning, was the registered benchmark of the first verdicts. *P4-CV* is the same ridge with the penalty chosen by five-fold cross-validation inside whichever cohort it is fitted on; with 2,000 people it selects α = 300. It was registered as a qualifier and is the rival of all later tests. For the GSS the rival is a per-item multinomial logistic regression on the one-hot persona with the penalty chosen by cohort cross-validation. For Twin-2K-500 the rivals are the population mean, the person's own earlier answer, a regression toward the mean (a + b · earlier answer) and a ridge on all earlier answers. After the main tests we added stronger cohort rivals post hoc: a proportional-odds ordinal model, factor analysis, probabilistic PCA and gradient-boosted trees (Section 5).

**Metrics.** On personality items the error is the mean squared error (MSE) over ten items and two histories, with the person as the unit; on the GSS it is the Brier score over the response options. Differences are approach minus rival, so a positive value means the language model is less accurate. Intervals are 95% paired bootstrap intervals over people (10,000 draws), joint with cohort subsamples where these are drawn (200 per size). A hypothesis is confirmed when its interval bound clears the registered threshold; refutation requires the bound and a one-sided Holm-corrected p-value [@holm1979simple]. The *worth in people* N\* of an approach is the smallest cohort size on the registered grid at which the better of P1 and P4, trained on 200 random subsamples of that size, matches the approach's MSE. N\*₀ applies to approaches that use no cohort answers; N\*_trained applies to models trained on the 2,000-person cohort and is bounded above by it. *Level* is the part of the loss that disappears when an approach's item means are replaced by the cohort's.

## 3 Language models as respondents

### 3.1 Personality items

Four hosted open-weight models (Qwen3.5-397B, DeepSeek-V4-Flash, GLM-5.2, Gemma-4-31B) received the 20 answers as text and returned a probability for each rating of each target item; the forecast is the mean of that distribution. In a second arm, the same models also saw 50 complete cohort rows in the prompt. Pooled readers from 2B to 27B parameters were fine-tuned with LoRA on the 2,000 cohort members.

**Table 1.** Sealed IPIP-5 sample. Differences in MSE to the frozen and to the tuned ridge, both fitted on 2,000 people. Worth in people on the registered grid: N\*₀ for prompted and in-context models, N\*_trained (bounded by the 2,000-person cohort) for fine-tuned models.

| Approach | People | Minus frozen ridge P4 [95% CI] | Minus tuned ridge P4-CV [95% CI] | Worth in people |
|---|---:|---:|---:|---:|
| Prompted GLM-5.2 | 1,600 | +0.1622 [+0.1427, +0.1816] | +0.1667 [+0.1486, +0.1848] | 20 |
| Prompted Qwen3.5-397B | 1,600 | +0.2758 [+0.2450, +0.3066] | +0.2803 [+0.2505, +0.3100] | 10 |
| Prompted DeepSeek-V4-Flash | 1,600 | +0.2922 [+0.2696, +0.3151] | +0.2967 [+0.2753, +0.3186] | 10 |
| Prompted Gemma-4-31B | 1,600 | +0.3004 [+0.2795, +0.3214] | +0.3049 [+0.2849, +0.3250] | 10 |
| In context, Gemma-4-31B (best of four) | 800 | +0.1717 [+0.1455, +0.1984] | +0.1777 [+0.1535, +0.2027] | 20 |
| Fine-tuned Qwen3.5-9B | 1,600 | +0.0177 [+0.0076, +0.0276] | +0.0222 [+0.0135, +0.0308] | 1,000 |
| Fine-tuned Qwen3.6-27B | 800 | +0.0098 [−0.0035, +0.0231] | +0.0159 [+0.0041, +0.0272] | 2,000 |

Every registered comparison with the ridge went against the language model (H1, H11a and H12a confirmed). The prompted models were worth N\*₀ = 10–20 people (H4 confirmed), and between 0.44 and 0.73 of their loss to the frozen ridge was level: they misjudged the average answer to an item, whatever the person. Fifty cohort rows in the prompt did not bring any model near the ridge; the other three in-context models trailed it by +0.2755 to +0.2853. Stacking a prompted model onto the ridge added nothing (H10b confirmed). Fine-tuning removed the level error and nearly closed the gap: the 27B reader was not distinguished from the frozen ridge but was behind the tuned one. Its worth is bounded by the cohort it was trained on, so it measures cohort efficiency rather than added knowledge. A twin of the 9B reader trained on permuted histories lost much of its item pairing (+0.0535 [+0.0412, +0.0661]), so the readers learned it from the cohort's histories.

Two later registered tests on new sealed reserve people closed the obvious escapes. When the cohort's item averages were printed in the prompt, all four models were less accurate than those averages, by 0.08 to 0.15 (H19 refuted, against our forecast). With reasoning and an instruction to start from the averages, three models came within 0.013–0.022 scale points of them but were not distinguishable from the item mean and stayed behind the tuned ridge by 0.061 to 0.083. On two other target traits, Agreeableness and Emotional stability, where the person signal is larger, the tuned ridge was ahead in all eight model × trait cells, by +0.29 to +0.45, and every model was also behind the item means (H24 confirmed).

### 3.2 Published digital twins (Twin-2K-500)

The registered re-analysis covers wave-4 answers on 78 numeric columns from 54 questions, with rivals cross-fitted over five folds of people that never use a person's own wave-4 answer. Our accuracy for the text-persona GPT-4.1-mini twin, 0.710, is close to the published 0.717. In the registered comparison, the regression toward the mean and the ridge on all earlier answers were ahead of all 13 specifications on both absolute and squared error. Because a twin gives one concrete answer, an internal review asked for rivals that also give one allowed answer; Table 2 reports that comparison (post hoc), with each specification scored on all of its people (999 to 2,056).

**Table 2.** Twin-2K-500 by block. Binary: share of exact matches (higher is better). Ordinal and continuous: mean absolute error on a 0–1 scale (lower is better). Range over the 13 twin specifications.

| Block (columns) | Twins (13) | Most common answer or median | Copy of earlier answer | Rounded regression toward the mean |
|---|---:|---:|---:|---:|
| Binary choices (44) | 0.520–0.712 | 0.570 | 0.837 | 0.837 |
| Ordinal ratings (21) | 0.214–0.272 | 0.229 | 0.135 | 0.139 |
| Continuous estimates and prices (13) | 0.181–0.269 | 0.165 | 0.143 | 0.134 |

Copying the earlier answer and the rounded regression toward the mean beat all 13 twins in every block, with all 95% intervals excluding zero. On binary choices 11 of the 13 twins beat the most common answer, which is why the comparison with random guessing looked favourable; on continuous estimates and prices the median of other people beat all 13. The best twin, GPT-4.1 with a JSON persona, beat the demographics-only twin, so it captured something about the person, but the earlier answer in its own prompt, copied unchanged, was more accurate than what it produced. Wave 4 repeats earlier questions, so the earlier answer is a strong predictor; the twins had it too. We scored the authors' released answers and built no twins ourselves.

### 3.3 Opinions in the General Social Survey

The silicon-sample literature concerns opinions. We used the persona of that literature, 14 attributes including age, sex, race, religion, political views and party identification [cf. @argyle2023silicon]. The four models forecast six opinions, each with three options: the death penalty for murder, a police permit for guns, and spending on science, childcare, Social Security and highways. All 3,236 model answers were valid.

**Table 3.** GSS 2024, 809 sealed people. Brier score over the response options (lower is better). The cohort model is the logistic regression on the same persona (H28: language model minus cohort model).

| Method | Brier | Minus cohort model [95% CI] |
|---|---:|---:|
| Cohort model (4,755 people) | 0.4718 | — |
| Cohort model fitted on 50 people | 0.4907 | +0.019 |
| GLM-5.2 | 0.4979 | +0.0261 [+0.0192, +0.0331] |
| Cohort marginals | 0.5101 | +0.038 |
| DeepSeek-V4-Flash | 0.5165 | +0.0446 [+0.0359, +0.0534] |
| Qwen3.5-397B | 0.5198 | +0.0480 [+0.0399, +0.0559] |
| Gemma-4-31B | 0.5455 | +0.0737 [+0.0641, +0.0831] |

H28 was confirmed for all four models, and a cohort model fitted on 50 people was also ahead of each of them (descriptive). Only GLM-5.2 beat the cohort marginals (H29); we had forecast at least two. On questions tied to ideology the models knew something real: all four beat the marginals on the death penalty. On most spending questions they were behind the marginals, the level error seen for personality items. Because silicon-sample claims concern distributions and subgroup patterns rather than individuals, we also scored those (post hoc): the cohort model's predicted answer distributions were off by a total variation distance of 0.037, against 0.066 to 0.159 for the models; within the nine party × ideology cells, 0.054 against 0.091 to 0.173; and its error in the Republican–Democrat difference was 0.025, against 0.047 to 0.138.

### 3.4 ANES 2024 (v3.41)

ANES is the data of the original silicon-sample study [@argyle2023silicon] and had not been opened in this project. We split the fresh 2024 cross-section that answered every item (1,769 people) into a sealed test of 800 and a cohort of 969. The persona has 12 pre-election attributes (demographics, religion, party identification, ideology, attention to politics); the targets are the presidential vote and six opinions (death penalty, abortion, guns, immigration, health-care spending, size of government). All nine open-weight models answered all 800 people. GPT-6.2 answered the first 200 through the ChatGPT website, one temporary chat and one attempt per person (193 valid).

**Table 4.** ANES 2024, Brier score over seven targets (lower is better). COH 0.457 (969 people), COH on 50 people 0.493, cohort marginals 0.596. Differences above zero mean the model is less accurate.

| Model | Minus COH | Minus COH on 50 people |
|---|---:|---:|
| GLM-5.2 | +0.014 [+0.008, +0.020] | −0.022 [−0.030, −0.014] |
| DeepSeek-V4-Flash | +0.028 [+0.021, +0.034] | −0.008 [−0.015, −0.002] |
| Gemma-4-31B | +0.037 [+0.029, +0.045] | +0.001 [−0.008, +0.011] |
| Qwen3.5-397B | +0.037 [+0.029, +0.046] | +0.001 [−0.009, +0.012] |
| Nine-model ensemble | +0.021 [+0.014, +0.028] | −0.015 [−0.023, −0.007] |
| GPT-6.2 (web, 200 people) | −0.003 [−0.014, +0.009] | −0.031 [−0.045, −0.017] |

The regression beat each registered open-weight model (H41, 4 of 4) and the nine-model ensemble (H42). GPT-6.2 was level with it (H43, insufficient precision): the strongest closed model we could run matched a regression on about a thousand respondents of the same survey and beat one on 50. Here, unlike in the GSS, several open models also beat the 50-person regression. Vote, which party identification nearly determines, is the item where both COH and the best model do best. The models put Harris at 0.51–0.53 of the vote against a true 0.57 (COH 0.58), a level error of the kind seen on personality items. The GPT-6.2 arm ran through a consumer interface, so its temperature and system prompt were not ours to set. Two post hoc checks on the same 200 people (`anes-v341-posthoc.json`): GPT-6.2 was more accurate than the best open model, GLM-5.2 (−0.016 [−0.025, −0.007]), and without the vote item it remained level with COH (−0.006 [−0.019, +0.006]), so the tie does not rest on recalling the election result.


### 3.5 The exchange rate across surveys

The worth-in-people scale puts the three surveys on one axis (Figure 2). For each model, N\* is the number of surveyed people a regression on the same persona needs to reach the model's accuracy, interpolated on a log scale from regressions fitted to subsamples of the cohort. On personality items the prompted models were worth 10–20 people (registered, Section 3.1). On GSS 2024 opinions three of four models were worth at most 20 people and GLM-5.2 about 24. On ANES 2024 the open-weight models were worth from at most 20 to 143 people (GLM-5.2), their mean 96, and GPT-6.2 more than the whole 969-person cohort, whose curve flattens above about 400 people. The GSS and ANES values were computed after the registered runs and are descriptive.

![Exchange rate by survey](../figures/fig-exchange-rate.png)

**Figure 2.** Exchange rate N\* by survey (log scale). Gray: open-weight models (hollow = censored at the edge of the cohort grid). Blue diamond: mean of nine models. Orange arrow: GPT-6.2 through the ChatGPT website on 200 people, beyond the full cohort. ANES and GSS values are post hoc; the IPIP values are the registered grid (H4). A numpy-only implementation, `nstar.py`, with a self-test, is in the companion repository so that any silicon-sample study can report its own N\*.

Where do the models lose? On ANES the open models' loss is concentrated on items where opinions vary within a party. GLM-5.2 was level with COH on the vote, the death penalty, health spending and the size of government, but behind it on immigration (+0.047 [+0.031, +0.062]), abortion (+0.030) and guns (+0.024). By group, its loss was largest for people who had not thought about their ideology (+0.030 [+0.010, +0.051]), Republicans (+0.023) and people aged 65 and over (+0.022), and smallest for Black respondents and people under 35 (both level with COH). GPT-6.2 was level with COH on every item (`anes-breakdown.json`; post hoc). The pattern fits the flattening found in the group-swap test (full preprint, Section 5.23): models reproduce what is typical of a group and miss the spread within it.

A registered test of this exchange rate, with N\* forecast before the data were opened, is running on nine unread GSS 2024 spending items (amendment v3.44): [pending].

**Neither averaging nor reasoning closed the respondent gap.** On the last 317 sealed reserve people (v3.38), the mean of nine hosted models was behind the tuned ridge (+0.099 [+0.060, +0.138]; H35 refuted) and behind the item means, though better than its best member. Three models that reasoned at high effort (up to 32,000 tokens) were all behind the ridge (+0.163 to +0.321; H36 refuted), and reasoning was level with no reasoning for two of them and worse for Qwen3.5-397B (+0.121 [+0.036, +0.209]).

## 4 A replicated win against a weak rival

H16, registered before the sealed sample was opened, asked whether a prompted model recalibrated on a very small cohort (N ≤ 20) beats the cohort; it ended with insufficient precision. After unsealing, one row of the descriptive table stood out: Gemma-4-31B, its forecasts linearly recalibrated on N cohort members with a shrunken slope, was more accurate than the better of the item mean and the frozen ridge fitted on as many people, at N = 50 to 200. Since the row was found after the targets had been read, we registered one test, H16-G, on the first 800 reserve people, with N = 100 as the primary size and the envelope min(P1, P4) as the rival. It was confirmed: −0.0186 [−0.0319, −0.0039]. A second registered test transported it to 100NP, a different questionnaire with retest targets on 245 people, already open but untouched by this method. It was confirmed again: −0.0338 [−0.0487, −0.0100].

The 100NP plan also contained a pre-registered sensitivity analysis with a tuned, wider cohort envelope (adding keyed domain scores, a factor model and P4-CV, with the penalty tuned inside each subsample). There the point estimate changed sign: +0.0147 [−0.0003, +0.0309]. The interval covers zero, so this reversal alone shows only that the gain is not established against the stronger rivals. We then ran the same tuned comparison on the reserve and on the sample where the row was found. This is **post hoc**: those targets were open and the 100NP result was known, although the rule for reading it was fixed before the calculation.

![Cohort curves with frozen and tuned penalty](../figures/short-fig1-weak-rival.png)

**Figure 1.** The apparent win depends on the baseline. MSE (median over 200 cohort subsamples) at cohort sizes 50, 100 and 200. Recalibrated Gemma is below the item mean and the ridge with the frozen penalty, and above the ridge with a tuned penalty. The vertical axis does not start at zero.

**Table 5.** Recalibrated Gemma-4-31B minus the cohort envelope on the reserve sample (800 people). The tuned comparison is post hoc (v3.23).

| Cohort size N | Minus frozen envelope [95% CI] | Minus tuned envelope [95% CI] | MSE hybrid | MSE P4 (α = 30) | MSE P4-CV |
|---:|---:|---:|---:|---:|---:|
| 50 | −0.0097 [−0.0250, +0.0054] | +0.0073 [−0.0021, +0.0187] | 1.4241 | 1.5110 | 1.4192 |
| 100 | −0.0186 [−0.0319, −0.0039] | +0.0126 [+0.0032, +0.0226] | 1.4051 | 1.4683 | 1.3925 |
| 200 | −0.0200 [−0.0302, −0.0064] | +0.0250 [+0.0147, +0.0350] | 1.3953 | 1.4234 | 1.3703 |

With the tuned envelope, the gain reversed at N = 100 and 200 on the reserve, and at N = 50, 100 and 200 on the sample where the finding was selected (+0.0146 [+0.0072, +0.0209] at N = 100). At N = 50 on the reserve the reversal is not significant: the interval covers zero. The last columns show why. With 100 people and 20 predictors, a penalty of 30 is far too weak: the frozen ridge (1.4683) is worse than ignoring the person altogether (the item mean, 1.4237), so the registered envelope amounted to little more than the item mean. Cross-validation brings the ridge to 1.3925, below the hybrid's 1.4051. The same penalty did almost no harm with 2,000 people, where tuning gains about 0.005. We knew from exploration that α = 30 was under-regularised there, kept it as the registered benchmark and reported the tuned ridge beside it; we did not ask what it does with 100 people, which is where H16-G was run. Both registered verdicts stand as registered, because their rules named the original envelope; their substantive reading does not survive. The same weakness makes N\* values on the original envelope upper bounds at small N.

Might the model still add something to a tuned regression? We registered that question on 800 further sealed people: at N = 50, Gemma's ten forecasts given to the tuned ridge as additional predictors made it slightly less accurate, by +0.0052 [+0.0002, +0.0134] (H21 refuted). The harm is small; the safe reading is that there is no gain.

Replication did not catch the error. The hypothesis was registered, the people were new, the forecasts were sealed, the effect was confirmed and it carried over to another questionnaire. Each of these steps asks whether a difference is real. What caught the problem was the one registered step that asked whether the rival was fair. The lesson is familiar from information retrieval, recommender systems and language modelling [@armstrong2009improvements; @lin2019neuralhype; @dacrema2019progress; @melis2018state]; here it survived sealing and replication. Three practices would have prevented it: register a tuning procedure for the baseline rather than a constant, and apply it at every sample size where the baseline is used; plot the baseline against the trivial predictor, since a regression worse than the item mean is a warning about the regression; and after a language-model win, spend the next test on a stronger rival before spending it on more people.

## 5 Language models as structure priors

The respondent failure concerns the person, not the questionnaire. In exploratory work the four hosted models judged how each of the 1,225 pairs of IPIP items correlates in the population, and their judgments agreed well with human data; recovering item correlations from text has been shown before [@hommel2025surveybot]. Using language models to elicit priors for statistical models has also been proposed [@choi2022lmpriors; @requeima2024llmprocesses; @selby2025experts; @capstick2024autoelicit]. We test that role against a tuned regression on sealed survey data.

**Method.** The four models' judged correlations are averaged and attenuated by a factor κ ∈ {0.25, 0.5, 0.75, 1}, chosen by five-fold cross-validation inside the N cohort people, because the judged correlations are too strong (mean |r| 0.19 against 0.135 in people). The means and standard deviations come from the N people, and the forecast is the Gaussian conditional mean of the targets given the 20 history answers. No model sees any person. A first version, shrinking the sample covariance toward the judged correlations, lost to the tuned ridge at every N on open data. The attenuated version, the κ grid and the primary size N = 50 were chosen after seeing open test people. We then registered one test (H26) on the last 800 sealed reserve people against P4-CV fitted on the same N people.

**Table 6.** Language-model correlations as a prior, 800 sealed people. Median MSE over 200 cohort subsamples; the difference is the median paired difference, prior minus P4-CV on the same people, with 95% intervals over people and subsamples. P4-CV on all 2,000 cohort members reaches 1.3158.

| N | Item mean P1 | Tuned ridge P4-CV | Prior | Prior minus P4-CV [95% CI] | Share of subsamples better |
|---:|---:|---:|---:|---:|---:|
| 20 | 1.4559 | 1.4583 | 1.4151 | −0.0416 [−0.0560, −0.0304] | 0.94 |
| 50 | 1.4212 | 1.4045 | 1.3746 | −0.0265 [−0.0378, −0.0160] | 0.98 |
| 100 | 1.4108 | 1.3760 | 1.3625 | −0.0128 [−0.0229, −0.0034] | 0.95 |
| 200 | 1.4047 | 1.3528 | 1.3545 | +0.0017 [−0.0071, +0.0119] | 0.40 |

H26 was confirmed: at N = 50 the prior was ahead of the tuned ridge on the same people by −0.026 [−0.038, −0.016]. Fifty people with the prior forecast about as well as a tuned ridge on 100 (1.3746 against 1.3760). The gain is modest in absolute terms, shrinks as the cohort grows and is gone at 200, as forecast. The published scoring key cannot play this role, because it relates items only within a domain. Since IPIP correlations are widely published, we registered the unchanged method on 100NP (H27), where the four models judged the 1,225 pairs anew: the prior was ahead of the tuned ridge at N = 50 by −0.0380 [−0.0532, −0.0226], in 99% of subsamples. This argues against simple recall of published IPIP correlations, though the models may have seen text close to the 100NP items.

**Is it the language model, or any structure? (post hoc)** With the same estimator, the same people and a wider attenuation grid that can switch a prior off, data-only priors estimated from the N people inside each cross-validation fold (Ledoit–Wolf, a two-factor model, keyed domain blocks) reached about the level of the tuned ridge, and none reached the language-model prior; the narrowest margin was Ledoit–Wolf, +0.024 [+0.015, +0.034] on IPIP and +0.038 [+0.023, +0.054] on 100NP at N = 50. A sentence-embedding prior from the item texts also fell short. A real correlation table did better: correlations from 1,600 separate IPIP respondents beat the language-model prior by 0.034 [0.021, 0.047]. The prior's niche is therefore a questionnaire for which no large correlation table exists.

**Stronger cohort rivals (post hoc).** On the open IPIP-4 test people we added a proportional-odds ordinal model, factor analysis, probabilistic PCA and gradient-boosted trees, each fitted and tuned on the same N people (Table 29b of the full preprint). None beat the tuned ridge at any size; the ordinal model came closest (+0.015 at N = 50) and tied it at 2,000, so the prior's advantage at N ≤ 100 (−0.021 [−0.032, −0.014] at N = 50) holds against all of them. It ends at about N = 200, and with the full cohort the prior is worse than the tuned ridge (+0.042 [+0.032, +0.053] at N = 2,000), so the prior is a small-cohort tool. This check favours the prior, because its method and N = 50 were chosen on these same people, and some rivals may be under-tuned.

**A sealed failure on opinions.** A second sealed test applied the frozen method to the GSS (H30). Eight items on political views, party identification, religion and the role of government formed the history; the targets were confidence in eight institutions; the cohort pool was 4,312 respondents from 2021–2022 and the test 1,788 respondents from 2024. H30 was refuted: at N = 50 the prior was behind the tuned ridge by +0.0171 [+0.0147, +0.0201], at about the level of the item means, and a data-only Ledoit–Wolf prior tied the ridge. We had forecast a confirmation. On the 2021–2022 cohort, the models' judged correlations agreed with the cohort's within the history block (r = 0.91 across pairs) but not between history and targets (r = 0.15). In that cohort, conservatives had less confidence in the executive branch, the press and science but more in the military and business, while the models judged weak, same-signed links (mean |r| 0.07 against 0.14). These measurements are consistent with a prior that helps where a questionnaire's structure is stable and fails where it depends on the political moment; they do not establish that mechanism. Naming the period and its polarisation in the prompt made the prior worse, not better (+0.024 at N = 50; post hoc).

**Robustness across models (descriptive).** On the personality items, the prior from each of nine hosted models was ahead of the tuned ridge at N = 50 in point estimate (−0.009 to −0.026), and eight of the nine intervals exclude zero.



## 6 Related work, limitations and conclusion

**Related work.** Our respondent results extend Ahn et al. [@ahn2026itemmean], who show the item mean beating released language-model predictions, by making a tuned regression on identical input the registered rival, and they turn Twin-2K-500's test–retest ceiling [@toubia2025twin] into a rival. They are consistent with critiques of silicon sampling [@bisbee2024synthetic; @santurkar2023opinions; @dominguezolmedo2024questioning] and with work that compares fine-tuned language models with matrix-factorisation and graph models for survey prediction [@suh2026graph]. The prior result connects language-model prior elicitation [@choi2022lmpriors; @requeima2024llmprocesses; @capstick2024autoelicit] with text-based recovery of item correlations [@hommel2025surveybot; @wulff2025incommensurability]. The same caution applies where language models play users in safety evaluations: recent evaluations of manipulation risk test models partly against simulated users [@wynne2026manipulation]. Our GSS results suggest checking such simulated users against a cohort model on the same attributes before reading rates measured on them as rates for real people.

**Limitations.** Our own tests used open-weight models; closed models enter only through the released Twin-2K-500 answers and one GPT-6.2 arm on 200 ANES people, run through a consumer interface. The models were run with a small number of prompts; other wordings could score differently. The personality results concern one public archive of online volunteers and two questionnaires, and the opinion data are U.S. surveys. The archives are public, so pre-training exposure cannot be excluded, and our leakage control cannot detect it. The tuned rival was fitted down to N = 20 in the tests above; below that we make no claim. The prior's method and primary size were chosen on open data and have one sealed confirmation and one sealed failure. The study had a single author; AI coding agents wrote most of the code, drafted text and operated the sealing procedure under the author's direction, and internal reviews are not independent peer review.

**Conclusion.** As respondents, every open-weight model we ran and every released digital twin lost to a regression on the same input, on personality items and on opinions; without a cohort the prompted models were worth about 10 to 20 surveyed people. The exception points to where the bar is moving: on ANES, GPT-6.2 was level with a regression trained on 969 respondents of the same survey, and it stayed level when the vote, a public event it may have read about, was left out. The regression is therefore not a fixed verdict against language models but the bar any such claim should clear, and the worth-in-people scale says how close a model comes. As priors on a questionnaire's structure, they made 50 respondents worth about 100 on personality items, but not on opinions whose structure shifts with politics. The one apparent win of a language model over a cohort survived registration, sealing and replication, and failed against a tuned baseline. A language-model claim about survey respondents should first beat the regression.

## Appendix pointers

The full preprint contains material not repeated here:

- **Hypothesis ledger** (Appendix D): every registered hypothesis with its data, sealing status and outcome; of 51 tests run, 37 used sealed targets.
- **Full design and verdict tables** (Sections 3 and 5): all 18 original hypotheses, the plan amendments with what had been seen when each was written, the level/deviation decomposition, the pairing contrast and its calibration on synthetic nulls, and the exchange-rate tables.
- **Exploratory analyses** (Section 4): open-data development, item-kernel alignment and the representation analyses.
- **LoRA readers and personal adapters** (Appendix A), and direct English Adaptive Data runs (Appendix C).
- **Image audits** (Appendix B), including table-to-picture encodings read by vision models and text-to-image audits of survey profiles.
- **Stereotype tests** (Sections 5.21–5.23): registered tests of how models imagine hidden demographics and how they render group differences. These are reported separately and are not part of this paper's claims.
