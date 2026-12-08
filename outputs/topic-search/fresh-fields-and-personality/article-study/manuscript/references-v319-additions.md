<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# Additions to bibliography v3.19 and verification [CHECK]

Date: 2026-12-06. Added 16 entries to the "v3.19 additions" block at the end of `references-preprint-v3.bib`. Existing entries were not changed. Before adding each entry, it was verified against the Crossref DOI record, and where necessary, also against OpenAlex, arXiv API, the PMLR page, or the full text. Entries that could not be verified are not in the .bib file. All non-ASCII characters are LaTeX-escaped, brackets are balanced, and there are no duplicate keys (47 keys in total).

How to read the "Status" column:
- **✔ meta** — authors, year, title, journal, volume, issue, pages, and DOI match Crossref;
- **✔ abstract** — content verified against the abstract;
- **✔ text** — required sections read in the full text;
- **◐** — only metadata verified; text is behind a paywall.

## 1. Labels in the manuscript, keys, and status

| Label in the manuscript | Key | Status | Verification source |
|---|---|---|---|
| S3:67 `[CITE: Cronbach 1955 …]` | `cronbach1955processes` | ✔ meta; ◐ content | Crossref 10.1037/h0044919 (Psych. Bull. 52(3), 177–193). No abstract in Crossref or OpenAlex; text is paywalled |
| S3:67 (additional) | `cronbach1953profiles` | ✔ meta; ◐ content | Crossref 10.1037/h0057173 (Psych. Bull. 50(6), 456–473) |
| S3:67 `Furr 2008` | `furr2008profile` | ✔ meta, ✔ abstract | Crossref 10.1111/j.1467-6494.2008.00521.x (J. Pers. 76(5), 1267–1316) |
| S3:67 `Biesanz 2010` | `biesanz2010social` | ✔ meta, ✔ abstract | Crossref 10.1080/00273171.2010.519262 (MBR 45(5), 853–885); abstract from OpenAlex |
| S1:3 `[CHECK: Argyle et al. 2023 …]` | `argyle2023silicon` | ✔ meta, ✔ abstract | Crossref 10.1017/pan.2023.2 (Pol. Anal. 31(3), 337–351) |
| S1:3, S2:24 `Bisbee et al. 2024` | `bisbee2024synthetic` | ✔ meta, ✔ abstract | Crossref 10.1017/pan.2024.5 (Pol. Anal. 32(4), 401–416) |
| S1:3, S2:24 `Santurkar et al. 2023` | `santurkar2023opinions` | ✔ meta, ✔ abstract | PMLR v202, 29971–30004 (meta tags of page proceedings.mlr.press/v202/santurkar23a); arXiv 2303.17548 |
| S1:3, S2:24 `Dominguez-Olmedo et al. 2024` | `dominguezolmedo2024questioning` | ✔ meta, ✔ abstract | Crossref 10.52202/079017-1458 (NeurIPS 37, 45850–45878); abstract from arXiv 2306.07951v4 |
| S1:3, S2:24 `Wang, Morgenstern & Dickerson 2025` | `wang2025misportray` | ✔ meta, ✔ abstract | Crossref 10.1038/s42256-025-00986-z (NMI 7(3), 400–411); abstract from arXiv 2402.01908v3 |
| S2:24, additional strong critic | `boelaert2025machinebias` | ✔ meta, ✔ abstract | Crossref 10.1177/00491241251330582 (SMR 54(3), 1156–1196) |
| S2:24, additional strong critic | `cummins2026flexibility` | ✔ meta, ✔ abstract | Crossref 10.1177/25152459261461505 (AMPPS 9(3), 2026, article number) |
| S2:28 `[CHECK: arXiv 2305.09620; not in .bib]` (Kim & Lee) | `kim2026augmented` | ✔ meta, ✔ text | Crossref 10.1177/00811750261506352 (Sociological Methodology, online first 2026‑11‑28, without volume); arXiv 2305.09620v4, Results section |
| S2:32 `Rosenbusch et al. 2020` | `rosenbusch2020semantic` | ✔ meta, ✔ abstract | Crossref 10.1037/met0000244 (Psych. Methods 25(3), 380–392); abstract from OpenAlex |
| S2:32 `Wulff & Mata 2025` | `wulff2025incommensurability` | ✔ meta, ✔ text | Crossref 10.1038/s41562-024-02089-y (NHB 9(5), 944–954); PDF nature.com (OA) |
| S2:32 `Hommel & Arslan (SurveyBot3000)` | `hommel2025surveybot` | ✔ meta, ✔ abstract, ✔ text (preprint) | Crossref 10.1177/25152459251377093 (AMPPS 8(4), 2025, article number); full text PsyArXiv kjuce_v5. Sage PDF returned 403 |
| S1:11, S2:32 `[CHECK]` `lecun2022path` | unchanged | ✔ text | Copy of PDF OpenReview id=BZ5a1r-kVsf in Wayback (snapshot 2026‑06‑26). See §3 |
| S1:5, S1:7 `[CHECK]` `ahn2026itemmean` | unchanged | ✔ text | arXiv 2608.29455v2 (PDF). See §4 |

