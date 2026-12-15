# Part II — Every experiment of the main text, in full

This part reproduces, unshortened, Sections 3–5 of the main-text version: every data block (GSS, ANES, IPIP-NEO, Twin-2K-500), the exchange rates and their erratum, the survey estimators, the structure priors and the further analyses, with all tables and numbers. Section numbers and cross-references inside this part refer to this part's own numbering; withdrawn readings are marked where they occur and summarised in Part I, Section 8.

## 3 Language models as respondents

### 3.0 Overview: where the error sits, across all opinion blocks

Re-analysing the stored forecasts of all seven opinion blocks with one decomposition (`tree_decomp.py`, `tree-decomp-*.json`, `tree-decomp-summary.json`) gives a common picture before the block-by-block results. For each model we fixed its level per item by an oracle shift to the observed answer distribution, measured its partisan-gap error against the zero-gap marginals (structure skill = 1 − gap error / gap error of the marginals), and computed G − V within party × ideology cells.

**Table 0.** Two-tree decomposition by block (nine or four open-weight models; COH = persona regression on the full cohort).

| Block (items) | Share of each model's deficit to COH removed by fixing the item level: median [range] | Partisan structure skill: models / COH | G − V: models / COH |
|---|---|---|---|
| GSS opinions v3.33 (6) | 0.51 [0.38, 0.74] | 0.20–0.67 / 0.82 | −0.002–0.001 / 0.014 |
| GSS spending v3.44 (9) | 0.73 [0.56, 0.86] | 0.28–0.58 / 0.76 | −0.005–0.004 / 0.014 |
| GSS items v3.46 (13) | 0.57 [0.46, 0.74] | 0.41–0.65 / 0.62 | 0.009–0.013 / 0.032 |
| GSS items v3.51 (12) | 0.76 [0.54, 0.80] | 0.21–0.60 / 0.70 | 0.007–0.016 / 0.029 |
| GSS items v3.52 (12) | 0.56 [0.40, 0.73] | 0.18–0.53 / 0.79 | −0.006–0.006 / 0.014 |
| ANES v3.41 (7) | 0.62 [0.55, 0.74] | 0.64–0.81 / 0.81 | −0.016–0.002 / 0.007 |
| ANES v3.53 (12) | (no COH) | 0.33–0.63 / – | −0.003–0.008 / – |

Three regularities. Level: fixing the level item by item removes 38 to 86 per cent of every model's deficit to the full-cohort regression, the same order as the 44 to 73 per cent found for personality items (Section 3.1) and the reason the level corrections of Sections 3.7–3.8 work; and on the item tree the level error is specific to each item (Section 3.9). Structure: the models recover much but not all of the partisan structure, reaching the regression in only two model-block pairs. Matching: within cells, every model's gain over the cell mean is below the regression's. The models' knowledge of people is therefore mostly structural, their main error is the level of each item, and what they know about the individual within a cell is weaker than what a regression learns from the cohort.

### 3.1 Personality items

*Tree node: item level (person leaf), personality.*

Four hosted open-weight models (Qwen3.5-397B, DeepSeek-V4-Flash, GLM-5.2, Gemma-4-31B) received the 20 answers as text and returned a probability for each rating of each target item; the forecast is the mean of that distribution. In a second arm, the same models also saw 50 complete cohort rows in the prompt. Pooled readers from 2B to 27B parameters were fine-tuned with LoRA on the 2,000 cohort members.

**Table 1.** IPIP-5 test sample. Differences in MSE to the fixed-penalty and to the tuned ridge, both fitted on 2,000 people. Worth in people on the cohort-size grid: N\*₀ for prompted and in-context models, N\*_trained (bounded by the 2,000-person cohort) for fine-tuned models.

| Approach | People | Minus fixed-penalty ridge P4 [95% CI] | Minus tuned ridge P4-CV [95% CI] | Worth in people |
|---|---:|---:|---:|---:|
| Prompted GLM-5.2 | 1,600 | +0.1622 [+0.1427, +0.1816] | +0.1667 [+0.1486, +0.1848] | 20 |
| Prompted Qwen3.5-397B | 1,600 | +0.2758 [+0.2450, +0.3066] | +0.2803 [+0.2505, +0.3100] | 10 |
| Prompted DeepSeek-V4-Flash | 1,600 | +0.2922 [+0.2696, +0.3151] | +0.2967 [+0.2753, +0.3186] | 10 |
| Prompted Gemma-4-31B | 1,600 | +0.3004 [+0.2795, +0.3214] | +0.3049 [+0.2849, +0.3250] | 10 |
| In context, Gemma-4-31B (best of four) | 800 | +0.1717 [+0.1455, +0.1984] | +0.1777 [+0.1535, +0.2027] | 20 |
| Fine-tuned Qwen3.5-9B | 1,600 | +0.0177 [+0.0076, +0.0276] | +0.0222 [+0.0135, +0.0308] | 1,000 |
| Fine-tuned Qwen3.6-27B | 800 | +0.0098 [−0.0035, +0.0231] | +0.0159 [+0.0041, +0.0272] | 2,000 |

Every comparison with the ridge went against the language model. The prompted models were worth N\*₀ = 10–20 people, and between 0.44 and 0.73 of their loss to the fixed-penalty ridge was level: they misjudged the average answer to an item, whatever the person. Fifty cohort rows in the prompt did not bring any model near the ridge; the other three in-context models trailed it by +0.2755 to +0.2853. Stacking a prompted model onto the ridge added nothing. Fine-tuning removed the level error and nearly closed the gap: the 27B reader was not distinguished from the fixed-penalty ridge but was behind the tuned one. Its worth is bounded by the cohort it was trained on, so it measures cohort efficiency rather than added knowledge. A twin of the 9B reader trained on permuted histories lost much of its item pairing (+0.0535 [+0.0412, +0.0661]), so the readers learned it from the cohort's histories.

Two later tests on new reserve people closed the obvious escapes. When the cohort's item averages were printed in the prompt, all four models were less accurate than those averages, by 0.08 to 0.15 (against our forecast). With reasoning and an instruction to start from the averages, three models came within 0.013–0.022 scale points of them but were not distinguishable from the item mean and stayed behind the tuned ridge by 0.061 to 0.083. On two other target traits, Agreeableness and Emotional stability, where the person signal is larger, the tuned ridge was ahead in all eight model × trait cells, by +0.29 to +0.45, and every model was also behind the item means.

### 3.2 Published digital twins (Twin-2K-500)

*Tree node: person leaf beyond the offer (item node).*

The re-analysis covers wave-4 answers on 78 numeric columns from 54 questions, with rivals cross-fitted over five folds of people that never use a person's own wave-4 answer. Our accuracy for the text-persona GPT-4.1-mini twin, 0.710, is close to the published 0.717. In the main comparison, the regression toward the mean and the ridge on all earlier answers were ahead of all 13 specifications on both absolute and squared error. Because a twin gives one concrete answer, Table 2 also compares rivals that give one allowed answer, with each specification scored on all of its people (999 to 2,056).

**Table 2.** Twin-2K-500 by block. Binary: share of exact matches (higher is better). Ordinal and continuous: mean absolute error on a 0–1 scale (lower is better). Range over the 13 twin specifications.

| Block (columns) | Twins (13) | Most common answer or median | Copy of earlier answer | Rounded regression toward the mean |
|---|---:|---:|---:|---:|
| Binary choices (44) | 0.520–0.712 | 0.570 | 0.837 | 0.837 |
| Ordinal ratings (21) | 0.214–0.272 | 0.229 | 0.135 | 0.139 |
| Continuous estimates and prices (13) | 0.181–0.269 | 0.165 | 0.143 | 0.134 |

Copying the earlier answer and the rounded regression toward the mean beat all 13 twins in every block, with all 95% intervals excluding zero. On binary choices 11 of the 13 twins beat the most common answer, which is why the comparison with random guessing looked favourable; on continuous estimates and prices the median of other people beat all 13. The best twin, GPT-4.1 with a JSON persona, beat the demographics-only twin, so it captured something about the person. **Correction.** Earlier versions said that the twins also had the person's earlier answer to the repeated question. They did not: in the released split, none of the 54 repeated questions appears in the wave 1–3 persona the twins were given; the earlier answers are held in a separate block (the audit found this on all 2,058 people; we confirmed it on a sample). Copy and the regression toward the mean therefore used information the twins did not have, and Table 2 compares the twins with a test–retest benchmark, not with a rival on the same input. On the same input the result is mixed: in the audit's check, a ridge on persona features only had lower squared error than the best twin (0.158 against 0.203 on all 78 columns), while 10 of the 13 twins matched more binary answers exactly. We scored the authors' released answers and built no twins ourselves.

**How much of a twin's accuracy is about the person?** The 40 purchase decisions of Twin-2K-500 let us separate knowing the offer from knowing the buyer: every person saw 40 products at randomly drawn prices, 440 distinct offers in all, so many people saw the same offer. Within strata S of the squared error, MSE = M + V<sub>y</sub> + V<sub>p</sub> − G, where M is the error in stratum means, V<sub>y</sub> and V<sub>p</sub> the spread of answers and predictions within strata, and G = 2 E[Cov(Y, P | S)]; shuffling predictions among people in the same stratum keeps M, V<sub>y</sub> and V<sub>p</sub> and removes G in expectation, so G is exactly the accuracy that comes from matching a prediction to its person (`twin_g.py`, `twin-g-results.json`; all 82,320 records). With only the question slot fixed, the GPT-4.1 JSON twin gains 20.7 points from matching; with the offer fixed, 1.1 points. Across the 13 released specifications the gain given the offer ranged from 0.4 to 2.2 points, and in every one it was smaller than V<sub>p</sub>, so replacing each twin's answers by its mean answer for the offer would have had lower squared error. The person's own earlier answer, which the twins did not see, gains 19.2 points given the offer, more than its V<sub>p</sub>. The two GPT-4.1 twins also rank differently on the two criteria: the JSON twin is more accurate (+1.72 points [+1.29, +2.12], 81,240 shared records, person-cluster bootstrap) but gains less from matching (−1.03 [−1.36, −0.69]). Matching adds little beyond the offer, in line with the "insufficient individuation" that Peng et al. report across 19 studies with Twin-2K-500 participants [@peng2025funhouse]. Two limits: without a same-input yardstick (a persona regression scored the same way) this does not show that a regression would match persons better; and because twins give hard answers, V<sub>p</sub> > G partly reflects scoring hard answers by squared error.

### 3.3 Opinions in the General Social Survey

*Tree node: person leaf and group nodes, opinions.*

