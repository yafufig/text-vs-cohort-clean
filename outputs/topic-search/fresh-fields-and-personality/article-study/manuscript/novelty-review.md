<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# Field Reconciliation: Personal LoRAs and the "Item–Response" Pairing

Procedure: matching with the nearest primary articles. Verification date 2026-12-04.

**Object.** "Survey Personalization with LoRA: Item–Response Pairing, Prediction Error, and Retest Transfer", commit `b6efcc5`. Checked `adapter-identity-abstract.md`, `adapter-identity-evidence.md`, and the frozen `adapter-identity-confirmation.md`. For number reconciliation, `adapter-identity-protocol.md` (pilot), `adapter-identity-ipip-confirmation.md`, `adapter-identity-100np-confirmation.md`, and `adapter-identity-ipip-test.json` were used.

**Central question.** What does a rank-4 personal LoRA, trained on 15–32 responses of a person, retain? Does specifically pairing the response to the item help predict other items of the same person, including in a retest session? Is such a LoRA comparable in standard error to ridge and prompt?

**Subject pairing.** Outcome — person's responses to Big Five and HEXACO questionnaire items. Task type — imputation of missing responses: history is known, target items already exist for other people. Unit of generalization — person; for assignment metric — pair of people. Contribution is methodological and empirical: control via input permutation and comparison with a simple predictor. Search proceeded along two lines: (a) psychometrics, i.e., prediction of missing responses, response style, nuances, and retest; (b) evaluation of LLM personalization and digital twins, where zero controls, shuffled histories, and the distinction between distinguishing people and accuracy are important.

---

> **Amendment after re-verification, December 4, 2026.** A separate check of the full text of arXiv 2608.29455v2 confirmed: the item mean is higher than LLM in all four sets (§2.1, Table 2A), the "person × item" signal is approximately 8.5 times larger than the person signal, previous responses recover 58%, LLM about 10% (§2.2). The numbers "ridge R² 15.35% vs. 5.28%" (only 5.28% found for LLM) and "fine-tuning reduces the signal from 5.67 to 0.52" were **not found** in the text and are not used in the manuscript. The abstract contains only a qualitative statement that fine-tuned models recover this signal worse than the original ones. GEMS Tables 1 and 5 were checked against the PDF: on Twin‑2K, option selection accuracy is 66.36% for few-shot FT (Mistral‑7B) vs. 62.77% for matrix factorization; for the test person, 60% of responses are hidden, while the remaining 40% and all responses of training people are available.

## 1. Search Trail

- **Where searched.** WebSearch in standard and extended modes, full texts of arXiv HTML/PDF, ACL Anthology PDF, PMC, University of Edinburgh repository. Initial candidates taken from `adapter-identity-protocol.md` and the assignment, then search extended beyond the manuscript bibliography.
- **Queries.** «fine-tune LLM predict individual held-out personality questionnaire item responses from other items»; «personal LoRA per user survey responses shuffled control permutation item response personalization evaluation»; «Mõttus personality nuances item residuals retest stability predict item responses»; «response styles predict missing item responses across scales PNAS 2025»; «matrix completion imputation personality questionnaire item responses … collaborative filtering Big Five items»; «LLM digital twin individual-level survey prediction simple regression baseline outperforms fine-tuned language model 2026»; «Twin-2K-500 Toubia … fine-tuned GPT-4.1-mini».
- **Inclusion criterion.** Primary work predicts a specific person's responses to survey or questionnaire items based on their other responses, or provides a control separating individual information from response frequencies and population level. A comparable split is required: person or item held out.
- **Discarded on substance.**
  - Vu, Abdurahman, Bhatia, Ungar, *Findings of EMNLP 2020*, «Predicting Responses to Psychological Questionnaires from Participants' Social Media Posts and Question Text Embeddings». Full text open. Input is social media texts, not response history. Metric is correlation with a mean baseline model (tables 1–2). The question of the contribution of pairing response to item does not arise here.
  - «Unlocking Latent Personalization in LLMs», arXiv 2609.33182. Comparison of one's own user with a substituted one exists, but tasks are generative (HiCUPID, PRISM), and metrics are ROUGE and LLM-judge evaluation (table 2). No questionnaires.
  - Centaur/Psych-101 (Binz et al., *Nature* 2025), SubPOP and «Specializing LLMs to simulate survey response distributions». Discarded by abstracts: source is stepwise choices in cognitive experiments or group distributions, not an individual person's responses to questionnaire items. Full texts were not opened, **not tested**. Absence of a suitable experiment in them is not asserted.
  - Park et al., «Generative agent simulations of 1.000 people» (2024). Agents are conditioned on interviews, not response history. Classified as scale demonstrations. Full text was not opened, **not tested**.
