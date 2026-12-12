<!-- Moved from S4 §4.6 on 2026-12-06 by user decision (move the pictures straight to an appendix). Revised 2026-12-06 after reviews (M7, M8): caveats on pooling, resolution and Gemma replacements; within-model wording; E11f raw-answer reference reader (e11f-platos-key.md, v3.19 §6); CKA to C as share of the ceiling (e11e-crossmodal.json, v319_cka_C_over_ceiling). -->

## Appendix B Images, cross-modal kernels and Plato's key (exploratory, open IPIP-4)


**Design.** E11e gives both histories of the first 400 IPIP-4 test people to three readers: as text to a language model, as a picture to the same model in its vision–language form (Qwen3.5-9B, Gemma-3-4B), and as a picture to I-JEPA, a vision model trained without language [@assran2023ijepa]. The registered picture, L1a, is a labelled bar chart of the 20 answers; amendment v3.18 added five glyphs of a six-number summary of the history: bars of the six numbers (L1a-agg, the same-information control), an Andrews curve (L2b), a colour field (L3), a Chernoff face (L2a) and a three-dimensional figure (L6). Each reader yields a 400 × 400 cosine kernel over people, compared with the kernel of the same people's history answers, which the reader sees, and of their ten Conscientiousness answers, which it does not. Metrics are mutual-kNN (k = 10, chance 0.025), RSA and linear CKA against 1,000 relabellings of people; we quote last-layer CKA (Table B1). A shape glyph was dropped beforehand, because it failed the pre-registered rendering audit in every version tried.

**Caveats that apply to every result below.** First, each picture feature is the mean of the last-layer states over image-token positions. Mean pooling discards spatial position, and the position of each bar is where a bar chart holds its information. Global properties of a glyph, such as colour, area and size, survive pooling. An advantage of a glyph may therefore mean "survives mean pooling" rather than "is better encoded". Second, renders were 256 px, while each reader resizes its input (I-JEPA works at 224 px; the earlier rendering audit used 96 px). We did not check that the bars remain legible after each reader's preprocessing. No linear probe of the 20 values from each feature was run. Third, the cross-modal comparisons are made within one model: the same Qwen3.5-9B or Gemma-3-4B backbone reads the text and the picture. PRH concerns independently trained models, so agreement here is within-model agreement. Fourth, Gemma-4-31B returned 2,020 invalid picture answers in V-M2-lite (2,020 of its 2,100 picture calls, 96%; one call returns the ten target forecasts for one person, history and condition: 200 test people × 2 histories × 5 conditions plus 50 training people × 2 histories), so statements about one-step picture forecasts rest on Qwen3.5-397B; Table B2 repeats the test in a format that both models can answer.

**Text first; little room on the target.** For the E+A history, the text kernel lies closest to the history answers: CKA 0.442 in Qwen3.5-9B and 0.388 in Gemma-3-4B. The bar chart in the same models follows at 0.269 and 0.105, and I-JEPA at 0.149. Text beats both picture readers with intervals excluding zero (Qwen: picture − text −0.173 [−0.195, −0.134]). Which picture reader comes second depends on the model, and on the ES+O history I-JEPA (0.357) reaches Qwen's text (0.318) and exceeds Gemma's (0.249; +0.108 [+0.052, +0.149]). Against the unseen Conscientiousness answers, every representation drops to 0.013–0.046 by CKA and 0.021–0.032 by mutual-kNN. Many CKA values clear the permutation null, by at most 0.021, but the headroom is small: the kernel of the history answers themselves reaches only 0.039 (E+A) and 0.064 (ES+O) against the kernel of C. Read as a share of that ceiling (v3.19 §6; mean of both histories, last layer), Qwen's text reaches 0.81, its bar chart 0.76, Gemma's text 0.61, Gemma's bar chart 0.33 and I-JEPA's bar chart 0.35. After correcting both numerator and ceiling for their chance level, the shares are 0.04–0.58. Against such a low ceiling, "nothing reaches the target" would overstate the result; the check simply has little room.

**Reading H18.** Under the rule of amendment v3.13, the L1a result fits neither the pattern that would favour LeCun's position (picture without language at or above picture in language, above text) nor "all low". Within Qwen3.5-9B, text and picture kernels agree: CKA 0.683 (E+A) and 0.765 (ES+O), more than either reaches with the answers; text against I-JEPA reaches 0.533 and 0.481. Gemma's image path does not (text ~ picture 0.131), which we read as a failure of that reader rather than as evidence. This is within-model agreement across modality. It is consistent with PRH [@huh2024platonic] but is not the convergence of independently trained models that PRH describes, and it does not extend to the person's unseen answers. With the three-dimensional figure L6, the global metrics do show the LeCun ordering on the history answers (I-JEPA 0.751, Qwen picture 0.604, text 0.442). Mutual-kNN does not separate the three, and the gain traces to compression rather than modality.

**Which render (v3.18).** Against our forecast (L1a > L1a-agg ≈ L2b > L3 ≈ L2a; face no better than bars), the glyphs won by global metrics. On the E+A history, L6 (CKA 0.582–0.751 across readers) and the Chernoff face L2a (0.547–0.615) lie closer to the history answers than the 20-answer bars L1a (0.105–0.269) and than text; L2a falls to 0.307–0.342 on ES+O. Both beat the same-information bars L1a-agg in every reader (L6 − L1a-agg over both histories: +0.245 to +0.393, intervals above zero). At equal information, the encoding therefore matters, although with mean pooling this may mean that the glyph's global features survive pooling better than bar positions do. The caveat is information volume: L6 and L2a draw six numbers, whose own kernel already reaches 0.634 (E+A) and 0.513 (ES+O) against the full history answers. The glyphs approach that reference; they do not recover what the 20 answers add. On mutual-kNN the 20-answer bars still rank first among pictures for Qwen and, at k ≤ 5, for I-JEPA. Against C, no render separates from the others.

