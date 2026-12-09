<!--
Short version of the preprint. Every number is taken from the full version (S5 Tables 9, 12, 13, 18-22) and its result files.
-->

## Abstract

Can a language model replace part of a survey sample? We predicted ten Conscientiousness answers of a person from 20 other answers, and compared language models with a ridge regression fitted on 2,000 respondents. Hypotheses and forecasts for 1,600 people were committed before their answers were read. No language-model approach beat the ridge. Prompted models were worth 10–20 surveyed people; models fine-tuned on the 2,000 respondents came close without passing it. One combination seemed to win. Gemma-4-31B, recalibrated on 100 people, beat a cohort model of that size in a registered test on 800 new people (MSE −0.019 [−0.032, −0.004]) and again on a second questionnaire. The win came from our baseline: its penalty was frozen at a value too weak for 100 people, and with a cross-validated penalty the cohort model won (+0.013 [+0.003, +0.023], post hoc). Given the averages they misjudge, prompted models were still less accurate than those averages on 800 further sealed people; with reasoning they copied them and added nothing about the person. For Agreeableness and Emotional stability, on 800 more people, the ridge won all eight comparisons. In the published Twin-2K-500 digital twins (13 specifications, including GPT-4.1 and Gemini-2.5-Flash), a regression toward the mean on each person's earlier answers beat every twin, and the population mean beat every twin on squared error. Replication on new people protects against chance, but not against a weak rival. We recommend that claims about simulated respondents be tested against the item mean and a tuned regression on the same input.

## 1 Introduction

Language models are used as stand-ins for survey respondents, as "silicon samples" [@argyle2023silicon], as agents built from interviews [@park2024generative] and as digital twins built from earlier answers [@toubia2025twin]. Critics show that such samples vary too little and depend on wording and configuration [@bisbee2024synthetic; @cummins2026flexibility]. Both sides often leave out the alternative that a survey researcher already has. Someone who holds a person's answers to some items, and other people's answers to all items, can fit a regression.

The closest earlier study found that the plain average answer to an item is more accurate than the released language-model predictions in four data sets, and reported ridge only as a reference [@ahn2026itemmean]. Others compare fine-tuned models with matrix factorisation and graph models [@suh2026graph], in-context models with multiple imputation [@holtdirk2026imputation], or personal adapters with other language models only [@li2026aplaud]. We ask a narrower question under stricter conditions: with the same 20 answers as input, how many surveyed people is a language model worth?

This paper reports four results. First, in a sealed test, no language-model approach beat a ridge regression on the same input. Second, one hybrid did appear to beat the cohort, in a registered test that replicated, and the advantage disappeared when we tuned the baseline. Third, prompted models stay less accurate than the averages of the cohort even when these averages are in the prompt. The first result also holds for two other target traits. Fourth, the same holds for the published digital twins of Twin-2K-500, including GPT-4.1 and Gemini-2.5-Flash: a regression toward the mean on each person's earlier answers beats all 13 released specifications, a comparison the benchmark did not report. The full version of the preprint documents all 18 original hypotheses, the calibration of the instruments, the exploratory analyses and every plan amendment.

## 2 Design

**Data and task.** The data are public answers to the 50-item IPIP Big Five markers [@goldberg1992markers], on a scale from 1 to 5. The input is a person's 20 answers on two domains, either Extraversion and Agreeableness or Emotional Stability and Openness (Intellect); each person is scored with both histories. The target is the ten Conscientiousness items. The cohort is 2,000 other people who answered all items.

**Sealed samples.** The first sealed sample has 1,600 people. A reserve of 4,317 people was drawn at the same time. We used four blocks of 800 of them, in a fixed order, for later registered tests. For every block, the code refused to load target answers until a file with the hashes of all forecasts had been committed. The plan, its amendments and the forecasts are git commits, not entries in an external registry.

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

**Table 2.** Recalibrated Gemma-4-31B minus the cohort model on the reserve sample (800 people). The tuned comparison takes the best of five cohort models, including the tuned ridge; it was computed post hoc, after the registered verdict, with its rule fixed before the calculation.

| Cohort size N | Minus original baseline [95% CI] | Minus tuned baseline [95% CI] |
|---:|---:|---:|
| 50 | −0.0097 [−0.0250, +0.0054] | +0.0073 [−0.0021, +0.0187] |
| 100 | −0.0186 [−0.0319, −0.0039] | +0.0126 [+0.0032, +0.0226] |
| 200 | −0.0200 [−0.0302, −0.0064] | +0.0250 [+0.0147, +0.0350] |