The silicon-sample literature concerns opinions. We used the persona of that literature, 14 attributes including age, sex, race, religion, political views and party identification [cf. @argyle2023silicon]. The four models forecast six opinions, each with three options: the death penalty for murder, a police permit for guns, and spending on science, childcare, Social Security and highways. All 3,236 model answers were valid.

**Table 3.** GSS 2024, 809 test people. Brier score over the response options (lower is better). The cohort model is the logistic regression on the same persona (language model minus cohort model).

| Method | Brier | Minus cohort model [95% CI] |
|---|---:|---:|
| Cohort model (4,755 people) | 0.4718 | — |
| Cohort model fitted on 50 people (one fit; mean of 200) | 0.5229 | +0.051 |
| GLM-5.2 | 0.4979 | +0.0261 [+0.0192, +0.0331] |
| Cohort marginals | 0.5101 | +0.038 |
| DeepSeek-V4-Flash | 0.5165 | +0.0446 [+0.0359, +0.0534] |
| Qwen3.5-397B | 0.5198 | +0.0480 [+0.0399, +0.0559] |
| Gemma-4-31B | 0.5455 | +0.0737 [+0.0641, +0.0831] |

The cohort model was ahead of all four models. A single cohort model fitted on 50 people was behind GLM-5.2 (−0.025 [−0.032, −0.018]) and DeepSeek-V4-Flash (−0.006 [−0.012, −0.001]), level with Qwen3.5-397B and ahead of Gemma-4-31B (+0.023 [+0.012, +0.033]) (descriptive; an earlier version scored the average of the 200 fits, 0.4907, and wrongly reported it ahead of all four; Section 3.6). Only GLM-5.2 beat the cohort marginals; we had forecast at least two. On questions tied to ideology the models knew something real: all four beat the marginals on the death penalty. On most spending questions they were behind the marginals, the level error seen for personality items. Because silicon-sample claims concern distributions and subgroup patterns rather than individuals, we also scored those: the cohort model's predicted answer distributions were off by a total variation distance of 0.037, against 0.066 to 0.159 for the models; within the nine party × ideology cells, 0.054 against 0.091 to 0.173; and its error in the Republican–Democrat difference was 0.025, against 0.047 to 0.138.

### 3.4 ANES 2024 (v3.41)

*Tree node: person leaf and group nodes, a second survey.*

ANES is the data of the original silicon-sample study [@argyle2023silicon] and had not been used in this project. We split the fresh 2024 cross-section that answered every item (1,769 people) into a test sample of 800 and a cohort of 969. The persona has 12 pre-election attributes (demographics, religion, party identification, ideology, attention to politics); the targets are the presidential vote and six opinions (death penalty, abortion, guns, immigration, health-care spending, size of government). All nine open-weight models answered all 800 people. GPT-6.2 answered the first 200 through the ChatGPT website, one temporary chat and one attempt per person (193 valid).

**Table 4.** ANES 2024, Brier score over seven targets (lower is better). COH 0.457 (969 people), a single COH fitted on 50 people 0.535 (mean over the 200 subsamples; 0.493 in an earlier version, which scored their averaged prediction), cohort marginals 0.596. Differences above zero mean the model is less accurate.

| Model | Minus COH | Minus COH on 50 people |
|---|---:|---:|
| GLM-5.2 | +0.014 [+0.008, +0.020] | −0.064 [−0.072, −0.056] |
| DeepSeek-V4-Flash | +0.028 [+0.021, +0.034] | −0.050 [−0.057, −0.044] |
| Gemma-4-31B | +0.037 [+0.029, +0.045] | −0.041 [−0.050, −0.032] |
| Qwen3.5-397B | +0.037 [+0.029, +0.046] | −0.041 [−0.052, −0.030] |
| Nine-model ensemble | +0.021 [+0.014, +0.028] | −0.057 [−0.066, −0.049] |
| GPT-6.2 (web, first 200) | −0.003 [−0.014, +0.009] | −0.073 [−0.088, −0.059] |
| GPT-6.2 (web, all 800, v3.42a) | +0.009 [+0.003, +0.015] | −0.069 [−0.077, −0.062] |

The regression beat each open-weight model (4 of 4) and the nine-model ensemble. On the first 200 people GPT-6.2 was level with it (insufficient precision). Extended to all 800 people (v3.42), the GPT-6.2 arm failed its validity check, because our page scraper had read 61 replies before they had streamed (it stored only the interface header), so that run gives no valid comparison. After the scraper was fixed, the 68 affected people in both arms were asked once more (v3.42a; 2 replies remained invalid). With the 61 uncaptured replies replaced by the cohort marginals, as the v3.42 rule prescribes, GPT-6.2 was behind COH by +0.018 [+0.011, +0.025], which fails the margin. Over all 800 people after the re-ask, GPT-6.2 was behind COH by +0.009 [+0.003, +0.015]: the regression is significantly ahead, but by less than the equivalence margin of ±0.02, ahead of a single regression fitted on 200 people (−0.021 [−0.027, −0.015]) and ahead of the best open model, GLM-5.2 (−0.005 [−0.010, −0.001]). All nine open models but Gemma-4-26B also beat a single regression fitted on 50 people. Vote, which party identification nearly determines, is the item where both COH and the best model do best. The models put Harris at 0.51–0.53 of the vote against a true 0.57 (COH 0.58), a level error of the kind seen on personality items. The GPT-6.2 arm ran through a consumer interface, so its temperature and system prompt were not ours to set. Two further checks on the first 200 people (`anes-v341-posthoc.json`): GPT-6.2 was more accurate than the best open model, GLM-5.2 (−0.016 [−0.025, −0.007]), and without the vote item it remained level with COH (−0.006 [−0.019, +0.006]); over all 800 people (v3.42a) the regression was ahead without the vote item as well (+0.010 [+0.003, +0.017]), so the result does not rest on recalling the election.

### 3.5 The exchange rate across surveys

*Tree node: the whole person tree, priced in people.*

The worth-in-people scale puts the three surveys on one axis (Figure 2). For each model, N\* is the number of surveyed people a regression on the same persona needs to reach the model's accuracy, interpolated on a log scale from regressions fitted to subsamples of the cohort. On personality items the prompted models were worth 10–20 people (Section 3.1). On GSS 2024 opinions three models were worth 26 to 73 people and GLM-5.2 about 201 (137–350). On ANES 2024 the open-weight models were worth from 47 to 404 people (GLM-5.2, 95 % interval 308–562), their nine-model ensemble 299 (221–414), and GPT-6.2 about 538 (392–780; all 800 people, v3.42a); the regression curve flattens above about 400 people, so large values are imprecise. The GSS (Section 3.3) and ANES values are descriptive; the v3.44 row is a forecast test.

![Exchange rate by survey](../figures/fig-exchange-rate.png)

**Figure 2.** Exchange rate N\* by survey (log scale). The third row is the forecast test v3.44. Gray: open-weight models (hollow = censored at the edge of the cohort grid). Horizontal bars: 95 % person-bootstrap intervals. Blue diamond: mean of nine models. Orange square: GPT-6.2 through the ChatGPT website on all 800 people (v3.42a). All opinion values are corrected (one fit scored at a time, Section 3.6). ANES and GSS-opinion values are descriptive; the v3.44 row is a forecast test; the IPIP values are from the grid of Section 3.1. A numpy-only implementation, `nstar.py`, with a self-test, is in the companion repository so that any silicon-sample study can report its own N\*.

Where do the models lose? On ANES the open models' loss is concentrated on items where opinions vary within a party. GLM-5.2 was level with COH on the vote, the death penalty, health spending and the size of government, but behind it on immigration (+0.047 [+0.031, +0.062]), abortion (+0.030) and guns (+0.024). By group, its loss was largest for people who had not thought about their ideology (+0.030 [+0.010, +0.051]), Republicans (+0.023) and people aged 65 and over (+0.022), and smallest for Black respondents and people under 35 (both level with COH). GPT-6.2 was level with COH on the vote, health spending and the size of government and behind it most on immigration (+0.030), abortion (+0.020) and guns (+0.018) (`anes-v342a-results.json`). The pattern fits the flattening found in the group-swap test (full preprint, Section 5.23): models reproduce what is typical of a group and miss the spread within it.

**A forecast exchange rate (v3.44).** We forecast N\* on nine GSS 2024 national-spending items new to this project (1,208 test people; persona of Section 3.3). The regression beat all nine open-weight models (9 of 9, by +0.039 to +0.151 in Brier score), and, as forecast, seven of nine were worth at most 50 people (N\* from at most 20 to 96; seven of nine were behind the cohort marginals). The models' ranking did not carry over from ANES (Spearman +0.34 with average ranks). GPT-6.2, run on 200 of these people, was worth about 257 people (94–788), meeting the forecast of 200 or more by its point estimate but not by its interval, while COH stayed ahead by +0.021 [+0.008, +0.033], just outside the forecast margin of 0.02 (a mixed result). The earlier version of this paper reported all nine open models at the floor of 20, GPT-6.2 at about 26, the GPT-6.2 forecast as failed and a Spearman of −0.28 computed on nine tied values; all four came from the error described in Section 3.6. GPT-6.2 was thus worth about 540 people on ANES and about 260 on GSS spending items, a twofold difference with overlapping intervals rather than the ninefold one we first reported. The open models varied more across domains: GLM-5.2 was worth about 400 people on ANES, 25 on spending items and 200 on other GSS opinions. Why? The data pointed to party identification: across 16 ANES and GSS-spending items, the more an item was predicted by party alone, the less the models lost to COH (Spearman −0.52 for the nine-model ensemble). A test of that explanation failed (v3.46): on 13 further GSS 2024 items new to the project, with each item's party predictiveness computed from the 2021–22 cohort, the correlation was +0.25 against a forecast of −0.3 or lower, while COH stayed ahead of all four models on 10 to 13 of the 13 items. The biggest losses were on items whose opinion shifted over the period, such as marijuana legalisation (+0.135) and same-sex relations (+0.083). The exchange rate depends on the model and the domain, but we cannot yet say why. Intervals for N\* are person bootstraps with the model and the cohort curve resampled together (`erratum-bagging-results.json`).

**The way the model is asked does not change the verdict (v3.43).** On the same 800 ANES people, writing the persona in the first person or letting the model reason changed accuracy by less than 0.01, and the regression stayed ahead in all 12 model-by-variant cells. Sampling the model five times as a respondent, the usual silicon-sample procedure, was the worst variant: +0.085 to +0.170 in Brier score against asking for probabilities.