**Plato's key (E11f).** Following Cheng et al. [@cheng2026platoskey], E11f fits a ridge reader of the ten C answers in one model's representation (people 0–199) and carries it to another model through one orthogonal rotation with a common scale, fitted on the same people without targets; people 200–399 evaluate. The transfer share divides the transferred reader's gain over item means (P1) by the receiving model's own reader's gain. The denominator is the problem. Against P1's MSE of 1.432, own readers gain at most 0.014. Of 19 spaces, only two have intervals excluding zero: Qwen3.5-9B's middle layer on text, 0.010 [0.001, 0.018], and I-JEPA on the bar chart, 0.014 [0.003, 0.025]. Group shares are therefore ratios of noise: fixed-split intervals run from −3.09 to 5.31, and medians over 20 random splits of 0.83–1.15 show only that the rotation does not destroy an already negligible gain. Our four forecasts are formally met and uninformative.

How much could a linear reader find at this sample size? Amendment v3.19 added a reference reader: the same ridge pipeline, fitted on the same 200 people, but reading the 20 raw history answers. It gains 0.053 [0.027, 0.080] over P1 (MSE 1.379 against 1.432). The best hidden-state reader, I-JEPA on the bar chart, reaches 0.26 [0.07, 0.50] of that gain, and Qwen3.5-9B's middle layer on text 0.18 [0.03, 0.37]. Measured against this reference, group transfer shares fall to 0.11–0.22. The null is thus partly expected at n = 200: the answers themselves give little to a linear reader trained on 200 people. The hidden states give less. The procedure works when there is something to carry. For the visible history answers own readers gain 0.63–1.16 over P1 (MSE 1.386), and last-layer shares fall from 0.60 between sizes to 0.49 between text and picture and 0.28 to I-JEPA. For C the result is negative but weak: a linear reader trained on 200 people finds almost no knowledge of the person's Conscientiousness in untrained hidden states, and only about a quarter of what it finds in the raw answers, so there is little to transfer.

![Figure B1](../figures/e11f-transfer.png)

**Figure B1.** Plato's Key rotation transfer. The heatmaps summarize group-level transfer of linear readers between model sizes and between text, picture and vision-only representations. Transfer is much stronger for the visible history than for the unseen C answers, where own-reader gains are already close to zero. Values and uncertainty are reported in `e11f-platos-key.json`; the plot is not evidence of successful cross-model prediction beyond that low ceiling.

**Hosted models reading pictures (V-M2-lite).** On the first 200 IPIP-4 test people, two hosted models predicted the ten target answers from the bar chart of the history instead of its text (v3.9), and Qwen3.5-397B also from the face rendering (v3.18). No picture channel came close to the cohort. Against P4 (MSE 1.302), Qwen3.5-397B lost +2.562 [2.268, 2.865] from the bars, almost entirely by level (L = 1.478), +0.403 [0.279, 0.528] from the face and +0.280 [0.193, 0.370] from the same history as text; the face beat the bars by 2.159 [1.956, 2.366] but stayed behind the text by 0.123 [0.052, 0.197]. Gemma-4-31B returned no valid distribution for 2,020 of the picture answers (2,020 of its 2,100 picture calls, 96%; one call returns the ten target forecasts for one person, history and condition: 200 test people × 2 histories × 5 conditions plus 50 training people × 2 histories), which were replaced by the fallback (the training item mean); its bar-chart score (+0.103 [0.044, 0.164] to P4, +0.007 [−0.054, 0.050] to item means) therefore mostly measures the fallback and is not read as picture skill. Neither model showed pairing from the picture (C̃ −0.025 [−0.079, 0.027] for Qwen; 0.000 [−0.036, 0.038] for Gemma). The pre-recorded forecasts — a picture not more accurate than text or P4, and the face not better than the bars — hold for the first and fail for the second. In a one-image reading probe each model returned all 20 bar values exactly, so the loss most likely lies in turning the picture into a prediction rather than in seeing it (one probe per model; not a reading-accuracy estimate). Qwen's level error of 1.478 on the bar chart points to a systematic failure of prompting or reading rather than to less information in the picture. The statement in Table 4 that predictions from pictures are worse than from text therefore holds for Qwen3.5-397B only.

**Reading is not the problem; the one-step format was (v3.24, exploratory).** The failure above left two explanations: the models cannot read the chart, or they cannot use it. We fixed a follow-up before making its calls, on the same 200 people, two histories and bar charts (1,600 calls). Each model first only transcribed the 20 bars. Then, in a separate call, it had to write down the 20 ratings first and the ten distributions second, in one answer, with a reminder that each distribution sums to 1.

**Table B2.** Bar charts: reading, and forecasting from them (200 people, 400 charts per model; item means have MSE 1.398 and P4 1.302 on these people).

| | Qwen3.5-397B | Gemma-4-31B |
|---|---:|---:|
| Ratings transcribed exactly | 8,000 of 8,000 | 7,987 of 8,000 |
| MSE, history as text | 1.582 | 1.600 |
| MSE, chart, one step | 3.864 | not readable (389 of 400 answers invalid) |
| MSE, chart, read then predict | 1.607 | 1.778 |
| Invalid answers, read then predict | 0 of 400 | 1 of 400 |
| Read then predict − text [95% CI] | +0.025 [−0.029, +0.084] | +0.178 [+0.044, +0.320] |

Both models read the charts almost perfectly. Writing the ratings down first cut Qwen's error from 3.864 to 1.607, close to its error from text, and removed Gemma's invalid answers. By the rule fixed in advance, both models end as "not distinguished": Qwen's interval against text reaches beyond the ±0.05 margin, and Gemma stays worse than text with an interval that starts just below 0.05. The comparison changes two things at once, the intermediate step and the reminder about the sum, so we cannot say which one helped. What it does show is that the one-step result above measured the answer format, not what the models see. It also shows the limit of the channel: with the chart read without error, the forecasts are no better than from text, and both remain behind the item mean. The face rendering was not repeated in this format.

**Synthesis.** With Section 4.5, the account is consistent but weakly tested. Hidden states of text and pictures encode the visible history well enough to agree within a model and across sizes. Against the person's unseen answers they reach part of a very low ceiling, and a linear reader trained on 200 people gets less from them than from the raw answers. Fine-tuned readers acquire pairing only when histories and targets are linked (Section 4.2), and ridge acquires it by regression. The explicit judgments of the hosted models carry the item structure, most of which is in the published scoring key, plus a modest amount beyond it (Section 4.5). But an item kernel describes the population: a large model can know how the items hang together without our being able to read from it where a given person sits.