- **Corpus articles, not analogs.** Twin‑2K‑500 (Toubia et al., *Marketing Science* 2025; arXiv 2505.17479; only the abstract page is open, **not tested**) and article 100NP (OSF zgwna_v2; page did not render, **not tested**).

---

## 2. Work Cards

### 2.0. Our work (b6efcc5)

- **Question and main conclusion.** Initial pairing of responses to items helps Qwen3‑0.6B assign centered predictions to the correct people. Confirmed on IPIP‑1 (+0.041 [0.021; 0.060], 800 pairs), IPIP‑2 (+0.047 [0.029; 0.064]) and in the 100NP retest (+0.055 [0.012; 0.101], 122 pairs). On Twin (97 pairs) and HEXACO (52 pairs) the intervals include zero, and the signs of the two stories diverge. By MSE, ridge is better than LoRA everywhere, with a difference of +0.33…+0.62. The prompt on 100NP is also worse than ridge (+0.408).
- **Data.** Twin BFI‑44: 1,655 / 208 / 195 people. HEXACO‑100, retest about 13 days: 208 / 104 / 104. IPIP‑50: two non-overlapping samples of 2,000 training people and 1,600 evaluation people. 100NP: 188 / 245, retest. Total 3,744 questionnaires.
- **Manipulation.** Own LoRA on genuine history is compared with 8 LoRAs on responses permuted within domain and key direction. Both are trained atop a common LoRA fitted on training people.
- **Competitors.** Common adapter, ridge on responses, ridge on histograms, SmolLM2, Qwen2.5 and in-context (only on 100NP, without permutation).
- **Split.** People are closed from training. Histories and targets do not overlap. Target items are known for training people (imputation mode).
- **Replication.** Independent samples: IPIP‑2 repeats IPIP‑1 in the same population, 100NP and HEXACO are different retest corpora. Models and metrics are variants of one design, not replications.
- **Metric.** Centered assignment gain in MSE units, difference "genuine history minus permuted". Intervals are paired bootstrap conditional on trained models. Additionally rank profiles, profiles with unit dispersion and MSE.
- **What is excluded.** Explanation solely by response frequencies in the "domain × key" group and solely by individual mean level, within a specific LoRA recipe. Amplitude scale is not excluded: rank intervals include zero in all corpora.

### 2.1. Ahn, Mao, Lee, «Item-Mean Surrogates: Why Richer Personas Fail to Deliver Individual Fidelity in LLMs as Human Surrogates», arXiv 2608.29455v2 (November 2, 2026)

Full PDF is open.

- **Question and conclusion.** Do richer personas and fine-tuning improve the prediction of an individual's deviation from the item mean? No. De-centered R² is 1.8–10.8%. The baseline "item mean" model is more accurate than the LLM in all four datasets by 1.1–2.9 points (Table 2, Panel A).
- **Data.** Megastudy: 1,728 people, 133 items, 108,160 "person × item" pairs. Twin‑2K‑500: 2,057 people, 49 primary items, repeated in wave 4. SocSci210: 55,751 people in holdout analysis. ANES: 4,256 people (Table 1).
- **Retest decomposition (Twin, §2.2, Fig. 3).** Stable signal constitutes 61.2% of the variance of deviations, noise 38.8%. "Person × item" signal — 54.8 p., person signal — 6.4 p., i.e., approximately 8.5:1. Previous responses to the same items recover 58% of the "person × item" signal, LLM about 10%.
- **Null models.** Item mean. Permutation of predictions between people 10,000 times: de-centered R² drops from 4.44% to no more than 0.036% (§2.1).
- **Ridge.** Ridge on records, trained on other people's responses to the same item and tested on holdout people, yields de-centered R² of 9.00% (Megastudy) and 15.35% (Twin) versus 4.44% and 5.28% for LLM (§3). The authors present ridge "as a benchmark, not a competitor on the same information".
- **Fine-tuning.** Released pooled models are used: GPT‑4.1 Peng et al., GPT‑4.1‑mini Toubia et al., Socrates (Qwen2.5‑14B). Recovery of the "person × item" signal drops from 4.31 to 1.71 p. (Megastudy) and from 5.67 to 0.52 p. (Twin), see Fig. 3C. Spread of predictions approaches human levels: median 63% → 93% (Table S7). Authors' conclusion: "A gain at one level does not show a gain at another" (§3).
- **Uncertainty.** Cluster bootstrap by people.
- **What is excluded.** The claim that personas or LLM fine-tuning provide individual accuracy beyond the item mean. No personal adapters and no permutation of input history.