Label replacement (proposal):
- **S1:3.** `[CHECK: Argyle …]` → `[@argyle2023silicon]`. `[CITE: Bisbee …]` → `[@bisbee2024synthetic; @santurkar2023opinions; @dominguezolmedo2024questioning; @wang2025misportray]`.
- **S2:24.** Same; optionally add `@boelaert2025machinebias; @cummins2026flexibility`.
- **S2:28.** `[CHECK: arXiv 2305.09620 …]` → `[@kim2026augmented]`.
- **S2:32.** → `[@rosenbusch2020semantic; @wulff2025incommensurability; @hommel2025surveybot]`.
- **S3:67.** → `[@cronbach1955processes; @furr2008profile; @biesanz2010social]`, optionally also `@cronbach1953profiles`.

## 2. What the works claim and how this relates to us

**Cronbach 1955.** The work decomposes the accuracy of judgments about people into four components: elevation, differential elevation, stereotype accuracy, and differential accuracy. There is no abstract and I have not opened the text, so this is a standard summary. This is confirmed by the Biesanz 2010 abstract: "integration of Cronbach's componential approach", and accuracy is divided into normative and distinctive.

**Furr 2008.** Profile similarity must be evaluated together with normativeness and distinctiveness, otherwise confounds arise.

**Biesanz 2010.** SAM model: perceiver accuracy and expressive accuracy are divided into normative and distinctive, according to Cronbach and according to Kenny's social relations model.

**Important amendment to S3:67.** The manuscript states that "L is close to elevation". But L replaces item means with cohort means, that is, it measures error in item means. According to Cronbach, this is elevation plus stereotype accuracy, and according to Furr and Biesanz — normative accuracy. The remainder D corresponds to differential elevation and differential accuracy. The pairing contrast with fixed response style is closest to differential accuracy in Cronbach and to distinctive accuracy in Biesanz. I propose the formulation: "L is close to normative (elevation plus stereotype) accuracy, D to the remaining, distinctive part". Before the final revision, this should be checked against the text of Cronbach 1955 (paid).

**Argyle et al. 2023.** With proper demographic conditioning, GPT‑3 reproduces response distributions of subgroups. The authors call this "algorithmic fidelity", and such samples — "silicon samples". This is a positive position, not a criticism.

**Bisbee et al. 2024.** Mean responses of ChatGPT personas on ANES thermometers are close to real ones. However, variation is lower, regression coefficients differ, responses are sensitive to prompt wording and unstable over time. For us, this is a direct precedent of range compression and correct "level" with incorrect structure.

**Santurkar et al. 2023 (OpinionQA).** Opinions of language models noticeably diverge from opinions of 60 demographic groups in the USA, and this persists even after tuning the model to the group.

**Dominguez-Olmedo et al. 2024.** Responses of 43 models to ACS are determined by biases in order and option labels. After randomization of order, responses tend toward uniform. Therefore, the apparent "representativeness" of subgroups is explained by the closeness of their distributions to uniform.

**Wang, Morgenstern & Dickerson 2025.** Analytically and on 3,200 participants (16 identities, 4 models), the authors show that LLMs misportray and flatten demographic groups. The work is confirmed: NMI 7(3), 400–411.

**Boelaert et al. 2025 (additional).** Models cannot yet replace respondents in opinion research: they have strong bias and low variance on each topic, and the direction of bias changes randomly from topic to topic ("machine bias").

**Cummins 2026 (additional, AMPPS).** Exhaustive search of 252 silicon sample configurations on two scales showed that participant ranking, distributions, and inter-scale correlations strongly depend on configuration choice. Upon rechecking Study 3 from Argyle et al., the correlation of association structures varied from r = .23 to .84. This is close to our topic of analytical flexibility and to comparing structure with human structure.