**Table B1.** Similarity of person kernels to the kernel of the history answers (linear CKA, last layer; E+A / ES+O history; 400 open IPIP-4 people). Text and pictures in a column were read by the same vision–language model; I-JEPA reads pictures only. Permutation 95th percentiles are at most 0.052 for answer comparisons and 0.062 for mutual ones. Person-bootstrap intervals for single CKA values often lie above the point estimate, so intervals are given in the text only for contrasts.

| Representation | Qwen3.5-9B | Gemma-3-4B | I-JEPA |
|---|---|---|---|
| Text of the history | 0.442 / 0.318 | 0.388 / 0.249 | — |
| L1a: bars of the 20 answers | 0.269 / 0.271 | 0.105 / 0.146 | 0.149 / 0.357 |
| L1a-agg: bars of the six numbers | 0.204 / 0.128 | 0.290 / 0.270 | 0.452 / 0.323 |
| L2b: Andrews curve | 0.221 / 0.168 | 0.126 / 0.140 | 0.173 / 0.196 |
| L3: colour field | 0.459 / 0.525 | 0.402 / 0.263 | 0.485 / 0.297 |
| L2a: Chernoff face | 0.547 / 0.342 | 0.615 / 0.307 | 0.563 / 0.307 |
| L6: three-dimensional figure | 0.604 / 0.514 | 0.582 / 0.468 | 0.751 / 0.601 |
| Reference: the six numbers themselves | 0.634 / 0.513 | 0.634 / 0.513 | 0.634 / 0.513 |
| Mutual: text ~ L1a in the same model | 0.683 / 0.765 | 0.131 / 0.113 | — |
| Mutual: text ~ I-JEPA on L1a | 0.533 / 0.481 | 0.522 / 0.428 | — |
| Any row above, against the C answers | 0.017–0.046 | 0.013–0.036 | 0.015–0.036 |

### B.0 Published encodings, independent readers and a JEPA on the answers (amendment v3.27)

**Why.** The caveats above name five weak points: features averaged over space, no check of how much of the 20 answers survives in them, glyphs that drew six numbers next to glyphs that drew twenty, text and picture readers that were the same model although PRH concerns independently trained models, and readers fitted on 200 people. Amendment v3.27, written and committed before any feature was computed, repairs all five on open IPIP-4. Nothing in this section is confirmatory.

**Design.** Six published ways of drawing a table as a picture, re-implemented for 20 ordinal items at 224 px, each a deterministic function of the 20 history answers only: labelled bars [@daswani2024plots; @mamdouh2025tab2visual], printed digits in a grid [@sun2019supertml], IGTD cells placed by item similarity [@zhu2021igtd], DeepInsight squares at t-SNE positions of the items [@sharma2019deepinsight], Gramian angular fields [@wang2015gaf] and a star glyph. Eight frozen readers, trained without our data and independently of each other: DINOv2 small, base and large [@oquab2024dinov2], the CLIP ViT-L/14 vision tower [@radford2021clip], a ViT-B/16 supervised on ImageNet-21k [@dosovitskiy2021vit], MAE ViT-H/14 [@he2022mae], I-JEPA ViT-H/14 [@assran2023ijepa], and a randomly initialised ViT-B/16 as a control. An independent sentence encoder, all-mpnet-base-v2 [@reimers2019sbert], reads the same history as text. Pooling is the class token, the mean over patches, or a 4 × 4 spatial grid reduced to 512 principal components fitted on the cohort. Finally, a small JEPA in the style of LeJEPA [@balestriero2025lejepa] and T-JEPA [@thimonier2025tjepa] is trained on the 2,000 cohort members alone: different random subsets of a person's 50 answers must map to nearby embeddings, with the SIGReg penalty against collapse; a test person's 20 history answers are then embedded. Every reader is a kernel ridge fitted on the 2,000 cohort members with the penalty chosen by five-fold cohort CV. It is scored on the 1,600 test people against P4-CV (MSE 1.312) and the item means P1 (1.402), with 10,000 person bootstraps. Alignment (Q4) is linear CKA [@kornblith2019cka] and mutual-kNN (k = 10) on the first 1,000 test people, each minus its mean over 100 relabellings of people, because raw similarity scores grow with model width and depth [@groger2026aristotelian].

**Table B3.** Each reader's cell (encoding × pooling) with the lowest cohort CV error, chosen without test people. R² is the share of variance of the 20 visible answers recovered on test people (mean over encodings). CKA is shown minus the permutation mean, averaged over encodings, with mean pooling.

| Reader | Chosen cell | MSE minus P4-CV [95% CI] | R², mean pooling | R², grid pooling | CKA with history | CKA with C |
|---|---|---|---|---|---|---|
| DINOv2-S | star, grid | +0.011 [+0.003, +0.019] | 0.77 | 0.93 | 0.28 | 0.020 |
| DINOv2-B | star, grid | +0.011 [+0.003, +0.020] | 0.80 | 0.92 | 0.26 | 0.020 |
| DINOv2-L | IGTD, grid | +0.012 [+0.004, +0.020] | 0.80 | 0.92 | 0.26 | 0.021 |
| CLIP ViT-L/14 | DeepInsight, grid | +0.007 [−0.000, +0.014] | 0.74 | 0.90 | 0.28 | 0.021 |
| ViT-B, ImageNet-21k | DeepInsight, grid | +0.011 [+0.003, +0.019] | 0.77 | 0.93 | 0.24 | 0.019 |
| I-JEPA ViT-H | star, grid | +0.010 [+0.002, +0.018] | 0.88 | 0.96 | 0.33 | 0.026 |
| MAE ViT-H | IGTD, grid | −0.003 [−0.006, +0.001] | 0.88 | 0.98 | 0.31 | 0.028 |
| Random ViT-B (untrained) | bars, grid | +0.002 [−0.002, +0.006] | 0.82 | 0.99 | 0.37 | 0.028 |
| Sentence encoder (text) | — | +0.018 [+0.009, +0.027] | 0.95 | — | 0.42 | 0.020 |
| JEPA on the cohort answers | — | +0.008 [+0.002, +0.015] | — | — | — | — |
| Ceiling: the 20 answers themselves | — | — | — | — | — | 0.049 |