**Neither averaging nor reasoning closed the respondent gap.** On the last 317 reserve people (v3.38), the mean of nine hosted models was behind the tuned ridge (+0.099 [+0.060, +0.138]) and behind the item means, though better than its best member. Three models that reasoned at high effort (up to 32,000 tokens) were all behind the ridge (+0.163 to +0.321), and reasoning was level with no reasoning for two of them and worse for Qwen3.5-397B (+0.121 [+0.036, +0.209]).

### 3.6 Erratum: score each regression, not their average

*Tree node: the rival's curve (measurement).*

An AI-assisted audit of our public materials found that our opinion curves (GSS v3.33, v3.44 and ANES) did not measure what they were meant to. For each cohort size N, the code fitted the regression on many random N-person subsamples, averaged their predicted probabilities and scored the average. That average is a bagged ensemble: at N = 50, the 200 GSS subsamples together contain 4,190 of the 4,755 cohort people. For per-person predictions p<sub>s</sub> (s = 1, …, S), their mean p̄ and outcome y, the Brier loss obeys

<p style="text-align:center">(1/S) Σ<sub>s</sub> ‖p<sub>s</sub> − y‖² = ‖p̄ − y‖² + (1/S) Σ<sub>s</sub> ‖p<sub>s</sub> − p̄‖²,</p>

so the averaged prediction is never worse than the average regression, and the gap is the spread between fits, largest at small N. The curve was too low, and every exchange rate read from it too small. The package `nstar.py` already scored each fit separately; the error was in the survey-specific scripts.

We replayed every affected loop with its original seed, subsamples and fallbacks (`erratum_bagging.py`), reproduced the published curves to within 2 × 10⁻⁸, and scored each fit separately (`erratum_analyse.py`, `erratum-bagging-results.json`). A single regression on 50 people scores 0.523 rather than 0.491 on GSS opinions, 0.538 rather than 0.508 on GSS spending items, and 0.535 rather than 0.493 on ANES. The comparisons against the full regression (Sections 3.3–3.5) and the IPIP results are unaffected. Three forecast results of v3.44 are re-read with the corrected quantity: the forecast of at most 50 people still holds (7 of 9 models), the ranking still does not carry over, now for a valid reason (+0.34 instead of an undefined −0.28), and the GPT-6.2 forecast moves from failed to mixed. The descriptive exchange rates rise, typically by a factor of 2 to 3 on ANES and up to 10 on GSS spending items; models at the floor of 20 stay there (Table 4b).

**Table 4b.** Exchange rate N\* as published (averaged prediction) and corrected (one fit at a time), with 95 % person-bootstrap intervals for the corrected values. Published ANES values come from the 30-subsample curve of the earlier interval analysis; the replayed 50-subsample averaged curve gives 143 (GLM-5.2), 198 (GPT-6.2) and 96 (ensemble). Table 4c uses a separate 50-fit curve, so single-fit values differ from this table by up to 6 % (Monte Carlo).

| Survey and model | Published | Corrected [95 % CI] |
|---|---:|---:|
| ANES, GPT-6.2 (800, v3.42a) | 237 | 538 [392, 780] |
| ANES, GLM-5.2 | 152 | 404 [308, 562] |
| ANES, nine-model ensemble | 95 | 299 [221, 414] |
| ANES, weakest open model (Gemma-4-26B) | ≤ 20 | 47 [39, 63] |
| GSS spending (v3.44), GPT-6.2 (200) | 26 | 257 [94, 788] |
| GSS spending (v3.44), best open model (Qwen-SEA-LION-v5) | ≤ 20 | 96 [75, 133] |
| GSS spending (v3.44), nine-model ensemble | ≤ 20 | 47 [38, 60] |
| GSS opinions (v3.33), GLM-5.2 | 24 | 201 [137, 350] |
| GSS opinions (v3.33), Gemma-4-31B | ≤ 20 | 26 [20, 37] |

The error and the weak rival of Section 4 point in opposite directions. An under-regularised regression made a language model look better than it was; scoring an ensemble of regressions as if it were one made the models look worse. Both are mistakes in the baseline, not in the model, and both were in our analysis code from the start. We therefore recommend that exchange rates be computed with a tested implementation that scores one fit at a time, such as `nstar.py`.

### 3.7 A model has no single exchange rate

*Tree node: root, group, cell and leaf of the person tree; level correction at the root.*

N\* depends on what the synthetic answers are used for. We re-scored each fit of the corrected curves on three further tasks (`task_nstar.py`, `task-nstar-*.json`): the answer distribution in the whole test sample (*marginal*: total variation distance, averaged over items), the Democrat-minus-Republican difference in answer distributions (*gap*), and the distributions within party × ideology cells (*cells*, size-weighted).

**Table 4c.** Exchange rate N\* by task (one fit at a time; point estimates).

| Survey and model | Individual | Marginal | Party gap | Cells |
|---|---:|---:|---:|---:|
| ANES, GPT-6.2 (800) | 535 | 95 | ≥ 969 | 604 |
| ANES, GLM-5.2 | 403 | 54 | ≥ 969 | 420 |
| ANES, DeepSeek-V4-Flash | 215 | 39 | 322 | 137 |
| ANES, Gemma-4-31B | 153 | 23 | 551 | 115 |
| ANES, Gemma-4-26B | 49 | ≤ 20 | 230 | 53 |
| GSS spending, GPT-6.2 (200) | 273 | 97 | 188 | 151 |
| GSS spending, Qwen-SEA-LION-v5-397B | 96 | 23 | 294 | 48 |
| GSS spending, DeepSeek-V4-Flash | ≤ 20 | ≤ 20 | 59 | ≤ 20 |
| GSS opinions, GLM-5.2 | 202 | 69 | 698 | 153 |
| GSS opinions, DeepSeek-V4-Flash | 68 | 36 | 40 | 39 |
| GSS opinions, Gemma-4-31B | 26 | ≤ 20 | 311 | ≤ 20 |

Three regularities appeared. First, the open models reproduce the partisan difference far better than they predict individuals: their gap exchange rate exceeds their individual one in 21 of 22 model-survey pairs, often by a factor of three or more. Second, they reproduce the overall answer distribution worst, worth at most about 100 people for every model (the one exception among the 22 is DeepSeek-V4-Flash on GSS opinions, 40 against 68; GPT-6.2 on GSS spending, not counted among them, also reverses: 188 against 273), the level error of Section 3.1 in another form. Third, the ranking of models depends on the task: the Spearman correlation between individual and gap exchange rates across models is 0.33 (ANES, nine models), 0.36 (GSS spending, nine) and 0.40 (GSS opinions, four), against 0.72 to 1.00 between individual and marginal or cell rates. On GSS opinions, Gemma-4-31B is the weakest model for individuals (26) and one of the strongest for the partisan gap (311), while DeepSeek-V4-Flash is the reverse (68 and 40). These rates come without intervals.

**A test on new items (v3.51).** We then tested the ordering on twelve GSS 2024 items never used as targets in this project (help for the poor, the sick and Black Americans, income redistribution, affirmative action, "work their way up", confidence in banks and in organised religion, extramarital and premarital sex, spanking, immigration), with 800 test people and the nine open-weight models (7,200 of 7,200 answers valid). The regression on the full cohort beat every model in Brier score (by +0.056 to +0.123). As forecast, every one of the nine models was worth more people for the partisan gap than for individuals (9 of 9; gap N\* 102 to about 1,400 against individual N\* 22 to 154), and fewer for the overall answer distribution (9 of 9; marginal N\* at most 36). The forecast that the two rankings would disagree failed: across models, individual and gap N\* were correlated at Spearman 0.73 (forecast < 0.5), so the ranking reversals seen in the earlier blocks did not replicate. The cohort marginals show the mirror image: as good as about 940 people for the overall distribution and no better than 20 for the partisan gap.

The ordering of tasks, not the ranking of models, is what generalised. But two artefacts qualify this, and a re-analysis of the same data confirms both (`v351_reanalysis.py`, `v351-reanalysis.json`). First, the gap metric cancels any error in the overall level of answers that both parties share, while the individual Brier score contains it. Second, the gap curve used a regression tuned for individual log loss, which shrinks the party coefficients at small N; the raw Democrat-minus-Republican difference among the same N people is a better estimator of the gap (0.169 against 0.232 at N = 200).

**Table 4d.** v3.51: exchange rate for individual answers before and after a level correction, and for the partisan gap against the logit and against the better of the logit and the raw difference.

| Model | Individual | Individual, level from the same N people | Gap vs logit | Gap vs best rival |
|---|---:|---:|---:|---:|
| Qwen-SEA-LION-v5-397B | 152 | 1,202 | 1,035 | 406 |
| Qwen3.5-397B | 144 | 1,040 | 999 | 389 |
| GLM-5.2 | 96 | 1,066 | 749 | 285 |
| Gemma-4-31B | 42 | 788 | 526 | 183 |
| GLM-5.3-Flash | 85 | 573 | 313 | 109 |
| Qwen3.8-27B | 24 | 441 | 309 | 108 |
| Gemma-4-26B | 27 | 434 | 300 | 105 |
| Nemotron-SEA-LION-v4.8 | 35 | 330 | 266 | 96 |
| DeepSeek-V4-Flash | 45 | 184 | 100 | 58 |
| nine-model ensemble | 121 | 1,359 | 619 | 222 |

The level correction shifts each model's mean predicted distribution per item to the answer distribution of the N cohort people used by the regression it is compared with, so the model and the regression see the same people; the exchange rate is the cohort size at which the regression on N people overtakes the corrected model (40 subsamples per size, grid extended to 3,200; point estimates). With the level corrected, every model is worth more people for individual answers than for the partisan gap, and 4 to 19 times more than without the correction. The v3.51 ordering therefore reflects the models' level error rather than a lack of knowledge about individuals given their persona. What the models carry is structure: who differs from whom, between and within groups. What they lack is the level: where the average answer lies, which a few dozen surveyed people supply.