With the tuned baseline, the gain reversed (Table 2, Figure 1). With 100 people and 20 predictors, a penalty of 30 is far too weak. The frozen ridge (MSE 1.468) is then worse than ignoring the person altogether (1.424), so the original baseline amounted to little more than the item mean. Cross-validation brings the ridge to 1.392, below the hybrid's 1.405. The same penalty had done almost no harm with 2,000 people, where tuning gains about 0.005. We knew from exploration that it was under-regularised there, kept it as the registered benchmark and reported the tuned ridge beside it. We did not ask what the same penalty does with 100 people, which is where the hybrid test was run.

Replication alone did not catch the error. The hypothesis was registered, the people were new, the forecasts were sealed, the effect was confirmed, and it carried over to another questionnaire. All these steps ask whether a difference is real. What caught it was the one registered step that asked whether the rival was fair: a sensitivity analysis with a stronger cohort model. The lesson is familiar from information retrieval, recommender systems and language modelling [@armstrong2009improvements; @lin2019neuralhype; @dacrema2019progress; @melis2018state]; what is new is that it survived sealing and replication.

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

On the next 800 sealed people we told the models that the printed average is the best forecast for someone they know nothing about, and that they should move away from it only as far as the person's ratings justify. Without reasoning, all four were again less accurate than the averages, by 0.017 to 0.119. With reasoning (three models, 400 people), their mean forecasts came within 0.02 of the printed averages, and their error came close to the item mean: none was distinguishable from it (Qwen −0.016 [−0.037, +0.004]), and each remained behind the tuned ridge by 0.061 to 0.083. Once the models get the level right, they add nothing measurable about the person.

### 3.4 Other traits

Every test so far predicted Conscientiousness, the trait with the smallest person signal here. On the next 800 sealed people we asked the four prompted models, with the original prompt, to predict the ten Agreeableness items from the Extraversion and Conscientiousness answers, and the ten Emotional-stability items from the Conscientiousness and Openness answers. Neither history contains a target trait. The tuned ridge improves on the item mean by 0.143 and 0.191 here, against about 0.09 for Conscientiousness, so there is more to gain.

**Table 4.** Other target traits, 800 sealed people. Ranges over the four models.

| Target | Item mean MSE | Tuned ridge MSE | Models minus tuned ridge | Models minus item mean |
|---|---:|---:|---:|---:|
| Agreeableness | 1.3005 | 1.1575 | +0.294 to +0.448 | +0.151 to +0.305 |
| Emotional stability | 1.5836 | 1.3921 | +0.304 to +0.382 | +0.113 to +0.190 |

The registered hypothesis that the ridge is ahead was confirmed in all eight cells (every 95% lower bound above +0.25, Holm over eight), and every model was also behind the item mean, as we had forecast. A larger person signal did not help the models; their error in the item averages alone was about as large as the whole advantage of the ridge.

### 3.5 The published digital twins

Our own tests use one questionnaire and open-weight models. Twin-2K-500 is a public benchmark of digital twins: 2,058 people answered over 500 questions in three waves, and a fourth wave repeated heuristics-and-biases experiments and a pricing study [@toubia2025twin]. Its authors released the answers of twins built from each person's earlier answers in 13 specifications. These include GPT-4.1, GPT-4.1-mini and Gemini-2.5-Flash, with text, JSON or summarised personas, reasoning, and a GPT-4.1-mini fine-tuned on 500 people. The paper reports 72% accuracy for the twins, against 59% for random guessing and 82% for test–retest. It does not report the population mean or a regression on the same persona.

We registered a re-analysis before comparing any twin with any rival. Targets were the people's wave-4 answers on 78 numeric columns from 54 questions, each scaled to [0, 1] with the range of the earlier waves. Rivals were fitted by cross-fitting over people: the population mean of wave-4 answers, and a regression toward the mean, a + b · (the person's own earlier answer to the same question), fitted per question on the other folds. We also fitted a ridge on all of the person's earlier answers to these questions. The main comparison uses the 500 people present in all 13 specifications. Our accuracy for the text-persona GPT-4.1-mini twin, 71.0%, is close to the published 71.7%.

**Table 5.** Twin-2K-500, 500 people. Error differences above zero mean that the twin is less accurate. Accuracy is the paper's measure (1 − absolute error). Regression toward the mean has accuracy 0.779 and MSE 0.096; the population mean 0.635 and 0.168. Five specifications shown; all 13 are in the full version.