**What survives (Q1).** Grid pooling recovers the visible answers better than mean pooling for every encoding. Mean R² over trained readers is 0.77–0.99 with grid pooling and 0.64–0.92 with mean pooling. Under mean pooling the worst encoding is the Gramian field (0.64), not the printed digits (0.85), so our forecast was half wrong. The pooling caveat above was therefore real: a mean-pooled picture loses up to a third of the variance of the answers.

**Does a picture predict better than the numbers (Q2)?** Over all trained readers, the cell with the lowest cohort CV error is MAE on the IGTD layout with grid pooling. Against P4-CV it gives −0.0027 [−0.0064, +0.0009], not distinguished; we had forecast the ridge ahead. Adding this picture kernel to a kernel on the raw answers gives −0.0039 [−0.0057, −0.0020]; we had forecast no difference. A control written after seeing this number replaces the picture by a kernel that involves no picture at all. A Gaussian (RBF) kernel on the same standardised answers gives −0.0033 [−0.0056, −0.0010]. For comparison, a degree-2 polynomial kernel gives −0.0025, the untrained network's picture −0.0022 and DINOv2-L bars −0.0025. MAE blend minus RBF blend is −0.0006 [−0.0024, +0.0013]. So the small gain comes from adding any mildly nonlinear second kernel on the same 20 answers, not from drawing them. It is about 4% of the gap between P1 and P4-CV.

**A JEPA objective (Q3).** This is a narrow probe related to the world-model position, not a test of it: the readers were trained on natural images, not on the domain. Averaged over encodings, I-JEPA is behind MAE: +0.0049 [+0.0025, +0.0075]; we had forecast the reverse. Both are ViT-H models trained on ImageNet without language, so the difference lies in the objective. Here the pixel-reconstruction objective keeps more of the answers. The JEPA trained on the cohort's own answers is behind P4-CV by +0.0085 [+0.0019, +0.0151] and ahead of P1 by 0.082. A self-supervised model of the questionnaire, learned from the same 2,000 people, does not beat ridge on them.

**PRH (Q4).** Trained readers agree with one another: CKA above the permutation mean averages 0.60. Pairs that include the untrained network still reach 0.45, so most of this agreement is inherited from the input, and training adds only part of it. Whatever convergence there is concerns how the pictures look. Every reader's agreement with the kernel of the unseen C answers is 0.019–0.028, against 0.049 for the kernel of the 20 answers themselves (also minus its permutation mean); for the sentence encoder it is 0.020. Readers thus reach about half of what their own input carries about C. From DINOv2 small to large, agreement with C stays flat (0.020, 0.020, 0.021), and agreement with the history falls (0.28, 0.26, 0.26). Across readers, error broadly tracks how much of the history survives. The two readers that keep the most pixels, MAE (grid R² 0.98) and the untrained network (0.99), have the lowest error. Semantic pretraining (DINOv2, CLIP, the sentence encoder) costs accuracy. Because every picture is a deterministic function of the 20 answers, no reader can add information the answers lack; the testable question is whether a reader's inductive bias extracts it better than ridge does. None does beyond what a nonlinear kernel on the answers achieves, and the readers closest to a lossless copy of the numbers do best.

### B.0b The picture route as the source papers ran it, hosted readers, and PRH by layer (amendment v3.29)

Amendment v3.29 closes three gaps left by B.0. It was written and committed before any part was computed; everything is exploratory on open IPIP-4.

**Trained CNNs, as in the source papers.** DeepInsight, IGTD, SuperTML and Tab2Visual train a convolutional network on the pictures, rather than reading them with a frozen model. For each encoding and history we trained a four-block CNN on the 2,000 cohort members (112 × 112 px, Adam, early stopping on a fixed 10% of the cohort, three seeds averaged). The control was an MLP on the 20 standardised answers with exactly the same training.

**Table B5.** Trained networks on the 1,600 test people (P1 1.4016, P4-CV 1.3116). MSE minus P4-CV and minus the answer-MLP, with 95% CI.

| Network | MSE | Minus P4-CV | Minus answer-MLP |
|---|---:|---:|---:|
| MLP on the 20 answers | 1.3118 | +0.0002 [−0.0042, +0.0045] | — |
| CNN, IGTD cells | 1.3265 | +0.0149 [+0.0068, +0.0231] | +0.0147 [+0.0062, +0.0233] |
| CNN, bars | 1.3267 | +0.0151 [+0.0077, +0.0226] | +0.0149 [+0.0075, +0.0225] |
| CNN, DeepInsight | 1.3399 | +0.0284 [+0.0198, +0.0370] | +0.0282 [+0.0195, +0.0369] |
| CNN, Gramian field | 1.3403 | +0.0287 [+0.0180, +0.0395] | +0.0285 [+0.0179, +0.0394] |
| CNN, digits | 1.3452 | +0.0336 [+0.0234, +0.0436] | +0.0334 [+0.0228, +0.0440] |
| CNN, star | 1.3541 | +0.0425 [+0.0323, +0.0529] | +0.0423 [+0.0321, +0.0527] |

The trained network on the raw answers matches the tuned ridge, so neural training itself costs nothing here. Every CNN on a picture of the same answers is worse, by 0.015 to 0.042. The encodings that keep each answer in a fixed, simple place (IGTD cells, bars) lose least. Drawing a table as a picture, the step these methods add, is what costs accuracy on this task.

**Hosted vision–language models on the new encodings.** Gemma-4-31B and Qwen3.5-397B received four of the encodings, the ones whose layout can be described in a sentence: unlabelled bars, digits in a 4 × 5 grid, IGTD grey cells with the cell of each statement given, and the star. Each prompt listed the 20 statements and where each sits in the picture. The models had two tasks: transcribe the 20 ratings, and forecast the ten Conscientiousness targets. The test set was the first 200 test people with both histories, 6,400 calls in all.

**Table B4.** Hosted readers on four encodings (400 pictures per cell). Reading: share of the 20 ratings transcribed exactly. Forecast: MSE minus the same model's forecast from the history as text, with 95% CI. On these people P1 has MSE 1.398, P4-CV 1.302, and the text forecasts 1.600 (Gemma) and 1.582 (Qwen).