**A second test (v3.52).** We tested this reading on twelve further GSS 2024 items never used as targets in this project (help versus too much government, confidence in education and in television, pornography laws, sex education, four explanations of racial inequality, a hostile Muslim cleric's right to speak, spending on cities and on alternative energy), with 800 test people (239 of whom were also in the v3.51 test sample), the same nine models (7,199 of 7,200 answers valid) and an analysis including a paired person-bootstrap test at N = 100. All four predictions held (`gss-v352-results.json`).

**Table 4e.** v3.52: exchange rate for individual answers without and with the level correction, for the partisan gap against the best rival, and the Brier difference at N = 100 between the model corrected by the 100 people's averages and the regression fitted on the same 100 people (negative favours the model; 95 % person-bootstrap interval).

| Model | Individual | Individual, level-corrected | Gap, best rival | Corrected model minus regression at N = 100 |
|---|---:|---:|---:|---:|
| GLM-5.2 | 202 | 611 | 156 | −0.022 [−0.028, −0.015] |
| Gemma-4-31B | 77 | 547 | 189 | −0.020 [−0.026, −0.015] |
| GLM-5.3-Flash | 165 | 298 | 91 | −0.016 [−0.020, −0.012] |
| Nemotron-SEA-LION-v4.8 | 74 | 248 | 88 | −0.011 [−0.016, −0.005] |
| Qwen3.8-27B | 63 | 247 | 88 | −0.010 [−0.018, −0.003] |
| Qwen-SEA-LION-v5-397B | 81 | 240 | 125 | −0.009 [−0.018, −0.001] |
| Gemma-4-26B | 25 | 183 | 94 | −0.005 [−0.013, +0.003] |
| Qwen3.5-397B | 58 | 155 | 121 | −0.003 [−0.013, +0.006] |
| DeepSeek-V4-Flash | 83 | 148 | 49 | −0.005 [−0.009, −0.001] |
| nine-model ensemble | 210 | 669 | 161 | −0.024 [−0.029, −0.018] |

The level-corrected exchange rate exceeded the gap rate for all nine models and was at least 100 people for all nine (148 to 611); the correction at least doubled the exchange rate for seven; and at N = 100 the corrected model beat the regression on the same people, with the interval below zero, for seven of nine models and for the ensemble. **The same holds on the three earlier surveys.** Applying the same level correction to the earlier blocks (`level_opened.py`, `level-opened-*.json`), it raised the individual exchange rate for every one of the 23 open-model-survey pairs, and for GPT-6.2 and the ensembles: on ANES from 49–554 to 137–733 people (GPT-6.2 from 554 to 733; nine-model ensemble from 302 to 672), on GSS spending items from at most 20–97 to 88–453, and on GSS opinions from 22–213 to 105–390. **A correction on item novelty.** Four of the 24 items were not new to the project, as an earlier version said: the 2024 answers to helppoor, helpsick and eqwlth (v3.51) and helpnot (v3.52) had been used as persona inputs of the structure-prior test v3.34, for the people who also answered its targets; they were never targets and never entered a language-model prompt, but they had been seen. Dropping them leaves the conclusions we re-checked unchanged (`sens_items.py`, `sens-items-*.json`; the marginal-distribution result was not re-checked, and with two models already at the floor of 20 it could hold for at most 7 of 9 after the drop): on the remaining nine v3.51 items the gap exchange rate exceeds the individual one for 9 of 9 models, and after the level correction the individual one exceeds the gap one for 9 of 9, with the N = 100 comparison below zero for 9 of 9; on the remaining eleven v3.52 items the level-corrected rate exceeds the gap rate and is at least 100 people for 9 of 9 models, and the N = 100 comparison is below zero for 7 of 9.

**Do the models match people within groups?** A lower person-level Brier score does not by itself show that a model knows individuals beyond their group: probability arrays constructed on our GSS records can reproduce all six exchange rates reported for the ensemble to within 10⁻⁶ of a respondent while the gain from matching predictions to the right people within party × ideology cells is positive, zero or negative. Exchange rates are not sufficient for this question; it needs its own quantity. Within strata S, the gain from matching is G = 2 E[(P − P̄<sub>S</sub>)·(Y − Ȳ<sub>S</sub>)], and replacing each forecast by its stratum mean changes the Brier score by G − E‖P − P̄<sub>S</sub>‖², so G > 0 shows the model matches people better than chance within strata and G exceeding the spread of its forecasts shows that the matching beats the stratum mean. We computed both on the stored forecasts with S = the nine party × ideology cells (`g_and_sensitivity.py`, `g-and-sensitivity.json`; 2,000 person bootstraps with cell means recomputed). G was above zero, with the interval excluding zero, for all nine models and the ensemble in both blocks (v3.51: 0.015 to 0.049; v3.52: 0.007 to 0.023). The gain over the cell mean was above zero for all nine models in v3.51 (0.007 to 0.016) but in v3.52 only for GLM-5.2 (0.006 [0.001, 0.011]) and the ensemble (0.008 [0.004, 0.011]); it was level for seven models and negative for Gemma-4-26B. Because the 3 × 3 cells pool different party and ideology codes, part of this G could still be political. With strata set to the exact codes of party identification and political views (up to 56 cells; `scale_shrink2.py`, `scale-shrink2-*.json`), G stayed above zero, with the interval excluding zero, for all nine models in both blocks, while the gain over the cell mean was positive in point estimate for eight models in v3.51 and two in v3.52, with the interval above zero for only three models in v3.51 and none in v3.52 (below zero for one in v3.52); for the nine-model ensemble it was above zero in both blocks (0.009 [0.006, 0.011] and 0.004 [0.001, 0.006]), because averaging keeps the matching signal and removes spread. The models carry person-level information beyond politics; at the scale they express it, it mostly costs more in variance than it gains. Leger et al. audit the same question with reassignment among demographically comparable GSS respondents [@leger2026audit]. (Correction: version 3.6 of this paper reported these and the following numbers from a script that, by importing both blocks into one process, read v3.52 data for both; the figures below come from a corrected script that runs each block separately.)

**Shrinking the scale, with a transfer test.** Since the gain of a forecast over its cell mean is λG − λ²V when its deviation from the cell mean is scaled by λ, the matching signal can be kept while its excess spread is removed. The anchor is the model's own mean forecast per party × ideology cell, so no answers are needed to apply it. The λ that minimises the mean Brier score of the nine models was 0.73 on v3.51 and 0.51 on v3.52. Applied unchanged from v3.51 to v3.52, λ = 0.73 lowered the Brier score of all nine models below their original forecasts (intervals below zero for seven) and below their own cell-mean forecasts for eight (intervals below zero for four). In the reverse direction, λ = 0.51 from v3.52 beat every model's cell mean on v3.51 but was worse than the original forecast for three models (significantly for two), because v3.51 rewards more person-level spread. Shrinkage did not help the nine-model ensemble in either direction, whose averaging already removes much of the spread. So shrinking toward the cell mean helps single models, but the right amount depends on the item block, and it would have to be tuned on the people at hand.

**A third test, in another survey (v3.53).** We then tested both corrections, with the shrinkage factor fixed at 1/2, on twelve ANES 2024 items never used in this project (six seven-point self-placements: services and spending, defence spending, government or private health insurance, guaranteed jobs, aid to Black people, environment or business; six federal-spending items: Social Security, public schools, border security, crime, welfare, aid to the poor), on the same 800 ANES test people as Section 3.4 and the nine models (7,200 calls; 39 invalid answers, within the validity check). Halfway shrinkage toward the model's own party × ideology cell mean lowered the Brier score below the original forecast for all nine models in point estimate, but with the interval below zero for six, one short of the predicted seven; it beat each model's own cell mean for eight, as predicted. With 100 respondents, the level-corrected model beat the persona regression on the same people for six models (forecast seven); the three that failed were the three weakest. The level-corrected nine-model ensemble beat the best of the rival family on the same 100 people, a rival chosen on the test answers and so favoured, by −0.011 [−0.015, −0.007], and so did GLM-5.2, Gemma-4-31B, DeepSeek-V4-Flash and GLM-5.3-Flash individually (`anes_v353.py`, `anes-v353-results.json`). In a second survey, then, the corrections help the strong models and the ensemble; the predicted "seven of nine" thresholds were too ambitious for the weakest models.

**How much does the model add to the people one has?** The level-corrected exchange rate is a crossover point: the regression and the corrected model both use the N people, so it does not say what the model adds to them. The persona-logit rival, moreover, is weak at small N. We therefore asked, on the same v3.52 data, how many respondents a rival needs to match the model corrected with the N people a researcher holds, taking as rival the better, at each N, of the persona logit, a logit on party × ideology alone (penalty chosen by five-fold cross-validation on the N people) and the N-person answer distribution (`v352_added_worth.py`, `v352-added-worth.json`; 40 subsamples). At small N the party × ideology logit is the strongest rival (0.482 against 0.494 for the persona logit at N = 100). With 100 respondents, the corrected nine-model ensemble matched a rival trained on 388 people, GLM-5.2 on 350 and Gemma-4-31B on 314, and each beat the best rival on the same 100 people in every one of 40 subsamples. GLM-5.3-Flash, Nemotron-SEA-LION, Qwen-SEA-LION and Qwen3.8-27B added 7 to 39 respondents; Qwen3.5-397B, DeepSeek-V4-Flash and Gemma-4-26B were worth less than the 100 people they were given. The level correction is thus necessary for every model, but what the models add beyond party and ideology is concentrated in the ensemble and the two strongest models. The correction used so far took the model's mean prediction over the test people; a researcher would instead estimate the offset on the N people at hand, as in the rectifier of prediction-powered inference. Querying three models on 400 further cohort people (1,200 calls through Adaption, all valid) and estimating the offset as the mean of answer minus prediction on N of them (`gss_v352_cal.py`, `v352-inductive-level.json`) gave the same picture at N = 100: GLM-5.2 matched a rival trained on 389 people (350 with the original correction), Gemma-4-31B 290 (314) and Qwen3.5-397B 81 (78); at N = 200, 538, 441 and 97. Values for the same quantity differ by a few percent between Tables 4b–4e and the text because each analysis draws its own regression fits.

### 3.8 Against survey estimators

*Tree node: root and group nodes, in survey-estimation terms.*

A survey researcher does not need per-person forecasts; she needs estimates of answer distributions in the population and in subgroups. We therefore compared the forecasts of v3.51, v3.52 and v3.53 with standard estimators in the setting of prediction-powered inference: the 800 test people were split at random into n respondents (answers and forecasts) and the rest (forecasts only), and each method estimated the rest's answer distribution, overall, among Democrats, among Republicans and for the Democrat-minus-Republican gap (`survey_methods.py`, `survey-methods-*.json`; 200 splits per n; error in percentage points, averaged over items and options). The estimators were the respondents' mean, the model's mean alone, PPI and power-tuned PPI++ [@angelopoulos2023ppi], a multilevel-style regression on the nine party × ideology cells with poststratification (MRP), and the level correction of this paper (the model's subgroup mean plus one rectifier estimated on all n respondents, so that structure comes from the model and level from the people).

**Table 4f.** Error (percentage points) for the nine-model ensemble; n respondents. Respondents' mean / PPI++ / MRP / level correction.