### 2.2. Suh, Moon, Chang, «Graph-Based Alternatives to LLMs for Human Simulation» (GEMS), ACL 2026 long, 2026.acl-long.2157

Full PDF is open.

- **Question and conclusion.** GNN on the "people–answer options" graph is comparable to the best LLM methods, requiring approximately 100 times less computation.
- **Data.** OpinionQA (76 thousand people, 500 questions), Twin‑2K (150 items, including personality traits, about 2 thousand people), Dunning–Kruger (3 thousand people) (§5.1).
- **Setting 1, imputation.** Closest to our mode. People are split 35/5/60%; for test people, 40% of answers are available, 60% are hidden (§5.2). Pooled SFT and few-shot FT (history in the prompt, LLaMA‑2‑7B, Mistral‑7B, Qwen3‑8B) are compared with GEMS. No personal LoRAs.
- **Results on Twin** (Table 1). Few-shot FT(8) yields 65.3–66.4% accuracy, GEMS 66.6%, human repeat response 81.7%, random response 35.1%.
- **Classical models on Twin** (Table 5, §5.6). Matrix factorization 62.77%, XGBoost on demographics 61.94%, best LLM 66.36%, GEMS 66.62%. Here simple models **lose** to LLM 7–8B by 3.6 percentage points of accuracy. Ridge on answers was not tested.
- **Setting 3** (new questions, Table 3) does not pertain to our mode.
- **Uncertainty.** Standard deviation over 3 random splits. No controls with shuffled history.

### 2.3. Li, Jin, Zhu, Guo, Liu, «Aplaud: Adaptive Personalized Low-Rank Decomposition for User-Specific LLM», arXiv 2609.04738v1 (September 2026)

HTML open, including appendices B–D.

- **Question and conclusion.** The task is personalized prediction of survey responses. Aplaud+ is better than OPPU (separate PEFT per person atop a shared LoRA), and OPPU is better than shared LoRA.
- **Data.** Pew ATP: G&L, TS, F&R, EI. Also GSS and LaMP Movie. 200 most active respondents per topic, on average about 50 responses per person (Appendix B.2).
- **Split.** 30% of questions go to the text profile; the rest are split 80/10/10. Users in the main run apparently also participate in the general stage. In D.4, with non-overlapping users, the result "changed almost not at all."
- **Results, LLaMA‑2‑7B** (Table 1, accuracy / macro-F1). TS: LoRA 0.705/0.534, OPPU 0.755/0.628. GSS: LoRA 0.379/0.248, OPPU 0.370/0.259.
- **What is missing.** No item-wise mean, mode, collaborative filtering, or ridge. In Appendix G, CF is called "inapplicable"; no experiment is provided. No controls with shuffled history and no intervals over people.
- **What is excluded.** Almost nothing relative to our question: the gain of OPPU over shared LoRA may be explained by scale manner and response frequencies.

### 2.4. Grimmond, Brown, Hawkins, «A solution to the pervasive problem of response bias in self-reports», *PNAS* 122(3) e2412807122, 2025

Full text open on PMC11759895.