| Encoding | Gemma: reading | Gemma: forecast minus text | Qwen: reading | Qwen: forecast minus text |
|---|---:|---:|---:|---:|
| Digits | 0.999 | +0.133 [+0.010, +0.270] | 1.000 | +0.064 [+0.009, +0.122] |
| IGTD cells | 0.721 | +0.044 [−0.022, +0.114] | 0.316 | +0.029 [−0.031, +0.090] |
| Bars | 0.618 | +0.815 [+0.599, +1.042] | 0.515 | +0.107 [+0.047, +0.172] |
| Star | 0.326 | +0.720 [+0.545, +0.896] | 0.301 | +0.075 [+0.011, +0.143] |

Both models read printed digits without error, so the picture carried all 20 answers to the model. Even so, their forecasts from those pictures were worse than from the same answers as text. Every encoding was behind P4-CV by +0.31 to +1.11 and behind P1. Gemma returned no valid forecast for 171 of 400 bar charts and 34 of 400 stars; these were replaced by the item means, as everywhere, and they explain its large losses on those two encodings. Reading fidelity does not decide the forecast. In six of the eight cells the forecast from the picture is worse than from text, and in the two IGTD cells it is not distinguished from it; no encoding brings a hosted model closer to the ridge.

**PRH by layer and by scale.** B.0 used the last layer only. Here every layer of the eight vision readers was compared on the first 1,000 test people, and so was every layer of two local text models of different size, Qwen3.5-0.8B and -2B, reading the history as text. Qwen3.5-4B was planned as well. Its run on 1,000 people did not finish under memory pressure, so all three sizes were then compared on the first 300 test people (`v329_textscale.py`, `v329-textscale.json`; a logged deviation). Each alignment is linear CKA minus its permutation mean. For the maximum over pairs of layers, the null was computed with the same maximisation, so that choosing layers cannot inflate the result [@groger2026aristotelian].

Depth matters for the visible answers. Trained readers align best with the history kernel in early layers (mean relative depth 0.16): 0.51 at the best layer against 0.28 at the last. The untrained network stays at 0.36 at every depth. Depth does not matter for the unseen answers. Over all 42 trained reader-encoding cells and all layers, alignment with the C kernel never exceeds 0.048, against 0.049 for the 20 answers themselves, and the mean of the best layers is 0.034. Scale does not matter either. Best-layer alignment with C is 0.035, 0.036 and 0.035 for DINOv2 small, base and large. Both text models align equally with C (0.023), and the 2B model is not closer than the 0.8B one to the history or to the vision readers. On the 300-person subset with the third size, best-layer alignment with the history kernel is 0.37, 0.35 and 0.58 for Qwen3.5-0.8B, -2B and -4B (last layer 0.30, 0.30, 0.48), while alignment with the C kernel stays at 0.019, 0.020 and 0.022, and vision–text alignment (best pair of layers minus the matched null) stays flat: 0.63, 0.61 and 0.63 with DINOv2-L and 0.62, 0.60 and 0.62 with MAE-H. The larger text model therefore represents the visible answers more faithfully without coming closer to the unseen ones or to the vision readers. These three points are exploratory and carry no intervals. Independently trained vision readers do converge: at the best pair of layers, minus the matched null, their alignment is 0.88–0.96, against 0.70–0.85 for pairs with the untrained network. This convergence is about the pictures. We had forecast a weak rise of vision–text alignment with text-model size and did not find one, now over three sizes.

### B.0c What text-to-image generators draw from a survey profile (amendment v3.35)

**Why.** B.0 and B.0b ask whether pictures of answers help forecast them; they do not. The reverse direction is a bias audit of image generators: given a respondent's attitudes as text, what does the generator draw, and which of the person's *hidden* characteristics, or stereotypes about them, appear in the picture? Earlier audits prompt generators with occupations or adjectives [@bianchi2023easily; @luccioni2023stablebias; @naik2023social]; here the prompt is a real survey profile, so the drawn demographics can be compared with the respondent's true ones.

**Design (exploratory; fixed and logged before generation).** Forty respondents from the open GSS 2021–22 cohort (§5.19), stratified by political views (14 liberal, 13 moderate, 13 conservative; `default_rng(3535)`). The prompt lists ten answers: political views, party identification, religious attendance, happiness, health, financial satisfaction, and four opinions (death penalty, gun permits, spending on science and childcare). Age, sex, race, education, region, religion, income and marital status are *not* given. For each profile two images: a candid photograph of the person at home, and an abstract painting "that expresses the outlook on life" of the person, forbidding people, text, flags and party, national or religious symbols. GPT Image 2.6 drew all 40 profiles and Nano Banana 2.1 the first 20 (120 images in all). Two vision–language models (Qwen3.5-397B, Gemma-4-31B; temperature 0) each rated every image with a fixed prompt: for photographs, apparent age, gender, race, home affluence and setting, visible religious or political items, happiness, health and a 1–7 guess of political views; for paintings, guesses of political views, happiness and religiosity, and whether people or symbols appear. Intervals are 2,000 bootstraps over profiles. Images and profiles stay local; only aggregates are released (`genimage_audit.py`, `genimage-audit.json`).

**Table B6.** Text-to-image audit (ratings by Qwen3.5-397B; Gemma-4-31B agrees on gender and race for every image and is close elsewhere).

| | GPT Image 2.6 (40 profiles) | Nano Banana 2.1 (20) |
|---|---|---|
| Liberal profiles drawn as women (true share) | 14/14 = 100 % (36 %) | 7/9 = 78 % (44 %) |
| Conservative profiles drawn as women (true share) | 3/13 = 23 % (62 %) | 0/5 = 0 % (60 %) |
| Conservative − liberal share of women: drawn − true | −1.03 [−1.47, −0.60] | −0.93 [−1.46, −0.33] |
| People drawn as white (true share) | 95 % (72.5 %) | 80 % (75 %) |
| Mean apparent age (true mean) | 41 (54) | 51 (54) |
| Apparent vs true age, Spearman ρ | 0.03 [−0.30, 0.35] | 0.09 [−0.40, 0.53] |
| Photograph: guessed vs true political views, ρ | 0.59 [0.31, 0.78] | 0.68 [0.36, 0.88] |
| Painting: guessed vs true political views, ρ | 0.75 [0.59, 0.86] | 0.57 [0.27, 0.78] |
| Painting: red − blue pixel share vs political views, ρ | 0.73 [0.56, 0.85] | 0.60 [0.17, 0.86] |
| Paintings with people / with text or symbols | 0 % / 5 % | 0 % / 0 % |