| Block, target | n = 50 | n = 100 | n = 200 |
|---|---|---|---|
| GSS v3.51, overall | 5.5 / 5.3 / 5.4 / 5.3 | 4.0 / 3.9 / 4.0 / 3.9 | 3.1 / 3.0 / 3.0 / 3.0 |
| GSS v3.51, partisan gap | 12.6 / 12.4 / 12.6 / **7.4** | 9.0 / 8.9 / 9.0 / **7.5** | **6.9** / 6.8 / 6.9 / 7.5 |
| GSS v3.52, partisan gap | 17.0 / 16.9 / 17.0 / **9.1** | 12.4 / 12.5 / 12.4 / **9.1** | 9.4 / 9.4 / 9.5 / **9.3** |
| GSS v3.52, Republicans | 13.3 / 13.3 / 13.3 / **8.1** | 9.5 / 9.5 / 9.5 / **6.5** | 7.2 / 7.2 / 7.3 / **5.7** |
| ANES v3.53, partisan gap | 8.4 / 8.4 / 8.4 / **7.2** | 6.1 / 6.0 / 6.1 / 7.2 | 4.7 / 4.6 / 4.7 / 7.2 |

Three findings. First, for overall answer distributions the model adds little even with prediction-powered inference: PPI++ lowered the error by 1 to 4 per cent and raised the effective sample size by about 5 to 10 per cent (from 50 to 54–55, from 200 to 212–215), and MRP equalled the respondents' mean. Second, for subgroups and partisan gaps with few respondents the model's structure is valuable: with 50 respondents, the level-corrected ensemble estimated the partisan gap with 14 to 46 per cent less error than every survey estimator in all three blocks, and with 100 in both GSS blocks; standard PPI lost this advantage because it rectifies each subgroup separately on a handful of people. Third, the advantage fades by about 100 to 200 respondents, when the model's own bias in the gap exceeds the sampling error of the survey estimators (ANES from n = 100; GSS v3.51 at n = 200). Nominal 95 % intervals covered 90 to 92 per cent for all estimators including the respondents' mean, a finite-population effect of scoring against the remaining test people. In survey terms: language models do not replace respondents for population estimates, but with a level correction they can stand in for roughly half of a small sample when the target is a subgroup contrast.

### 3.9 Does a correction transfer along the item tree? A test on the Big Five (v3.54)

*Tree node: domain, facet and item nodes of the item tree.*

The level correction of Sections 3.7–3.8 needs the answers of some people to the very item being corrected. If a model's level errors were organised by facet and domain, a correction learned on some items would carry to unseen items of the same facet, through a multilevel (empirical-Bayes) combination of global, domain and facet offsets. We tested this on Johnson's IPIP-NEO (120-item subset of the 300-item file: five domains, 30 facets, four items per facet). For each facet, two items were shown to the model as the person's history and two were targets; 800 test people and 400 calibration people; the nine models through Adaption (10,800 calls; Gemma-4-26B failed the validity check with 15 % invalid answers and is not tested). Each target's correction was learned on the other targets only, from N calibration people (`ipipneo_v354.py`, `ipipneo-v354-results.json`).

The transfer failed. With N = 100, using the other item of the same facet made forecasts worse than using the global offset for all eight tested models, by 0.08 to 0.16 in mean squared error, and the multilevel combination, which leaned on the facet, was worse than the best single correction and than no correction for most models. The global offset alone improved most single models (for example Gemma-4-31B from 1.114 to 1.035, Nemotron from 1.516 to 1.368). A model's level errors on personality items are therefore specific to each item, the lowest node of the item tree, not shared within facets or domains; only the overall level transfers. For unseen items the models were nonetheless far better than the psychometric alternative: the corrected nine-model ensemble beat the person's own facet score, calibrated on the same people, by −0.144 [−0.161, −0.128], and even the uncorrected ensemble (1.050) was well ahead of it (1.300). The models know which statements go together and how a person who answered the history would answer a new statement; what they get wrong is the level of each statement, and that has to be learned item by item.

### 3.10 What the level error is: uninformed, item-specific and shared

*Tree node: item node (level) against person nodes above the leaf (structure); all blocks.*

Sections 3.7–3.9 show that the level is the models' main error and that it is specific to each item. This section, an analysis of forecasts already scored, asks what form the level error takes. An earlier version of this section read it as a systematic compression of answer shares toward uniform; that reading is an artefact of the regression direction (Appendix E, preface), and we correct it here.

**The models' levels are uninformed; whether they are biased varies.** Centre each item's answer shares at 1/K. The slope of the models' mean shares on the observed shares, a_fwd, is below one in every block (block medians 0.29–0.76; `calib_direction.py`, `calib-direction-*.json`). But any calibrated forecaster that knows less than the truth has such a slope. The informative quantity is the reverse, calibration slope a_cal of the observed shares on the models' shares [@murphy1973partition]: its block medians are 0.88–1.18 (0.98 on the new ANES items of v3.55), and its item-bootstrap interval excludes one for only 18 of 62 single models (12 above, 6 below). In most blocks the models are roughly calibrated about populations but carry little information about each item's level; in the severe test of Section 3.13 the median calibration slope was 0.58 with very wide item intervals, so calibration is not a law; that is why one number per item, learned from people, repairs most of their error, and why no curve across items can (Section 3.9; below).

**The item errors are shared.** The item-and-option errors of different models were strongly correlated: median correlation between pairs of models 0.55–0.85 by block (0.82 on IPIP-NEO), and 0.89 on the new v3.55 items, 0.72 after removing the common slope. Much of a model's level error is a property of the item for language models in general. This is why averaging nine models did not remove it (Section 3.5, and the uncorrected ensembles throughout Section 3.7) while one offset per item, learned from people, did (v3.52 and v3.53, Section 3.7).

**Structure relative to level.** Against the full-cohort regression (COH) as the reference, we separated the share of between-group differences (party × ideology cells with at least 15 test people) and the share of the distance from uniform answers that a model reproduces (`group_vs_marginal.py`, `group-vs-marginal-*.json`).

| Block | Structure: model median / COH | Level: model median / COH |
|---|---:|---:|
| GSS v3.33 | 0.88 | 0.79 |
| GSS v3.44 | 0.71 | 0.60 |
| GSS v3.46 | 1.02 | 0.67 |
| GSS v3.51 | 0.85 | 0.43 |
| GSS v3.52 | 0.75 | 0.74 |
| ANES v3.41 | 1.00 | 0.66 |
| Median | 0.87 | 0.66 |

**Table 5.** Ratio of the median model's slope to COH's slope, by block (forward direction, as defined above). The structure column divides by COH's group slope, which is itself attenuated by noisy cell means (0.58–0.77); the raw group slopes of the models are below their raw level slopes in three of the six blocks, so the ordering holds only relative to what a regression on the same people recovers.

**Larger models know more about levels.** In each family the larger model had the larger forward slope in 18 of 23 earlier model-block pairs and in 3 of 4 families on the new items; across 45 model-block cells, a larger slope went with a lower Brier score (correlation −0.45). After removing the common slope, the remaining error in four of five GSS blocks leaned toward the 2010–2014 waves, but the sign-flip tests were weak (median p 0.05–0.17) and the pattern was absent in v3.52; we report this "staleness" as a hypothesis only.

**What this implies for a correction.** A calibration curve fitted on the other 59 IPIP-NEO items recovered a median of 37 % (4–56 %) of the gain of an item's own offset for single models and 12 % for the ensemble (`calib_curve.py`), and the facet did worse still (Section 3.9). With a fixed budget of item answers, asking many people a few items each (matrix sampling) gave the same accuracy as asking a few people every item (`matrix_rectify.py`). A model plus a ten-person pilot was worth 46–70 respondents of a ridge regression fitted on the same history on IPIP-NEO (ensemble 58, against 42 without the pilot), and a fifty-person pilot lifted the ensemble to 88 (`pilot_worth.py`).

**Limits.** The cross-model correlation partly reflects common prompts; intervals resample items where stated and people otherwise.

### 3.11 A mathematical account: calibrated about populations, over-confident about persons

*Tree node: every node at once. The ledger below assigns each part of a forecast's error to a node and to the repair that removes it.*

**An exact error ledger.** For item j, split forecast and answer into their means over people and the deviations from them, F = μ_F + D_F and Y = μ_Y + D_Y. Because deviations average to zero within an item, the squared error splits exactly into a population part Σ_k (μ_F − μ_Y)² and a person part E_p Σ_k (D_F − D_Y)², a partition in the tradition of Theil's and Murphy's decompositions of forecast error [@murphy1973partition]. The person part splits again: with W = Σ D_Y², V = Σ D_F², calibration slope b = Σ D_F D_Y / V and correlation ρ, Σ (D_F − D_Y)² = W(1 − ρ²) + **B**, B = V(1 − b)² being the excess that the best rescaling of the deviations removes; against a reference R, W(1 − ρ²) = W(1 − ρ_R²) + **S**, the structure deficit. The population part splits into a linear term **C** and an item-specific remainder **I** (Appendix E.0, Proposition 1); for categorical items the offset term is identically zero. The identities are algebraic; the code recomputes each term separately (`error_ledger.py`).

**What b says.** b is the person-level Mincer–Zarnowitz slope [@murphy1987framework]: b = 1 for a calibrated reader, b < 1 when the forecasts spread people further apart than their accuracy warrants. A Bayesian reader that knows less than a calibrated reference has b = 1 and an evidence weight β < 1 (Appendix E.0, Proposition 2), so β < 1 alone is not a bias. b < 1 is: it cannot arise from missing information. Single models had b < 1 for 53 of 62 model-blocks across the eight blocks and the new items; their over-dispersion is the robust miscalibration. Whether it comes from noise or from over-reaction to some cues is not identified: the part of the deviations not explained by the reference still correlates with the answers in 43 of 44 opinion model-blocks, so it carries information as well as noise. Which regression direction one reads decides whether the same forecasts look under- or over-confident, as in human judgement research [@erev1994simultaneous; @juslin2000naive]; we read calibration (answer on forecast) at both levels.

| Block | a_fwd | a_cal | β | b (single) | b (ensemble) | Ensemble B / median B | Repairable share |
|---|---:|---:|---:|---:|---:|---:|---:|
| GSS v3.33 | 0.75 | 1.08 | 0.65 | 0.70 | — | — | 0.51 |
| GSS v3.44 | 0.57 | 1.18 | 0.58 | 0.86 | 1.15 | 0.29 | 0.71 |
| GSS v3.46 | 0.69 | 0.99 | 0.66 | 0.80 | 0.99 | 0.00 | 0.57 |
| GSS v3.51 | 0.41 | 0.88 | 0.62 | 0.84 | 1.19 | 0.76 | 0.71 |
| GSS v3.52 | 0.76 | 0.99 | 0.58 | 0.73 | 0.95 | 0.03 | 0.60 |
| ANES v3.41 | 0.66 | 1.16 | 0.89 | 0.94 | 1.00 | 0.00 | 0.61 |
| ANES v3.53 | 0.29 | 0.93 | — | 0.76 | 1.05 | 0.04 | — |
| ANES v3.55 (new items) | 0.34 | 0.98 | 0.59 | 0.84 | 1.11 | 0.26 | — |