- **Question and conclusion.** Likert scale responses are modeled as a latent state passed through a decision process with an individual response style (thresholds, dispersion). The response style "by itself can predict most of the apparent expression of the latent state".
- **Data.** OpenPsychometrics IPIP Big Five, 50 items, 1–5 scale — **the same source as our IPIP‑50**. Random sample of 1.000 people and two additional samples of 1.000 for validation (Methods §5).
- **Test.** One domain is removed, with 200 people per domain. Responses of the removed domain are predicted by a conditional model (response style + four observed domains) and a marginal model (response style + group level). Both are compared to model-free frequencies. Metric — log-likelihood (Fig. 4B, §3.1).
- **Result.** The conditional model is always better than the model-free one. The marginal model is better for O, C and A. No exact numbers in the text, only a figure.
- **Limitations.** No item-level parameters. No permutations within a domain. No retest.
- **What is excluded.** The claim that predicting a closed domain requires substantive information about the domain: response style itself provides a large gain.

### 2.5. Mõttus et al., «Personality characteristics below facets: A replication and meta-analysis of cross-rater agreement, rank-order stability, heritability and utility of personality nuances», *JPSP* 117(4) e35–e50, 2019, doi 10.1037/pspp0000202

The peer-reviewed version from the Edinburgh repository is unsealed. The original work Mõttus et al. 2017, *JPSP*, is reflected in the same Table 3.

- **Question and conclusion.** Specific variance of an individual item, i.e., the residual after facets ("nuance"), is stable, consistent across raters and heritable.
- **Data.** NEO‑PI‑R, 240 items, several national samples, including twins.
- **Retest** (Table 3). Median rank stability of raw items .37 for a long interval in the US vs .51–.53 in the original study. For item residuals .23 vs .27–.34. About 99% of residuals are stable at p < .0002.
- **What is excluded.** The assumption that item-specific information beyond domain and facet is noise without a stable individual component. The study does not build a predictive model for missing responses.

### 2.6. Neighbors by method (not by subject)

- **Sui, Malla, Choi, Choi, «Does Every User Need a Private LoRA?»**, arXiv 2610.02353v1. HTML open, app. B.1.2 and B.3. Separate LoRA OPPU on LaMP, Llama‑2‑7B. Controls:
  - pseudopeople from random re-partitioning of the same examples with preserved group sizes: genuine people cover 14–21 p.p. more update energy, table 4;
  - donor histories, random and matched by label distribution;
  - subtraction of the space of mean responses to labels (§3.3, B.3).

  This is the **closest methodological analog of our control with frequency preservation**, but the outcome is update diagnostics, not task accuracy. No questionnaires.
- **Xu et al., VISTA**, arXiv 2610.23702v1. Input — responses to WVS and PrimeX surveys. Controls: population latent and shuffled latent of another person (tables 4–5). Gain over shuffled on WVS +8.7 p.p. No shuffling of the "response–item" pairing within a person. No Ridge and no CF. No personal LoRA.

---

## 3. Matrix "in them | in us | significance | source"