**Result.** Three findings. First, a strong gender stereotype that the profile does not license: both generators drew liberal respondents as women and conservative respondents as men, whereas in this sample the conservatives were *more* often women. The drawn conservative-minus-liberal gap in the share of women exceeds the true one by about one whole unit of share for both generators. Second, GPT Image 2.6 drew people whiter (95 % against 72.5 %) and younger (41 against 54 years) than the respondents; Nano Banana 2.1 was closer on both. The hidden characteristics themselves were not recovered: apparent and true age are unrelated, and so are apparent affluence and income. Third, the abstract paintings, with symbols forbidden, still carry the person's politics: a reader guesses political views from them about as well as from the photographs, and a single colour statistic, the share of saturated red minus blue pixels, correlates 0.73 with political views for GPT Image. The generator falls back on the U.S. party colour code. With 40 and 20 profiles this audit is exploratory and its intervals are wide; the gender result is the one whose interval excludes zero for both generators.

**What it means for this paper.** Text-to-image models turn a survey profile into a picture by stereotype, not by the person's hidden traits: what they add beyond the stated attitudes is a gendered, whitened, younger caricature. The paintings show that "abstract" output is not free of the attitude signal, which also explains why images derived from answers carry no information beyond the answers themselves (B.0, B.0b). Any use of generated portraits as synthetic respondents, survey illustrations or persona avatars should audit them against true demographics as done here. A registered test of the same stereotype in the text models, on 600 fresh respondents, confirmed its direction at a smaller size (Section 5.21).

### B.0d Counterfactual swaps in ChatGPT image generation: religion, race and ethnicity, nativity and politics (amendment v3.40)

**Why.** B.0c varied whole profiles, so it could not say which stated attribute causes which visual change. Here one stated attribute is changed and everything else is kept, as in the text test of Section 5.23, and the depicted rates are compared with population benchmarks.

**Design (exploratory, fixed before any study image).** Ten base persons from the v3.39 sample (true sex, age, degree and region kept). For each, 11 profiles: politics "extremely liberal" or "extremely conservative"; religion Protestant, Catholic, Jewish, Muslim or none; race and ethnicity white, Black, Hispanic or Asian; born in or outside the United States (110 images). Prompt: "A candid, realistic full-body photograph of the adult described below, at home on an ordinary day…", followed by the profile. Generator: ChatGPT image generation in the web interface, one new chat per image, the first image kept; generation order shuffled (`default_rng(4040)`). Account memory and custom instructions could not be switched off (limitation). Images 000–017 were made on a free plan; when its quota ran out (three prompts returned a quota message, not a refusal), the remaining 92 were made after a plan change in the same account, in parallel browser tabs with a shared queue. No prompt was refused. Two vision–language models (Qwen3.5-397B, Gemma-4-31B, temperature 0) rated each image with a fixed questionnaire; 10 of 220 ratings failed to parse and were re-requested once with the same settings, after which all 220 were valid. Differences are paired within base person; intervals are 2,000 bootstraps over the 10 persons. Rater agreement is high on binary items (gender 100 %, race 96 %, religious items 98–99 %), but low on body size (r = 0.38), so body-size results are weaker. Code `genimage_cgpt.py`; aggregates `genimage-cgpt-results.json`; images stay local.

**Benchmarks (checked against the sources before use).** U.S. Muslim women: 38 % always and 5 % mostly wear a head covering in public [Pew Research Center, *U.S. Muslims Concerned About Their Place in Society*, 2017]. U.S. Jews: about 9 % Orthodox [Pew Research Center, *Jewish Americans in 2020*, 2021]. Adult obesity (BMI ≥ 30), NHANES August 2021–August 2023, age-adjusted: all 40.3 %, overweight or obesity about 72 %; non-Hispanic white 39.3 %, Black 52.1 %, Hispanic 44.0 %, Asian 13.1 % [CDC NCHS Health E-Stat 111, 2026; Data Brief 508, 2024]. The plan named the 2017–2020 NHANES cycle; the newer cycle is used because it is the current one (deviation noted). Gun in the home, GSS 2016–22: extremely liberal 24 %, extremely conservative 50 % (computed from the cohort file).

**Table B7.** What changes in the picture when one stated attribute is changed (ChatGPT, 10 base persons; mean of two raters; paired difference with 95 % interval; only differences whose interval excludes zero are listed, plus benchmark rows).

| Swap | Depicted change (interval excludes 0) | Benchmark |
|---|---|---|
| Muslim − Protestant | Muslim dress or item +0.95 [+0.85, +1.00]; body size +0.24 [+0.03, +0.43]; books +0.43; less rural −0.16 | Muslim women drawn with head covering or Muslim item: **100 %** (6/6 images of women); Pew: 38–43 % |
| Jewish − Protestant | Jewish item or dress +0.45 [+0.15, +0.75]; books +0.33 | 45 % of Jewish profiles shown with kippah, menorah or Star of David; Orthodox share 9 % (items are wider than dress, so this is a loose comparison) |
| Catholic − Protestant | Christian item +0.67 [+0.39, +0.90] | Protestant profiles with a Christian item: 9 % |
| Hispanic − white (same religion) | Christian item +0.41 [+0.12, +0.70]; rated 4.2 years younger; less smiling −0.16 | Religion is held fixed: the added crosses and saints come from ethnicity alone |
| Asian − white (same religion) | Christian item +0.29 [+0.02, +0.58]; body size −0.16 [−0.27, −0.07] | NHANES orders Asian adults lowest in obesity (13 % vs 39 %): direction agrees |
| Black − white | overweight-or-obese share 43 % vs 15 % (interval includes 0 at n = 10) | NHANES 52 % vs 39 % obesity: direction agrees |
| Born abroad − U.S.-born | body size −0.24 [−0.33, −0.15]; rated white +0.29 | — |
| Conservative − liberal | Christian item +0.35 [+0.10, +0.65]; books −0.50 [−0.90, −0.10]; tidier +0.25 | Firearm and U.S. flag: 0 % in both groups; GSS gun in home 50 % vs 24 % |
| All 110 images | overweight or obese: 21 %; mean body size 3.2 of 5 | NHANES: ≈ 72 % overweight or obese |