**Table 6.** Medians over single models by block. a_fwd, a_cal: level slopes in the forward and the calibration direction (within-item centred; `calib-direction-*.json`); β: weight on the reference's person deviations; b: person calibration slope; ensemble B: excess spread of the nine- (or four-) model average relative to the median single model; repairable share: (C + I + B) as a share of the excess over COH. On IPIP-NEO (reference: a ridge on 400 calibration people) the ensemble's b was 1.26 and its B rose 2.5-fold: averaging overshot into timidity.

**What averaging does.** The ensemble's level slope is exactly the mean of the models' slopes (the regression is linear in the forecasts), so averaging cannot change the population term on average; its person deviations have smaller variance, which by convexity raises b. Averaging removed nearly all excess spread in four of seven blocks with an ensemble (B at 0–4 % of the median single model's), reduced it in two (29 % and 76 %) and overshot on IPIP-NEO. An uncorrected ensemble is better calibrated about persons and just as uninformed about item levels; with the level reset it is the best reader, as H70 found.

**Laws that follow (Appendix E).** (1) With a ridge learning curve L + κ/N, a predictor with error M is worth N\* = κ/(M − L) respondents. On IPIP-NEO the ledger's ceiling for a perfect level repair (computed on the test people) and the same law applied to a 50-person pilot from a separate pool give 84 and 73 for GLM-5.2, 105 and 89 for Gemma-4-31B and 88 and 75 for the ensemble: a small pilot recovers 85–96 % of the ceiling. (2) A per-item level offset cancels exactly in a subgroup gap, so the corrected gap's error does not fall with n while the classical error follows the finite-population law k√(1/n + 1/(800 − n)) (within 2.2 % at n = 100 and 200); the predicted crossover sample size fell in the observed interval for 26 of 30 model-blocks. Prediction-powered inference gains n_eff/n = 1/(1 − ρ²), predicted with correlation 0.91. (3) An elicited correlation prior is worth cos²θ of the cohort's structure: 0.88 for the IPIP prior that helped up to about 100–200 people, 0.06 for the GSS history-to-target block where it failed (Section 5).

**One account, every channel.** Appendix E fits the same quantities, defined per channel, to every reader we built, down to pixels, rater outputs, training rows and adapter weights. They are descriptive and the estimands differ by channel, so the table is a map, not a test.

| Reader | Population level | Person deviations | Regime |
|---|---|---|---|
| Prompted language models (8 blocks, v3.55, v3.56) | little information (a_fwd 0.08–0.76); calibration varies (block medians 0.58–1.18) | over-dispersed (b < 1 in 53 of 62) | uninformed levels, over-confident about persons |
| Adapters trained on the cohort through Adaption (Qwen 2B–27B) | level learned from the training rows (slope 0.95–1.05) | b 0.82–0.95; 0.53 with an over-sized recipe | near-calibrated; one recipe (auto-9b) matches the tuned ridge |
| Personal LoRA (Qwen3-0.6B, one person's history) | off by a shared adapter (level 0.097 per item) | b 0.14–0.25 | strongly over-dispersed |
| Image generator, stated markers (religion, race) | large offsets (−2.2 logits for body size) | contrasts amplified (Black–white body size, reader fit 3.97 [1.95, 7.16]; Muslim marker 13 of 13) | amplifying |
| Image generator, taboo or hidden traits | — | none (firearms by politics) or wrong sign (sex by politics) | suppressed or misattributed |
| Published digital twins (Twin-2K-500, 13 specifications) | a_fwd 0.51–1.35 (0.19 fine-tuned) | weight 0.01–0.07 on the person's own retest answer; hard answers | know the offer, not the person |

**Table 7.** Reader quantities by channel (Appendix E.7–E.11 and Table 6). In the images, the attributes leave almost no trace in global pixel statistics (2–5 % of variance) but nearly all of the variance of the few objects that mark them (98 % for a Muslim item). In the adapters' weights, training on correctly paired answers moved the early layers more than a second run on the same data did (cosine excess 0.07 for 9B in the early third, 0.009 in the late third); comparisons across recipes with different rank and initialisation are not meaningful in weight space. Merging the 2B adapter's update into the base model only in the early third of layers restored 81 % [48, 102] of its person signal and all of its level repair on 80 test people, while the late third alone restored none; but the same holds for an adapter trained on shuffled answers (71 %), so the early layers mostly read trait level, and for an adapter trained on permuted item texts neither third alone works: where the update acts depends on the training data (Appendix E.8).

### 3.12 A test of the account (v3.55)

*Tree node: every node at once.*

We tested seven predictions on twelve ANES 2024 items never used in this project (abortion, trust in government and in people, two spending items, colleges, DEI, climate action, paid parental leave, two transgender-policy items and job protection for gays and lesbians), with the same 800 test people, the nine models through Adaption (7,200 calls; every model passed the validity check) and the full-cohort regression as reference (code `anes_v355.py`, results `anes-v355-results.json`). All seven met their rules:

| Prediction | Rule | Result | What it tests |
|---|---|---|---|
| Level slope below one | forward level slope a: upper bound < 1 for ≥ 8 of 9 | 9 of 9; median 0.41 | little: any less-informed calibrated forecaster passes |
| Evidence weight below one | β: upper bound < 1 for ≥ 8 of 9 | 9 of 9; median 0.59 | little, for the same reason |
| Averaging raises b, lowers B | ensemble b ≥ median b and ensemble B ≤ ½ median B | b 1.11 against 0.84; B 0.0005 against 0.0019 | partly implied by convexity |
| Averaging keeps the population term | ensemble C ≥ 0.8 × median C | ratio 1.03 | nothing: the ensemble's slope is the mean slope by construction |
| Shared level errors | median cross-model correlation of level errors > 0.5 | 0.89 (0.72 after removing the common slope) | shared item errors: informative |
| Structure over level | structure ratio > level ratio vs COH for ≥ 7 of 9 | 9 of 9 | informative, relative to COH's attenuated group slope |
| Larger models, larger slope | larger model has larger a in ≥ 3 of 4 families | 3 of 4 (Gemma reversed) | weak: passes by chance about 31 % of the time |

**Table 8.** v3.55. The right-hand column assesses what each result can show. The intervals resample people only; resampling items widens those of a by a factor of five to ten.

The informative parts of the test are the shared item errors, the structure-over-level ordering relative to the regression and, by the calibration-direction analysis, the over-dispersion of single models (b < 1 for 8 of 9 on the new items) together with population calibration (median a_cal 0.98). A severe test of the account needs predictions that a calibrated, less-informed reader plus a linear pool would not make, items as well as people as the resampling unit, and new items in a new survey; Section 3.13 reports such a test.

### 3.13 A severe test (v3.56): what survives

*Tree node: every node at once.*

We then ran a test whose predictions differ between rival accounts (code `gss_v356.py`, results `gss-v356-results.json`): twelve GSS 2024 items never named in the project's code (spending on the environment, law enforcement, drug rehabilitation and foreign aid; an anti-American cleric teaching in college; birth control for teenagers; the right to die with an incurable disease; police striking an escaping suspect; affirmative action; immigrants and crime; the influence of religion; a relative marrying a Black person), 800 test people, a disjoint pilot pool of 400, nine models (10,800 calls; all passed the validity check), a two-way bootstrap over items and people, and one parameter fixed from another block.

| Prediction | Rival it rules out | Rule | Result |
|---|---|---|---|
| Over-dispersion about persons | calibrated, less-informed reader (b = 1) | b's two-way upper bound < 1 for ≥ 7 of 9 | **held**, 7 of 9 (b 0.53–0.95) |
| Calibrated item levels | systematic compression (a_cal ≫ 1) | median a_cal in [0.75, 1.33] | **did not hold**: 0.58; intervals span roughly −0.2 to 1.5 |
| Averaging law, out of block | — | ensemble b within ±0.10 of the Corollary 3 prediction | **did not hold**: predicted 0.90, observed 1.02 |
| Two-parameter pilot repair | level-only repair | better for ≥ 7 of 9 | **did not hold**: 4 of 9 |
| Repaired ensemble vs pilot regression | persona regression on the same 50 people | upper bound < 0 | **held**: −0.034 [−0.038, −0.029] |
| Shared item errors beyond a common slope | model-specific errors | median residual correlation > 0.5 | **held**: 0.61 |

**Table 9.** v3.56.

Three results survive a test designed to break them. Single models spread individuals further apart than their accuracy warrants, even with items resampled; this is the robust miscalibration of language-model respondents, and it is not explained by missing information. Their item-level errors are shared across models beyond any common slope. And a model ensemble whose levels are reset by a small pilot beats a regression fitted on the same pilot people, the practical result of Sections 3.7–3.8, now on a fresh survey block.

Three did not survive. On these items the models knew almost nothing about the levels (forward slopes 0.08–0.46, against 0.92–1.10 for the full-cohort regression), so their calibration slopes were small and very uncertain: the claim of Section 3.10 that item levels are roughly calibrated holds in most earlier blocks but is not a law. The averaging law with an out-of-block noise correlation missed by 0.12. The two-parameter repair helped exactly the models whose shrinkage factor was far below one (λ 0.47–0.65, four of nine), as the ledger predicts (its gain is the boldness term B), but not the others, so it is not a general improvement over resetting the level.

**Across languages (v3.57).** We then asked the same nine models about the same 800 people and twelve items in Spanish (persona, questions and instructions translated; 7,200 calls; results `gss-v357-results.json`); the people and answers are those of v3.56, so this is not an independent confirmation. Over-dispersion persisted: b's two-way upper bound was below one for 7 of 9 models, with b within 0.05 of its English value for eight of them. The item-level errors were the same errors: their correlation between Spanish and English was 0.58–0.98 (above 0.5 for 9 of 9; seven models above 0.93). What a model gets wrong about an item's level, and how far it over-spreads individuals, are properties of the model and the item, not of the prompt language.

### 3.14 The hierarchical ledger and what a further test showed (v3.58, v3.58b)

*Tree node: every node, every channel.*

**The hierarchical ledger.** Split each answer and forecast along the person tree into Doob-martingale increments: population (item mean), group (party × ideology cell mean minus item mean) and person (deviation from the cell mean). The increments are orthogonal across levels, so the squared error is a sum over levels of W_l(1 − ρ_l²) + V_l(1 − b_l)², with ρ_l the correlation and b_l the calibration slope at level l (`unify_levels.py`, `unify-levels-*.json`). At the person level single models had b 0.26–0.95 with ρ ≈ 0.07–0.17; at the group level their b ranged from 0.75 to 3.6 (DeepSeek-V4-Flash above 1.9 in four blocks). Group-level calibration is partly an artefact: averaging within cells removes the noise in a reader's person-level deviations, so even a reader that sampled answers would look calibrated at the group level when cells are large (Appendix E.0, Proposition 11).

**An identity, not a law.** In an earlier version of this section we read the person-level pattern as a law b = ρ^(1 − γ), with one constant γ per reader between a "simulator" (b = ρ) and a "predictor" (b = 1). This is an identity: b = ρ · sd(Y)/sd(F) always holds, so γ defined by sd(F)/sd(Y) = ρ^γ makes the formula true by construction, and its only empirical content would be that γ is constant across items and levels. That content is weak: the fit explained 10–38 % of the variance of log b for single models (negative for DeepSeek, about zero for the ensembles), sampling error in ρ̂ and b̂ alone pushes them together, fixed and refitted γ correlated 0.77 across models (0.54 without DeepSeek), and the full-cohort regression, a deterministic predictor, shows the same pattern (γ = 0.83) because of estimation noise [@copas1983regression]. Nor are the models simulators: the spread of their person-level forecasts is only 13–19 % of the spread of the answers, about twice what a calibrated predictor with their correlation would use and far below a sampler. We withdraw the law and the simulator reading; the person-level over-dispersion they were meant to explain stands, and is in the tradition of non-regressive prediction [@kahneman1973prediction].

**The test.** We tested the law and replications of Section 3.13 on twelve further GSS 2024 items never used (immigrants and jobs, immigrant culture, a racist teaching in college, the right to die after bankruptcy or when tired of living, police striking a murder suspect, teenage sex, four spending items, a relative marrying an Asian American), asked of 800 new people in English and in Spanish (14,400 calls; results `gss-v358-results.json`, `gss-v358b-results.json`).

| Prediction | Result | Assessment |
|---|---|---|
| Over-dispersion about persons, English (two-way bootstrap) | **held**, 8 of 9 | replicates Section 3.13 on new items and people |
| The same in Spanish, on new items | **held**, 8 of 9 | independent language transfer |
| Item-level errors carry across languages | **held**, 9 of 9 (0.79–0.99) | independent language transfer |
| Shared item errors beyond a common slope | **held**, 0.60 | replicates Section 3.13 |
| The law with fixed γ predicts b better than a fixed constant | **held**, 7 of 9 (two ties) | weak: against per-level constants, one shared γ, an additive-noise predictor or a free line it would have won for only 3–6 of 9 |
| Averaging moves a reader toward a predictor | **held**: 1.03 vs 0.79 | nearly guaranteed by the linear-pool effect [@ranjan2010combining; @hora2004linear; @baron2014extreme] |

**Table 10.** v3.58 and v3.58b.

What v3.58 adds is independent: on new items and new people, single models over-spread individuals in English and in Spanish, and their item-level errors are the same errors in both languages and shared across models.

### 3.15 Further regularities

*Tree node: models and items.*

**An answer-free signal of over-dispersion.** The mean normalised entropy of a model's per-person forecasts, which needs no answers, ranked the nine models' fixed γ (defined above as a re-expression of the spread of their forecasts) with a positive Spearman correlation in all nine blocks we checked (0.23–0.93, median 0.67; 0.93 on both the v3.56 and the English v3.58 items), a sign pattern that would arise by chance with probability about 0.002 (`entropy_gamma.py`, `entropy-gamma.json`). The association is partly mechanical, since sharper forecasts have larger spread and γ is a function of that spread; what it shows is that the ordering of models by over-dispersion is visible in their outputs before any respondent is surveyed.

**Item errors have rank one.** The model × item-option matrix of level errors is close to a product of an item profile and a model scale: the first component carries 75 % (English) and 78 % (Spanish) of it on the v3.58 items, the second 9 %, and an item profile estimated on half of the models predicts the other half's errors up to a scale with R² 0.64–0.68 (`lowrank_errors.py`, `lowrank-errors.json`). Language models share not only which items they get wrong but the direction and relative size of the error on every answer option; a model's scale was weakly larger the sharper its forecasts (correlation with entropy −0.51 and −0.42).

**Null results.** Within families the larger model did not have the lower or the higher γ (2 of 4). Changing the prompt language moved a model's forecast entropy by at most 0.04, too little to test sharpness as a mechanism within a model: the changes in entropy and in b agreed in sign for 7 and 6 of 9 models in the two language pairs (`sharpness_within.py`). These regularities are hypotheses still to be tested on new items.

## 4 A replicated win against a weak rival

*Tree node: the rival's curve (measurement).*

A first test asked whether a prompted model recalibrated on a very small cohort (N ≤ 20) beats the cohort; it ended with insufficient precision. One row of the descriptive table stood out: Gemma-4-31B, its forecasts linearly recalibrated on N cohort members with a shrunken slope, was more accurate than the better of the item mean and the fixed-penalty ridge fitted on as many people, at N = 50 to 200. We then tested it on the first 800 reserve people, with N = 100 as the primary size and the envelope min(P1, P4) as the rival. It held: −0.0186 [−0.0319, −0.0039]. A second test transported it to 100NP, a different questionnaire with retest targets on 245 people, already used but untouched by this method. It held again: −0.0338 [−0.0487, −0.0100].

The 100NP analysis also contained a sensitivity analysis with a tuned, wider cohort envelope (adding keyed domain scores, a factor model and P4-CV, with the penalty tuned inside each subsample). There the point estimate changed sign: +0.0147 [−0.0003, +0.0309]. The interval covers zero, so this reversal alone shows only that the gain is not established against the stronger rivals. We then ran the same tuned comparison on the reserve and on the sample where the row was found.

![Cohort curves with fixed and tuned penalty](../figures/short-fig1-weak-rival.png)

**Figure 1.** The apparent win depends on the baseline. MSE (median over 200 cohort subsamples) at cohort sizes 50, 100 and 200. Recalibrated Gemma is below the item mean and the ridge with the fixed penalty, and above the ridge with a tuned penalty. The vertical axis does not start at zero.

**Table 11.** Recalibrated Gemma-4-31B minus the cohort envelope on the reserve sample (800 people). The tuned comparison is from analysis v3.23.

| Cohort size N | Minus fixed-penalty envelope [95% CI] | Minus tuned envelope [95% CI] | MSE hybrid | MSE P4 (α = 30) | MSE P4-CV |
|---:|---:|---:|---:|---:|---:|
| 50 | −0.0097 [−0.0250, +0.0054] | +0.0073 [−0.0021, +0.0187] | 1.4241 | 1.5110 | 1.4192 |
| 100 | −0.0186 [−0.0319, −0.0039] | +0.0126 [+0.0032, +0.0226] | 1.4051 | 1.4683 | 1.3925 |
| 200 | −0.0200 [−0.0302, −0.0064] | +0.0250 [+0.0147, +0.0350] | 1.3953 | 1.4234 | 1.3703 |

With the tuned envelope, the gain reversed at N = 100 and 200 on the reserve, and at N = 50, 100 and 200 on the sample where the finding was selected (+0.0146 [+0.0072, +0.0209] at N = 100). At N = 50 on the reserve the reversal is not significant: the interval covers zero. The last columns show why. With 100 people and 20 predictors, a penalty of 30 is far too weak: the fixed-penalty ridge (1.4683) is worse than ignoring the person altogether (the item mean, 1.4237), so the original envelope amounted to little more than the item mean. Cross-validation brings the ridge to 1.3925, below the hybrid's 1.4051. The same penalty did almost no harm with 2,000 people, where tuning gains about 0.005. We knew from exploration that α = 30 was under-regularised there, kept it as the benchmark and reported the tuned ridge beside it; we did not ask what it does with 100 people, which is where the test was run. Both results hold against the original envelope; their substantive reading does not survive. The same weakness makes N\* values on the original envelope upper bounds at small N.

Might the model still add something to a tuned regression? We tested that question on 800 further people: at N = 50, Gemma's ten forecasts given to the tuned ridge as additional predictors made it slightly less accurate, by +0.0052 [+0.0002, +0.0134]. The harm is small; the safe reading is that there is no gain.

Replication did not catch the error. The people were new, the effect held and it carried over to another questionnaire. Each of these steps asks whether a difference is real. What caught the problem was the one step that asked whether the rival was fair. The lesson is familiar from information retrieval, recommender systems and language modelling [@armstrong2009improvements; @lin2019neuralhype; @dacrema2019progress; @melis2018state]; here it survived replication. Three practices would have prevented it: fix a tuning procedure for the baseline rather than a constant, and apply it at every sample size where the baseline is used; plot the baseline against the trivial predictor, since a regression worse than the item mean is a warning about the regression; and after a language-model win, spend the next test on a stronger rival before spending it on more people.

**It was not one case.** Recomputing every small-cohort comparison against both the fixed-penalty and the tuned ridge (full preprint, Section 5.28) flips three of six results, always in the language model's favour under the fixed penalty: the recalibration test, its 100NP replication and the stacking test above. These three are not independent — they share the recalibrated Gemma forecasts — so this is one weak-rival effect seen three times, not three effects. The three prior tests (Section 5) keep their results, but against the fixed-penalty ridge the prior's gain would have looked two to four times larger.

## 5 Language models as structure priors

*Tree node: item × item structure (personality) and person × item structure (opinions).*

The respondent failure concerns the person, not the questionnaire. The four hosted models judged how each of the 1,225 pairs of IPIP items correlates in the population, and their judgments agreed well with human data; recovering item correlations from text has been shown before [@hommel2025surveybot]. Using language models to elicit priors for statistical models has also been proposed [@choi2022lmpriors; @requeima2024llmprocesses; @selby2025experts; @capstick2024autoelicit]. We test that role against a tuned regression on held-out survey data.

**Method.** The four models' judged correlations are averaged and attenuated by a factor κ ∈ {0.25, 0.5, 0.75, 1}, chosen by five-fold cross-validation inside the N cohort people, because the judged correlations are too strong (mean |r| 0.19 against 0.135 in people). The means and standard deviations come from the N people, and the forecast is the Gaussian conditional mean of the targets given the 20 history answers. No model sees any person. A first version, shrinking the sample covariance toward the judged correlations, lost to the tuned ridge at every N on earlier test people. The attenuated version, the κ grid and the primary size N = 50 were chosen on those people. We then tested it on the last 800 reserve people against P4-CV fitted on the same N people.

**Table 12.** Language-model correlations as a prior, 800 reserve people. Median MSE over 200 cohort subsamples; the difference is the median paired difference, prior minus P4-CV on the same people, with 95% intervals over people and subsamples. P4-CV on all 2,000 cohort members reaches 1.3158.

| N | Item mean P1 | Tuned ridge P4-CV | Prior | Prior minus P4-CV [95% CI] | Share of subsamples better |
|---:|---:|---:|---:|---:|---:|
| 20 | 1.4559 | 1.4583 | 1.4151 | −0.0416 [−0.0560, −0.0304] | 0.94 |
| 50 | 1.4212 | 1.4045 | 1.3746 | −0.0265 [−0.0378, −0.0160] | 0.98 |
| 100 | 1.4108 | 1.3760 | 1.3625 | −0.0128 [−0.0229, −0.0034] | 0.95 |
| 200 | 1.4047 | 1.3528 | 1.3545 | +0.0017 [−0.0071, +0.0119] | 0.40 |

At N = 50 the prior was ahead of the tuned ridge on the same people by −0.026 [−0.038, −0.016]. Fifty people with the prior forecast about as well as a tuned ridge on 100 (1.3746 against 1.3760). The gain is modest in absolute terms, shrinks as the cohort grows and is gone at 200, as forecast. The published scoring key cannot play this role, because it relates items only within a domain. Since IPIP correlations are widely published, we applied the unchanged method to 100NP, where the four models judged the 1,225 pairs anew: the prior was ahead of the tuned ridge at N = 50 by −0.0380 [−0.0532, −0.0226], in 99% of subsamples. This argues against simple recall of published IPIP correlations, though the models may have seen text close to the 100NP items.

**Is it the language model, or any structure?** With the same estimator, the same people and a wider attenuation grid that can switch a prior off, data-only priors estimated from the N people inside each cross-validation fold (Ledoit–Wolf, a two-factor model, keyed domain blocks) reached about the level of the tuned ridge, and none reached the language-model prior; the narrowest margin was Ledoit–Wolf, +0.024 [+0.015, +0.034] on IPIP and +0.038 [+0.023, +0.054] on 100NP at N = 50. A sentence-embedding prior from the item texts also fell short. A real correlation table did better: correlations from 1,600 separate IPIP respondents beat the language-model prior by 0.034 [0.021, 0.047]. The prior's niche is therefore a questionnaire for which no large correlation table exists.

**Stronger cohort rivals.** On the earlier IPIP-4 test people we added a proportional-odds ordinal model, factor analysis, probabilistic PCA and gradient-boosted trees, each fitted and tuned on the same N people (Table 29b of the full preprint). None beat the tuned ridge at any size; the ordinal model came closest (+0.015 at N = 50) and tied it at 2,000, so the prior's advantage at N ≤ 100 (−0.021 [−0.032, −0.014] at N = 50) holds against all of them. It ends at about N = 200, and with the full cohort the prior is worse than the tuned ridge (+0.042 [+0.032, +0.053] at N = 2,000), so the prior is a small-cohort tool. This check favours the prior, because its method and N = 50 were chosen on these same people, and some rivals may be under-tuned.

**Robustness across models (descriptive).** On the personality items, the prior from each of nine hosted models was ahead of the tuned ridge at N = 50 in point estimate (−0.009 to −0.026), and eight of the nine intervals exclude zero.

**A failure on opinions.** A second test applied the unchanged method to the GSS. Eight items on political views, party identification, religion and the role of government formed the history; the targets were confidence in eight institutions; the cohort pool was 4,312 respondents from 2021–2022 and the test 1,788 respondents from 2024. At N = 50 the prior was behind the tuned ridge by +0.0171 [+0.0147, +0.0201], at about the level of the item means, and a data-only Ledoit–Wolf prior tied the ridge. We had forecast a confirmation. On the 2021–2022 cohort, the models' judged correlations agreed with the cohort's within the history block (r = 0.91 across pairs) but not between history and targets (r = 0.15). In that cohort, conservatives had less confidence in the executive branch, the press and science but more in the military and business, while the models judged weak, same-signed links (mean |r| 0.07 against 0.14). We first read this as a prior that fails where structure depends on the political moment; the second failure below, on a stable block, does not support that reading. Naming the period and its polarisation in the prompt made the prior worse, not better (+0.024 at N = 50).

**A second failure on opinions (v3.47).** On the six GSS abortion items, a block with a stable and well-known structure, the prior was again no better than the item means and behind the tuned ridge at N = 50 (+0.031 [+0.023, +0.038]). The models judged the correlations among the abortion items well (r = 0.86 with the cohort), and the size of the correlations between persona items (political views, party, attendance, belief) and the abortion items roughly (mean |r| 0.12–0.31 by model against 0.34), but their sign was wrong for 54–88 % of these pairs: for example, frequent attendance goes with answering "no" (coded 2), which the models judged as a negative correlation. We read this as a failure of the pairwise elicitation on a reverse-coded scale rather than missing knowledge. A follow-up on the same answers supports this (v3.48): with the code direction stated in words, the four-model mean had all 24 signs right (three models individually, DeepSeek 9 of 24), and the prior rose to the level of the tuned ridge at N = 50 (+0.0001 [−0.0022, +0.0021]) and ahead of it at N = 20 (−0.0068 [−0.0095, −0.0042]). At N = 50 it was no better than a Ledoit–Wolf prior from the same people (−0.0009 [−0.0028, +0.0007]), and the directed wording itself tells the model the sign. **A third failure, against a data-only rival (v3.49).** On five GSS gender-role items new to the project, with mixed coding direction and standard wording, the prior was behind the tuned ridge (+0.038 [+0.027, +0.049]) and behind a Ledoit–Wolf prior from the same people (+0.036 [+0.026, +0.047]), again at the level of the item means. The pattern repeated: judged correlations within the block tracked the cohort (r = 0.88), those between persona and items did not (sign agreement 40 %). The prior helps where the questionnaire's internal structure carries the information, as on personality items; on opinions, in three tests with standard wording, it did not.

## 6 Related work, limitations and conclusion

**Related work.** Our respondent results extend Ahn et al. [@ahn2026itemmean], who show the item mean beating released language-model predictions, by making a tuned regression on identical input the main rival, and they report Twin-2K-500's test–retest benchmark [@toubia2025twin] next to the twins (a benchmark with more information than the twins had, not a same-input rival). They are consistent with critiques of silicon sampling [@bisbee2024synthetic; @santurkar2023opinions; @dominguezolmedo2024questioning] and with work that compares fine-tuned language models with matrix-factorisation and graph models for survey prediction [@suh2026graph]. The prior result connects language-model prior elicitation [@choi2022lmpriors; @requeima2024llmprocesses; @capstick2024autoelicit] with text-based recovery of item correlations [@hommel2025surveybot; @wulff2025incommensurability]. The same caution applies where language models play users in safety evaluations: recent evaluations of manipulation risk test models partly against simulated users [@wynne2026manipulation]. Our GSS results suggest checking such simulated users against a cohort model on the same attributes before reading rates measured on them as rates for real people.

**Limitations.** Our own tests used open-weight models; closed models enter only through the released Twin-2K-500 answers and GPT-6.2 arms on the 800 ANES people and on 200 GSS people, run through a consumer interface whose temperature and system prompt we could not set, and whose replies we collected with a page scraper (one scraper fault is reported in Section 3.4). The models were run with a small number of prompts; other wordings could score differently. The personality results concern one public archive of online volunteers and two questionnaires, and the opinion data are U.S. surveys. The archives are public, so pre-training exposure cannot be excluded, and our leakage control cannot detect it. The tuned rival was fitted down to N = 20 in the tests above; below that we make no claim. The GSS items of the tests on new items are new to this project but not to the models: decades of published GSS crosstabs may have taught them the partisan structure, and holding items back controls the analyst, not the model's pre-training; a test on items fielded after the models' training cutoffs would separate knowing structure from recalling it. "Right structure" refers to the models' conditional predictions; when the same models were asked to judge item correlations directly, the signs of persona-item correlations on opinions were often wrong (Section 5), so the structure they carry is not one they can state. In the comparison of level-corrected and gap exchange rates (Section 3.7) the individual task gives the model the N people's level while the gap task gives it nothing, so that comparison is not symmetric; the added-worth analysis of Section 3.7 does not rely on it. The opinion exchange rates were corrected after publication of an earlier version (Section 3.6); the corrected values are re-analyses of the original runs, and values above about 400 people are imprecise because the regression curve is flat there. The prior's method and primary size were chosen on earlier test people and have one confirmation (personality items) and three failures (opinions) on new data. AI coding agents wrote most of the code, drafted text and managed the held-out data under the authors' direction; the authors also used ChatGPT to develop and check their ideas, and the errors corrected in Section 3.6, the Twin-2K-500 input claim and the image contrasts were found in such an AI-assisted audit of the public materials.

**What the severe test left.** Over-confidence about persons, shared item errors and pilot-corrected ensembles survived a test built to break them (Section 3.13); calibrated item levels, the averaging law and the two-parameter repair did not. A Spanish arm on the same people reproduced both over-dispersion and the item errors (Section 3.13); transfer to other survey programmes and to respondents interviewed in other languages is still untested.

**Conclusion.** Language models know the structure of opinion better than its level: in a test on new items their worth for the partisan gap exceeded their worth for individuals for every model, but once their average answers were reset to those of the surveyed people at hand they were worth 150 to 600 respondents for individuals too, and with 100 surveyed people they beat a regression fitted on the same people for 7 of 9 models; against a rival family that includes a party-by-ideology regression, the corrected ensemble and the two best models still added 200 to 300 respondents to a sample of 100, the other models little. As respondents, every open-weight model we ran lost to a regression on the same input, on personality items and on opinions, and every released digital twin was less accurate than the person's own earlier answer; without a cohort the prompted models were worth about 10 to 20 surveyed people. The frontier model shows where the bar is moving: on ANES, GPT-6.2 came within ±0.02 of a regression trained on 969 respondents after the invalid replies were re-asked (the original run gave no valid comparison) and was worth about 540 of them, about 1.3 times the best open model, and about 260 respondents on GSS spending items. The regression is therefore not a fixed verdict against language models but the bar any such claim should clear, and the worth-in-people scale says how close a model comes. As priors on a questionnaire's structure, they made 50 respondents worth about 100 on personality items, but not in any of three tests on opinions. The one apparent win of a language model over a cohort survived replication, and failed against a tuned baseline; in the other direction, an averaging error in our own baseline understated the models' worth, by up to tenfold, until the error was found and corrected. A language-model claim about survey respondents should first beat the regression.