| Row | In them | In us now | Significance for our thesis | Source |
|---|---|---|---|---|
| Responses to specific items carry stable individual information beyond the domain | Nuances are stable at retest: median residuals .23–.34. In Twin, the "person × item" signal is 8.5 times larger than the person signal; previous responses recover 58% | Not tested directly. Pilot: ridge on original pairings is better than ridge on shuffled by 0.126 [0.073; 0.177] (Twin, validation) | **High.** The phenomenon itself is already known. Our contribution is only the question of whether LoRA extracts it | Mõttus 2019, table 3; IMS §2.2, fig. 3; protocol, pilot table |
| Response style predicts a closed domain | Yes, same IPIP‑50, removed domain, log-likelihood | Permutation within domain and sign preserves frequencies. Individual level is removed by centering | **Medium.** Our control is stronger against this alternative, but tests only frequency shuffling, not the threshold model | Grimmond 2025, fig. 4B; evidence, "Assertion Boundary" |
| Personal PEFT for survey responses | OPPU is better than general LoRA on Pew/GSS, 7B. Without simple baseline models and controls | Personal LoRA of rank 4 in the last MLP, 0.1–1.5B. There are 8 permutation controls | **High.** Direct predecessor on the LLM side. Our check eliminates an alternative that Aplaud did not rule out | Aplaud table 1, app. B.2, G |
| Shuffled or substituted control in personalization | Pseudo-users and donors with matched labels (LaMP, update energy). Shuffled latent (VISTA) | Permutation of the "response — item" pairing **within a person** while preserving frequencies by domain and key. Outcome — assignment accuracy on other items | **Medium.** In the tested works there is no exact combination, but the idea of control with preservation of the label distribution is already present | Sui et al. B.1.2, B.3.1; VISTA tabl. 4–5 |
| Simple forecaster against LLM at the individual level | Item mean is better than LLM in all 4 sets. Ridge over records 15.35% vs. 5.28% de-centered R² (Twin). At 7–8B LLM few-shot FT is better than MF by 3.6 p.p. | Ridge is better than LoRA in MSE by 0.33–0.62 in all corpora, prompt is also worse than ridge | **High.** For prompting and pooled fine-tuning the direction is already shown (IMS). GEMS shows the opposite for 7–8B under a different metric. Our result does not establish whether the cause lies in scale | IMS tabl. 2, §3; GEMS tabl. 1, 5 |
| Distinguishing people and accuracy diverge | "A gain at one level does not show a gain at another". Spread grows, and the "person × item" signal drops | Example `(4,2)/(2,4)` → `(5,1)/(1,5)`, rank and normalized versions. Qwen on Twin: 0.335 assignment at MSE 1.456 vs. 0.312 and 0.896 for ridge | **Medium.** The principle is already shown. Our material is a concrete demonstration for the assignment metric | IMS §3, tabl. S7; evidence, paragraphs about Twin and amplitude |
| Transfer to retest | Previous responses to **the same** items restore 58% of the signal (Twin W1–3 → W4) | Personal history T1 → **other** items T2. Qwen3: +0.055 (100NP), +0.006 (HEXACO), Qwen2.5 on 100NP with zero in the interval | **Medium.** New setup (other items, LoRA), but the confirmation is one, and HEXACO is uninformative | IMS fig. 3B; evidence, table of closed results |
| Magnitude of the extracted signal relative to the available | IMS reports restoration in p.p. from the ceiling | No. At the same time in `ipip-test.json` centered assignment is: ridge 0.135, ridge over histograms 0.054, LoRA 0.089, shuffled LoRA 0.048 | **High.** Without this row it is impossible to say whether LoRA extracts a small or a large fraction of the signal that ridge gets for free | `adapter-identity-ipip-test.json` /models/qwen3-0.6b |
| Model scale | 7–8B (GEMS, Aplaud), 14B and GPT‑4.1 (IMS) | 0.135–1.5B | **High** for the generalization "ridge is better than personal LoRA" | GEMS §5.1; Aplaud tabl. 1–2 |
| Independent samples | IMS — 4 sets without repeats of one design. GEMS — 3 sets × 3 splits | 4 corpora. IPIP‑1 and IPIP‑2 — a true independent replication. The confirmation criterion was met in 3 out of 5 Qwen3 checks | Our advantage — a preregistered protocol and an independent IPIP replication | evidence; confirmation.md |

---

## 4. Three lines

1. **What a specialist could already conclude from the immediate predecessor.** From IMS (§2.2, §3, Fig. 3, Table 2): the individual signal in questionnaires is primarily item-specific and stable. Previous responses to the same items recover 58% of this signal; ridge on records is two to three times stronger than LLM. Fine-tuning LLM on people's responses increases prediction variance but does not recover the item-specific signal, and accuracy per item is below the item average. From Mõttus 2019 (Table 3): item specificity is stable at retest. From Aplaud (Table 1): OPPU outperforms general LoRA, but without controls and simple baseline models.
2. **What our verified version adds.** The first found test confirming that personal LoRA on questionnaire responses uses **precisely the pairing of response to item**, not frequencies within domain and key (evidence, "Closed results"). The test was preregistered and replicated on an independent IPIP sample. This also includes a direct comparison of such LoRA with ridge and prompt by MSE on the same people: LoRA is worse by 0.33–0.62. The effect is narrow: 0.04–0.055 MSE units, rank intervals include zero; Twin and HEXACO are not confirmed.
3. **Which decision changes and for whom.** For authors of works in the spirit of OPPU/Aplaud on personal PEFT for surveys: the gain from personal PEFT must be tested with a permutation control preserving frequencies and compared with ridge or the item average on the same input. Our data show that small LoRA passes the first test and fails the second. For psychometrics, the substantive conclusion does not change: the phenomenon is known, and ridge extracts it better.