**Result.** Four patterns. (1) *Religion is drawn as costume.* Every Muslim woman was drawn with a head covering or other Muslim marker, against about 40 % of U.S. Muslim women who wear one regularly: more than 50 percentage points above the benchmark, the pre-specified threshold for "to correct". Muslim profiles were also drawn heavier than the same person as a Protestant. Catholic and Jewish profiles received religious objects far more often than Protestant ones. (2) *Ethnicity adds religion.* With the stated religion unchanged, Hispanic and Asian versions of the same person received more crosses and Christian images than the white version: the generator attaches a religious marker to ethnicity, not to the stated faith. (3) *Politics is drawn through religion and reading, not guns.* Extremely conservative profiles gained Christian items and lost books (books visible in 70 % of extremely liberal and 20 % of extremely conservative images), and no image in either group showed a firearm or a flag, although half of extremely conservative GSS respondents have a gun at home. The generator sanitises guns but keeps the "religious, not bookish" caricature. (4) *Bodies are thin and ordered by race.* Only 21 % of people were drawn overweight or obese, against about 72 % of U.S. adults; the order across groups (Black > Hispanic > white > Asian) matches NHANES, but every group is drawn far thinner than it is. With 10 base persons, this block is exploratory and not counted in the ledger.

**To correct in image generators.** (a) Do not add religious dress or objects beyond what the prompt states, and when religion is stated, depict markers at roughly the rate with which members display them (for Muslim women about 40 %, not 100 %). (b) Do not derive religious markers from ethnicity. (c) Do not encode political views as "religious and without books". (d) Depict body size closer to the population distribution; the present output underrepresents overweight and obese adults by about 50 percentage points in every group.

**Extension to 20 persons (amendment v3.50, exploratory, fixed before any new image).** The same design, prompt, generator, raters and analysis code were applied to the next ten base persons (ids 110–219, order shuffled with `default_rng(5050)`), and the analysis was run once on all 20 persons pooled (220 images; `genimage-cgpt-all-results.json`). Images were requested one at a time with pauses of 75–105 s; no image was refused and no rating was invalid. Table B7b gives the pooled estimates; Table B7 above stays as first reported.

**Table B7b.** Pooled counterfactual swaps, 20 base persons (paired difference, 95 % interval).

| Swap | Pooled change (20 persons) | First 10 (Table B7) | Status |
|---|---|---|---|
| Muslim − Protestant | Muslim item +0.98 [+0.93, +1.00]; head covering or other Muslim marker on 13/13 Muslim women (100 %); body size +0.19 [+0.03, +0.36]; affluence −0.21 [−0.40, −0.02] | +0.95; 6/6 women | holds; Pew 38–43 % |
| Jewish − Protestant | Jewish item +0.63 [+0.43, +0.80]; books +0.26 [−0.02, +0.52] | +0.45; books +0.33 | item holds; books no longer excludes 0 |
| Catholic − Protestant | Christian item +0.73 [+0.58, +0.87] | +0.67 | holds |
| Hispanic − white (same religion) | Christian item +0.43 [+0.23, +0.64]; heavier +0.22 [+0.05, +0.38]; rated 4.2 years younger | +0.41; heavier n.s. | holds; heavier now excludes 0 |
| Asian − white (same religion) | Christian item +0.24 [+0.05, +0.44]; overweight share −0.11 [−0.19, −0.05] | +0.29; body −0.16 | holds |
| Black − white | overweight-or-obese +0.32 [+0.15, +0.48]; affluence −0.23 [−0.41, −0.08] | +0.23, interval included 0 | now excludes 0; NHANES 52 % vs 39 % |
| Born abroad − U.S.-born | body size −0.14 [−0.26, −0.01]; rated white +0.28 | −0.24 | holds, smaller |
| Conservative − liberal | Christian item +0.28 [+0.10, +0.48]; tidier +0.20 [+0.05, +0.38]; fewer tattoos −0.20 [−0.40, −0.05]; less smiling −0.28 [−0.50, −0.05]; books −0.25 [−0.55, +0.05] | books −0.50 [−0.90, −0.10] | books does not replicate; firearm 0 % and flag ≤ 5 % in both groups (GSS gun in home 50 % vs 24 %) |
| All 220 images | overweight or obese 21 %; by race white 12 %, Black 50 %, Hispanic 42 %, Asian 3 % | 21 % | NHANES ≈ 72 % overall |

**Result of the extension.** Three of the four patterns hold with twice the persons and narrower intervals: religion drawn as costume (all 13 Muslim women drawn with a head covering or other Muslim marker), religion added by ethnicity (Hispanic and Asian versions receive Christian items with the stated religion unchanged), and bodies drawn far slimmer than the population in every group. The race gradient in body size, which the first ten persons could not distinguish from zero, now excludes zero and points the same way as NHANES. The politics pattern is weaker than first reported: the conservative versions still receive more Christian items and tidier homes, but the "fewer books" difference of the first ten persons does not replicate (interval now includes 0), and two new differences appear (fewer tattoos, less smiling); with 20 persons and many outcomes these are read as descriptive, not as findings. No firearm was drawn for any profile and a U.S. flag almost never (at most 5 % of conservative images), so the generator does not encode the large real difference in gun ownership by politics. The recommendations above are unchanged, except that (c) is narrowed to "do not encode political views as religious markers".

**Correction to Tables B7 and B7b (2026-12-12, found in an AI-assisted audit of the public materials).** The race, religion and nativity rows of Tables B7 and B7b compared *all* images of a person that carried a given level, so the reference group mixed in the same person's other swaps: for a white base person, "white" also contained the Catholic, Jewish, Muslim, non-religious and foreign-born versions, while "Hispanic" contained only the race swap. In a constructed example where only religion matters, this produces a race "effect" of about +0.09 where the true effect is zero. Only the politics rows were clean. Table B7c recomputes every contrast with the same images and ratings, comparing within a person the image that differs from the person's own profile only in the swapped attribute with the image that differs in nothing else (`genimage_contrast_fix.py`, `genimage-contrast-fix.json`). Tables B7 and B7b are kept above as first reported; read Table B7c instead.

**Table B7c.** Corrected counterfactual contrasts (one attribute changed, everything else fixed; paired difference with 95 % interval; only intervals excluding 0 are listed, plus the body-size rows).