| Twin | Accuracy | MSE | Minus population mean, MSE | Minus regression to the mean, MSE | Minus regression to the mean, absolute error |
|---|---:|---:|---:|---:|---:|
| JSON persona, GPT-4.1 | 0.742 | 0.203 | +0.035 [+0.029, +0.041] | +0.107 [+0.101, +0.112] | +0.037 [+0.031, +0.043] |
| Text persona, GPT-4.1-mini | 0.710 | 0.232 | +0.065 [+0.059, +0.070] | +0.136 [+0.131, +0.142] | +0.069 [+0.063, +0.074] |
| Text persona, Gemini-2.5-Flash | 0.712 | 0.233 | +0.065 [+0.059, +0.071] | +0.137 [+0.131, +0.143] | +0.067 [+0.061, +0.074] |
| Text persona with reasoning, GPT-4.1-mini | 0.701 | 0.241 | +0.074 [+0.068, +0.080] | +0.145 [+0.139, +0.152] | +0.078 [+0.072, +0.085] |
| Fine-tuned GPT-4.1-mini | 0.623 | 0.321 | +0.153 [+0.144, +0.162] | +0.225 [+0.215, +0.234] | +0.156 [+0.147, +0.166] |

The regression toward the mean was more accurate than every one of the 13 twins, on the paper's own accuracy measure and on squared error. So was the ridge on the persona's answers. On squared error, even the population mean beat all 13. On absolute error, most twins beat the mean, which is why the comparison with random guessing looked favourable. The pattern is the same when each specification is scored on all of its own people (999 to 2,056). The best twin, GPT-4.1 with a JSON persona, captured more about the person than the twin built from demographics alone (accuracy 0.742 against 0.660). But a two-parameter regression on the person's earlier answer to the same question captured more still. A fine-tuned twin did worst of all.

### 3.6 What the models do know

The failure concerns the person, not the questionnaire. In an exploratory analysis we asked the four hosted models to judge how each of the 1,225 pairs of items correlates in the population. Their judgments agreed with human data better than the published scoring key did, on all three similarity measures we used, and the key alone already matched the information in about 40 to 110 respondents, depending on the measure. Recovering item correlations from text has been shown before [@hommel2025surveybot]. Knowing how items hang together did not turn into an accurate forecast of where a given person stands.

## 4 Discussion

On this task, we found no cohort size from 50 people up at which a language model was the better choice. With a cohort, a tuned regression was more accurate and cheaper. Without one, a prompted model gave what roughly ten to twenty respondents would give.

We think the second result travels further than the first. Frozen analysis plans are meant to prevent researchers from adjusting an analysis until it works. In our case the plan also froze a weak rival, and later tests inherited it. Sealed data and replication then made a misleading claim look better supported. Three practices would have prevented this. First, tune the baseline at every sample size at which it is used, inside the training data, and register the tuning procedure and not a constant. Second, plot the baseline against the trivial predictor. A regression that is worse than the item mean is a warning about the regression. Third, when a language model wins, spend the next test on a stronger rival before spending it on more people.

The third result has a practical side. A prompt is a poor place to enforce a known average. If the population averages are known, correcting the output by arithmetic is more reliable than asking the model to respect them.

**Limitations.** The sealed results concern one questionnaire, three target domains (two of them in a single registered test of prompted models) and volunteers from one public archive, which the models may have seen in training. The second questionnaire tests only the hybrid. The models were run with a small number of prompts; other wordings could score differently. The tuned comparison on the first two samples is post hoc. At cohort sizes below 50 we did not fit a tuned rival, so we make no claim there. The Twin-2K-500 re-analysis extends the result to another panel, to judgment and pricing questions and to closed models, but it uses the authors' released twin answers, not twins we built, and wave 4 repeats earlier questions, so a person's earlier answer is informative; the twins had that answer in their persona too. Stronger tabular or item-response models were not run; any that beat our ridge would widen the gap. Drawing the answers as pictures for eight independent vision models did not help either (full version, Appendix B.0). Plan, code and text were produced with AI coding agents, and the internal reviews are not independent peer review.

## Data, code and disclosure

The study uses public, anonymous archives; no new data were collected from people. Prompts contained questionnaire answers without names or other identifiers. Code, plan amendments, forecast hashes and aggregate results are in the companion repository, https://github.com/yafufig/text-vs-cohort-clean, with the full version of this preprint. Individual predictions and model outputs are not public. The commit history that shows the order of registration is in a private working repository, so readers cannot verify that order from the public files alone. AI coding agents, including Claude Code, wrote most of the code, drafted the text and operated the sealing procedure under the author's direction.