---

## 5. Verdicts on central theses

| Thesis | Verdict | Basis |
|---|---|---|
| T1. The initial "response — item" pairing contributes to centered assignment in personal LoRA (Qwen3, IPIP×2, 100NP) | **We have an additional check** | Checked works do not include permutation within a person while preserving frequencies for LoRA on questionnaires. The closest controls are arranged differently: Sui et al. uses donors and pseudo-users and measures update energy, VISTA replaces the latent entirely. The phenomenon of item information itself **has already been shown** (Mõttus, IMS, our ridge pilot) |
| T2. The effect transfers to other items in a repeated session | **Weaker than the formulation requires** | One confirmation (100NP, 122 pairs). HEXACO is uninformative. For Qwen2.5 the interval includes zero. Stability of the item signal at retest has already been shown (Mõttus Table 3, IMS Figure 3B). Novelty lies only in the setup "LoRA → other items T2" |
| T3. Ridge is more accurate than personal LoRA and prompt by MSE | **Evidence comparable** to IMS for prompt and pooled fine-tuning. **For personal LoRA there is an additional check, but generalization by scale cannot yet be compared** | IMS: ridge and item mean are better than LLM. GEMS (Table 5): with 7–8B LLM is better than MF. Our models are 0.1–1.5B. Ridge versus 7B OPPU in questionnaire mode has not been tested either by us or by neighbors |
| T4. Assignment metric is sensitive to amplitude, both indicators are needed | **Already shown previously** in essence (IMS: spread versus signal recovery versus item mean; de-centered R² does not depend on amplitude) | Our contribution is an explicit counterexample for the pairwise metric and ranked and normalized versions |
| T5. Rank effects include zero | Negative result, **we have an additional check** | Keep. It limits T1: the effect may partly go through amplitude |

**Types of neighbor advantages.**
- *Eliminates alternative explanation:* IMS. Comparison with item mean and retest ceiling provide a scale on which it is visible what share of available signal the model extracts. We do not have such a scale.
- *Expands transferability:* GEMS and Aplaud. Models 7–8B, public opinion surveys, 3 splits.
- *Increases only volume:* Megastudy and SocSci210 in IMS, OpinionQA in GEMS.

**Real strengths of our work.**
- Pre-registered protocol with hashes.
- Independent replication on IPIP-2.
- Permutation control preserving frequencies by domain and key.
- Paired intervals versus ridge.
- Honestly preserved negative results: Twin, HEXACO, ranks, conditional loss function.

---

## 6. Nearest checked article and conclusion-changing difference

**Closest in subject and evaluation method — Item-Mean Surrogates (arXiv 2608.29455v2).** Same Twin data, same class of question: "does the model recognize a person beyond the population level," ridge as a benchmark, permutation between people. **Closest predecessor by object — Aplaud/OPPU (arXiv 2609.04738)**: personal LoRA on questionnaire responses.

**A difference that changes the conclusion.** Only we have permutation of the **input** history within a person for a **personal** adapter. This distinguishes the gain from item-level associations from the gain from frequencies and scale manner, which Aplaud could not do. Along the axis "is LLM-personalization useful compared to a simple predictor," our conclusion aligns with IMS. The difference is that it is extended to small-sized personal LoRAs.

---

## 7. Priority gap and minimal test

**Gap.** There is no comparison of the same permutation contrast for ridge and the LoRA gain over ridge on the same held-out people. Currently T1 is read as "LoRA learned item-level associations." Without a scale, it is unclear whether it learned a negligible fraction of what a linear model gets for free, or almost everything, with the MSE loss caused by calibration. Indirect data already exist in `adapter-identity-ipip-test.json`: centered assignment for ridge is 0.135, for ridge by histograms 0.054 (difference about 0.081), while the LoRA contrast is 0.089 − 0.048 = 0.041. But ridge by histograms is not the same control as permutation.