**Kim & Lee 2026.** Verification via arXiv v4. In the imputation task, Alpaca‑7B achieves an AUC of 0.868, while matrix factorization (MF) achieves 0.856, that is, nearly the same. In retrodiction, 0.862 versus 0.807 for MF and 0.727 for MICE. The manuscript phrase is correct, but for imputation it is worth writing "slightly higher (0.868 vs 0.856)". The article was published in Sociological Methodology, so it is better to cite the journal version.

**Rosenbusch et al. 2020.** Semantic Scale Network finds semantic overlap of scales via latent semantic analysis (LSA), without empirical data. According to the abstract, this is a precedent for "scale overlap by text", not for predicting empirical item correlations. The precedent is weaker than the following two.

**Wulff & Mata 2025.** A fine-tuned MPNet model constructs embeddings for 4,452 IPIP items. Out-of-sample, it predicts absolute empirical correlations at the item level with r ≈ 0.64 (MAE 0.065–0.07), and at the scale level with r ≈ 0.63. In-sample r = 0.96 and 0.92. Only unsigned correlations were evaluated, and this should be stated. Among the validation sets is "BIG5" (5 scales). Possibly, this is the same open IPIP‑50 archive, but this is not confirmed by the article text: the Supplementary materials need to be checked.

**Hommel & Arslan 2025 (SurveyBot3000).** Registered Report in AMPPS 8(4). Bi‑encoder all‑mpnet‑base‑v2 fine-tuned in two stages:
- polarity calibration on SNLI, so that opposite statements yield a negative cosine;
- training on empirical item correlations from 29 open datasets; 80/10/10 split with non-overlapping items, held-out set Bainbridge et al. 2022.

Results. In the pilot, accuracy for item correlations r = .71 (manifest .67), for reliabilities .89, for inter-scale correlations .89. In the pre-registered validation on new items (quota sample of USA; 219 items plus 27 for working people, 30,135 pairs) .59 (manifest .57), .84 and .84; RMSE for item correlations .17. The original SBERT is noticeably worse: .33 in validation, manifest .19 in the pilot. By domain, the minimum is for attitudes (~.34), the maximum in organizational psychology (.75).

**How much Hommel & Arslan anticipate our E11.** In the main, they do anticipate it: the "item ↔ item" structure of the personality questionnaire is restored to a noticeable extent from the item text. Therefore, this cannot be claimed as new; they must be cited as a direct precedent. Differences from our E11:
1. They lack a baseline in the form of a scale key or scale membership. How much precision the known domain × sign structure itself provides has not been measured. Our K_key (mutual‑kNN 0.724, CKA 0.813, about 39–107 people) and the question "do judgments exceed the key" (ΔCKA +0.10…+0.12; partial RSA 0.65–0.74) are new.
2. They use a fine-tuned encoder that learned on empirical correlations. Thus, "from text alone" refers to the input during prediction, not to training. We have explicit judgments from deployed LLMs without fine-tuning versus hidden states and embedders.
3. Their metric is r between predicted and observed correlations across all pairs. We use mutual‑kNN, RSA, CKA, and conversion to N_eq. Their .59–.71 are not directly comparable to our RSA 0.80–0.86: within a single inventory with strong domain structure, the task is easier.
4. Their observation that the original SBERT yields almost no negative cosines ("croissant shape") explains why our undertrained embedders and hidden states lose to the key on the sign-based K_ref. This is worth mentioning in §4.5.
5. Leakage is possible: their training corpus was collected from open repositories, and IPIP‑50 could have entered it (I did not open Supplementary Note 4). This is the same caveat as ours regarding the public nature of the archive.

## 3. [CHECK] `lecun2022path`

The text was read from a PDF copy from OpenReview (id=BZ5a1r-kVsf, Wayback archive snapshot 2026‑06‑26; OpenReview itself returns challenge 403). The document header: "A Path Towards Autonomous Machine Intelligence, Version 0.9.2, 2022-06-27", Yann LeCun. The record metadata in .bib are correct. Its `note` should be updated to add version 0.9.2 and date 2022‑06‑27, and "content not read" should be replaced with "content checked via Wayback copy". I did not edit the record myself: by instruction, one may only add.

**What is in the text.** In §8.2.2 "Could this be a Path towards Machine Common Sense?" (p. 45) it is stated: LLMs possess a large volume of background knowledge from text, "but much of human common-sense knowledge is not represented in any text and results from our interaction with the physical world". Without direct experience of reality, their common sense is "very shallow and can be disconnected from reality".