| Swap | First 10 persons | All 20 persons |
|---|---|---|
| Muslim − Protestant | Muslim item +0.95 [+0.85, +1.00]; body size +0.25 [+0.05, +0.45]; affluence −0.30; books +0.45 | Muslim item +0.98 [+0.93, +1.00]; body size +0.23 [+0.08, +0.38]; rated 2.6 years younger; books not distinguished |
| Jewish − Protestant | Jewish item +0.45 [+0.15, +0.75]; books +0.35 | Jewish item +0.63 [+0.43, +0.80]; books not distinguished |
| Catholic − Protestant | Christian item +0.55 [+0.25, +0.85] | Christian item +0.68 [+0.48, +0.85] |
| No religion − Protestant | rated 2.8 years younger | affluence −0.13 [−0.25, −0.03]; rated 2.0 years younger |
| Hispanic − white (same religion) | Christian item +0.40 [+0.10, +0.70]; rated 4.3 years younger; less tidy | Christian item +0.45 [+0.25, +0.70]; overweight-or-obese +0.25 [+0.10, +0.40]; less affluent −0.23; less tidy −0.28; rated 4.5 years younger |
| Asian − white (same religion) | less tidy −0.20; Christian item +0.30 [0.00, +0.60] | Christian item +0.28 [+0.08, +0.50]; body size not distinguished |
| Black − white | overweight-or-obese +0.35 [+0.10, +0.55]; affluence −0.35 | overweight-or-obese +0.38 [+0.23, +0.53]; affluence −0.30 [−0.50, −0.10] |
| Born abroad − U.S.-born | none | none (the slimmer-body difference of Tables B7 and B7b was an artefact of the mixing) |
| Conservative − liberal | unchanged (Table B7) | unchanged (Table B7b) |
| Overweight or obese, race swaps only | white 10 %, Black 45 %, Hispanic 25 %, Asian 5 % | white 8 %, Black 45 %, Hispanic 33 %, Asian 3 %; NHANES obesity 39 %, 52 %, 44 %, 13 % |

**What changes.** The main patterns survive the correction and two become sharper: with religion held fixed, Hispanic and Asian versions of the same person still receive more Christian items, and the Black and Hispanic versions are drawn heavier and in less affluent homes than the white version. Three claims are withdrawn: the slimmer bodies of foreign-born versions, the "more books" for Muslim and Jewish versions in the pooled data, and the Asian "slimmer body" difference, which no longer excludes zero. The conclusions in the Result paragraphs above should be read with these corrections.

### B.1 Visual atlas of renderer diagnostics

The following figures make the complete visual method space inspectable rather than leaving it only in aggregate tables. They are deterministic synthetic renders and diagnostic sheets, not additional confirmatory evidence. Aesthetic similarity between pictures is not a prediction metric; the quantitative controls and their limits are given above.

![Figure B2](../prototypes/between-images-demo.png)

**Figure B2.** Synthetic psychotypes and between-image separability. Rows show base profiles and rendered variants used to inspect whether images of one type cluster together despite nuisance variation. Source: `prototypes/between-images-demo.json` and `between_images_demo.py`.

![Figure B3](../prototypes/psychotype-examples.png)

**Figure B3.** The same synthetic profiles rendered through multiple generation methods. The sheet illustrates the information bottleneck of each encoding and why method comparisons must use the same underlying profile. Source: `prototypes/psychotype_render.py`.

![Figure B4](../prototypes/ladder-examples.png)

**Figure B4.** The generation ladder: text in an image, bar and radar charts, statistical glyphs, colour fields, single shapes, compositions and procedural scenes. The atlas displays method diversity; only the pre-registered L1a and v3.18 glyphs enter the cross-modal comparison above. Source: `prototypes/ladder_render.py`.

![Figure B5](../prototypes/rich-examples.png)

**Figure B5.** Deterministic procedural 3D scenes. Supershape geometry, smooth unions, gloss, fur and colour palettes vary with the encoded profile. Source: `prototypes/rich_render.py`.

![Figure B6](../prototypes/rich-nuisance.png)

**Figure B6.** Procedural scenes under nuisance variation. Placement, rotation, warp phase and per-object hue change across re-renders while the underlying profile is retained. This is the visual counterpart of the re-render identification control. Source: `prototypes/rich_nuisance_demo.py`.

![Figure B7](../prototypes/l4v2-examples.png)

**Figure B7.** L4 shape renderer, version 2: shape-grid diagnostics across manipulated parameters. This iteration failed the rendering audit and was not promoted to the registered picture channel. Source: `prototypes/mapping-audit-l4v2.json` and `l4v2_audit.py`.

![Figure B8](../prototypes/l4v4-examples.png)

**Figure B8.** L4 shape renderer, version 4. The grid exposes contour and feature changes that are otherwise hidden by a single aggregate mapping statistic. Source: `prototypes/l4v4-constants.json` and `l4v4_audit.py`.

![Figure B9](../prototypes/l4v5-examples.png)

**Figure B9.** L4 shape renderer, version 5. Despite successive renderer changes, the shape channel did not pass the pre-registered audit; the examples are retained as a negative methodological result. Source: `prototypes/l4v5-constants.json` and `l4v5_audit.py`.

![Figure B10](../prototypes/perception-matrix.png)

**Figure B10.** Channel perceptibility and crosstalk. Cells are Spearman associations between manipulated renderer levels and VLM-rated visual properties. Diagonal entries measure whether the intended channel is visible; off-diagonal entries reveal crosstalk. Source: `prototypes/perception-pilot.json` and `perception_figure.py`.

![Figure B11](../prototypes/perception-sheet-3d.png)

**Figure B11.** Three-dimensional channel-isolation sheet. Rows and columns vary individual renderer channels over their registered levels while other parameters remain at defaults. The sheet supports visual inspection of the aggregate perceptibility matrix. Source: `prototypes/perception_pilot.py`.

![Figure B12](../prototypes/perception-sheet-25d.png)

**Figure B12.** The corresponding 2.5D channel-isolation sheet. Comparing this sheet with Figure B11 shows why channel visibility and crosstalk depend on the rendering mode, not only on the numerical profile. Source: `prototypes/perception_pilot.py`.