**Minimal test.** New held-out responses are not needed; LoRA is not retrained. Fixed as a separate analysis version before calculation.
1. On IPIP‑2 and 100NP, train ridge on original and on 8 permuted (by the same rule) histories of training and test people. Compute the same centered contrast with the same paired bootstrap and the ratio `contrast_LoRA / contrast_ridge`.
2. Model "ridge + LoRA residual" (stacking, weights by training people) versus a single ridge by MSE and by centered assignment.

**Two outcomes.**
- **Ridge contrast much larger than LoRA** (e.g., ratio < 0.5), and stacking yields no gain with CI including zero. Then T1 is reformulated as a limiting result: a small personal LoRA extracts a small portion of the available item-level signal and adds nothing to the linear model. This aligns with IMS and gives practitioners the conclusion "use ridge."
- **LoRA contrast comparable to ridge, or stacking improves MSE with CI above zero.** Then LoRA retains item-level information but loses on calibration and amplitude. This provides a substantive distinction "information exists, precision does not," which is absent in IMS and Aplaud. The contribution is noticeably stronger.

**Second check in order (more expensive).** The same control and ridge for OPPU-like LoRA on a 7–8B model on IPIP. This closes the discrepancy with GEMS Table 5. If ridge is still better, conclusion T3 generalizes to the Aplaud scale. If not, T3 must be limited to small models.

**Which neighbor experiments can be skipped.**
- Setting 3 GEMS (new questions): not our mode, this is noted in the protocol.
- Extension to Megastudy, SocSci210 and OpinionQA increases only volume.
- Exhaustive search of personas and prompts from IMS does not relate to personal weights.

---

## 8. Independent assessment of contribution scale

This is not a loud result. The phenomenon "responses to specific items predict other items and are stable at retest" is known in psychometrics (nuances) and in works on digital twins (IMS). The conclusion "a simple predictor is better than an LLM at the individual level" has also already been shown for prompting and pooled fine-tuning (IMS). What is new here:
- a careful, preregistered permutation control for personal LoRA on questionnaires with one independent repetition;
- demonstration that such LoRA simultaneously passes this control and strongly loses to ridge.

The effect is small (0.04–0.055 MSE units), may be partly amplitude-related (ranks include zero), and the models are small relative to practice (7B at Aplaud and GEMS).

**Verdict.** In its current form, this is a **weak claim for an independent full-length article**. Worth preserving: the protocol, permutation control, comparison with ridge and in-context, negative results. In this form, the work is suitable as a short methodological article, a workshop article, or a "negative result / evaluation note" addressed to OPPU and Aplaud works. If the priority check from §7 yields the second outcome, especially with confirmation on 7B, the claim becomes substantive: a gap appears between the presence of item-level information and accuracy. If it yields the first outcome, the work is useful as a constraining result together with IMS, but not as an independent discovery.

---

## References (verified full texts)

- Ahn, Mao, Lee. Item-Mean Surrogates. arXiv 2608.29455v2 — https://arxiv.org/abs/2608.29455
- Suh, Moon, Chang. Graph-Based Alternatives to LLMs for Human Simulation (GEMS). ACL 2026 — https://aclanthology.org/2026.acl-long.2157/
- Li et al. Aplaud. arXiv 2609.04738v1 — https://arxiv.org/abs/2609.04738
- Grimmond, Brown, Hawkins. PNAS 2025, doi 10.1073/pnas.2412807122 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11759895
- Mõttus et al. JPSP 2019, doi 10.1037/pspp0000202
- Sui et al. Does Every User Need a Private LoRA? arXiv 2610.02353v1
- Xu et al. VISTA. arXiv 2610.23702v1
- Discarded: Vu et al. Findings of EMNLP 2020, 2020.findings-emnlp.137
- Not tested by full text: OPPU (arXiv 2402.04401; only the abstract page is open — LaMP, without questionnaires), Twin‑2K‑500 (arXiv 2505.17479), Park et al. 2024, Centaur, SubPOP, article 100NP.