**What is not in the text in this form.** In §8.3.1 "Scaling is not enough" (p. 46) LeCun does not believe that scaling is enough. But his reasons are different: (1) tokenized generative models are poorly suited for continuous multidimensional signals like video; (2) reasoning is very limited. The thesis "scale will not make up for what is not in the text" is not in this section.

**Conclusion.** Phrase S1:11 "a text-trained model receives only the part of the world that language expresses, and that scale does not repair this" glues together two separate statements and attributes the wrong cause to the second. A correct one-sentence summary:

> LeCun argues that much of human common-sense knowledge is not represented in any text, so that the common sense of text-trained models stays shallow, and, separately, that scaling such models is not enough [@lecun2022path].

Similarly, in S2:32 and S6:44 "text gives only part of the world" is acceptable as a summary of §8.2.2. "Predictive, language-free learning can recover more" corresponds to his overall program (JEPA/H‑JEPA, §8.2.2 — speculatively: "I speculate that common sense may emerge from learning world models…"). The link to scaling is better taken from Balestriero & LeCun.

## 4. [CHECK] `ahn2026itemmean`

Verified against the full text of arXiv 2608.29455v2 (2026‑11‑02). Metadata in .bib is correct.

**Is there a comparison with ridge.** Yes. Ridge (RidgeCV, 13 penalty values, 5 folds) predicts deviation from the item mean based on person records: demographics and numeric blocks from waves 1–3 (personality, cognitive tasks, economic preferences). It is trained on other participants' responses to the target item. Target items are not included in the features. De‑meaned R²:
- ridge: **15.35 %** in Twin‑2K‑500 (49 items) and **9.00 %** in Megastudy (133 items);
- LLM with full person: **5.28 %** and **4.44 %**.

The input itself is the same for ridge and LLM: person records. The difference is that ridge learns from other people's responses to the target item. Therefore, the authors call it a "reference," not a competitor.

**The quote in S1:5 is imprecise.** Verbatim in the main text: "We report the ridge regression as a reference for the signal in the records when such answers are available, not as a competitor on the same information." In SI: "…reports it as a reference rather than as a comparison on equal information". The line in the manuscript "a reference, not a competitor on the same information" is a shortened concatenation without an ellipsis. It should be quoted with an ellipsis ("as a reference … not as a competitor on the same information") or paraphrased without quotation marks. The words "stronger still" are numerically correct.

**Quote in S1:7 is verbatim.** The phrase "A gain at one level does not show a gain at another" is in the text. But "level" in Ahn means correspondence level: item means, prediction spread, person-by-item signal recovery. This is not our L (level = item means). The summary after the colon is correct: during fine-tuning, the spread in Megastudy grows from 63% to 93% of human, while the person-by-item signal drops from 4.31 to 1.71 in Megastudy and from 5.67 to 0.52 in Twin. I recommend explicitly stating that their "level" refers to correspondence levels, otherwise the reader will confuse it with our L.

**S1:5 and S2:24: "item mean beats every LLM surrogate" — a slight exaggeration.** They state: "The item-mean baseline scores higher than the LLM in all four datasets by 1.1 to 2.9 points on 0–100 accuracy scales". The comparison is with predictions released by each original study (main specification; includes predictions by Argyle et al. and a model fine-tuned on 170 studies). Alternative specifications are evaluated by de-meaned R², not against the item mean. Better: "the item mean scores higher than the released LLM predictions in all four data sets".

**The rest in S2:24 is correct:**
- the person-by-item signal is approximately 8.5 times larger than the person signal (54.8 and 6.4 p.p.);
- earlier responses recover 58% of the stable person-by-item signal, LLM about 10%;
- the null model is permutation of predictions between participants within a study (10,000 permutations; R² drops from a maximum of 4.44% to 0.036%).

Their term is "de-meaned R²", not "decentred"; better to use their term.

## 5. Notes for the reviewer

- Full texts of Cronbach 1953/1955, Furr 2008, Biesanz 2010, and Rosenbusch 2020 are paid (OpenAlex: closed). Their content was verified only by abstracts, and for Cronbach — by secondary description in Biesanz.
- For Hommel & Arslan, the journal PDF is unavailable (Sage 403). Numbers were taken from PsyArXiv v5, and they match the journal abstract in Crossref (.71/.89/.89; .59/.84/.84; .17).
- The key `argyle2023silicon` is named by the concept "silicon" rather than by the first word of the title; rename if desired.
- New keys are not reflected in the literature map (`literature-map.md`) and in `references-verified.md`: these files are outside the permitted scope of edits.
