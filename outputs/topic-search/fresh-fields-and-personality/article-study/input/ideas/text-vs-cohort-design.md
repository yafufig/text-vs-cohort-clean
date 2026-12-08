---
title: "How much does a language model know about a person from questionnaire text, and what is the cost of this knowledge in people from the training cohort?"
type: design
created: 2026-12-04
updated: 2026-12-04
tags: [psychometrics, personality, llm-personalization, digital-twins, vlm, evaluation]
status: draft
author: mixed
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Text versus cohort: what level of personality description do LLM approaches extract when predicting human responses

## Research question

There are a person's responses to some items of the Big Five questionnaire. It is necessary to predict their responses to other items, including over time. We test:

1. **Level.** At what level of personality description do LLM approaches operate:
   - response style;
   - Big Five traits;
   - individual items ("nuances"), that is, pairing a specific response to a specific statement.
2. **Cost in people.** How many people in the training cohort does a psychometric model need on the same items to match LLM approaches in accuracy and in pairing signal?

The question is falsifiable in both directions. The LLM approach may outperform ridge and factor models on the full cohort, like the 27B model in Park et al. It may also fail to provide a pairing signal beyond response style.

## Position in the field (briefly)

- **Digital twins.** LLM twins on average cost around 75–200 labeled people, and the per-item mean and ridge are often more accurate than LLMs (Peng et al.; Park et al.; Ahn et al.). Large fine-tuned models sometimes outperform tabular competitors (Park et al., S14; GEMS).
- **Psychometrics.** Individual items carry stable information beyond domains (Mõttus et al. 2017, 2019). Models based on items are more accurate than models based on scales (Seeboth & Mõttus 2018; Stewart et al. 2022; Elleman et al. 2020).
- **Item text.** Correlations between items can be estimated from their wording (Wulff & Mata 2025; Hommel & Arslan 2025).
- **Gap.** There is no comparison of LLM approaches with psychometric models **on the same input** with a control that separates response style from pairing. There is also no evaluation of the "cost in people" separately for the pairing signal.

## Method

**Control.** A person's responses are shuffled within their own "domain × key direction" group. Rating frequencies in each group are preserved, while the pairing of responses to items is destroyed.

**Metrics:**

- MSE;
- centered assignment gain on matched pairs of people;
- metrics from neighboring works: option selection accuracy, de-centered R², correlation of trait profiles.

**Ladder of competitors (psychometric approach):**

| Level | Opponent |
|---|---|
| Population | Item mean |
| Response style | Ridge on histograms |
| Traits | Regression on domain scores |
| Latent traits | Factor model (5 factors) |
| Nuances | Ridge on items |
| ML opponents | Matrix factorization or kNN; gradient boosting |

**Text approach:**

| ID | Approach |
|---|---|
| T0 | Semantic opponent on item embeddings (without generation) |
| T1 | Personal LoRA (0.6B–4B) |
| T2 | General model fine-tuned to read history: Qwen3‑4B (R3), its repetitions and training on shuffled histories; 7–27B if evaluation is feasible |
| T3 | Prompt with history on host models 31–397B (R5): with shuffles and without history |
| T4 | **VLM channel.** A person is encoded by an algorithmically generated abstract image (shapes, colors, volume). Two mappings: psychologically consistent (cross-modal associations) and arbitrary with the same information volume. Plus code-by-code mapping "item → icon" to enable shuffle control. First without training on host VLMs, then after fine-tuning VLM on Adaption |

**Cohort curve.** Psychometric opponents are trained on N = 10 … 2,000 people. N* is the number of people at which an opponent is compared with each text approach. Calculated separately by MSE and by pairing contrast.

**Mechanism.** Sign correlations of items, recovered from text (embeddings and LLM estimates), are compared with empirical ones. We check whether the quality of this recovery is related to the LLM pairing contrast by items.

**Target rotation.** Each of the five IPIP domains becomes the target in turn: psychometric and semantic opponents — all five, LLM approaches — at minimum C and one more domain.

**Why this way and not otherwise.** Only psychometric comparison without LLM is already known. Only LLM without psychometric opponents repeats Peng and Park. The novelty is common input, pairing control, and the cost in people for pairing.

## Data

- **IPIP‑50**, Open Psychometrics: four non-overlapping samples of 3,600 people each. **IPIP‑4 — a fresh confirmation block.**
- **Retests:** 100NP (T1→T2) and HEXACO‑100 (Henry et al. 2022).
- **Twin‑2K‑500, BFI‑44.**

All data are open and anonymous. We do not distribute individual responses.

## Only open data, without our own participants

We are not recruiting new people and are not collecting anything. The role of "test people" is played by held-out respondents from open archives. The role of expert annotators is played by published norms and synthetic data.

1. **Fresh test blocks from the same archive.** IPIP‑FFM (Open Psychometrics, export 8.11.2018) contains about one million questionnaires. The lottery `random.Random(28477) < 0.025` selects approximately 2.5% of them, and IPIP‑1…4 are cut from this pool. The remaining ~97.5% of rows never entered the analysis. From them, according to a pre-fixed rule (new seed, rows outside the previous lottery), IPIP‑5, IPIP‑6, etc. can be cut. Each new block is an independent confirmation. Its protocol is fixed before reading, exactly as for IPIP‑4.
2. **Retest without own people.** Repeated measurements exist only in the open datasets 100NP and HEXACO‑100 (Henry et al. 2022). No other retests are planned.
3. **"Agreed" mapping for VLM without human raters.** Image parameters are derived from published formulas and norms, not from our own survey:
   - color — PAD equations by brightness and saturation (Valdez & Mehrabian 1994) and the link Big Five → PAD (Mehrabian 1996; verify equations with the primary source before use);
   - shape — angularity/curvature along the bouba/kiki line and "threat" (Ćwiek et al. 2022; Bar & Neta 2006; Larson et al. 2007);
   - cross-cultural color–emotion norms (Jonauskaite et al. 2020) — only if their data are open; otherwise, we do not use them.
   The mapping is fixed before launch; arbitrary mapping is constructed by permuting the same visual parameters (same information, different semantics).
4. **Manipulation check without people.** Instead of a panel of raters — two machine checks on synthetic profiles:
   - *readability:* VLM recovers the original vector from the image (domain scores or item responses). This separates decoding error from prediction error;
   - *semantics:* VLM without context evaluates how "friendly," "anxious," or "energetic" the image is. If ratings follow the intended mapping, but not for the arbitrary one, consistency is confirmed for the model. This test makes no claims about people.
5. **Synthetic check of control by permutation.** We generate people from a factor model trained on the training cohort and embed item-level "nuances" of known magnitude (including zero). We verify that the contrast "real minus permuted history" finds zero at zero and grows with the embedded signal, while for P2 it always equals zero. No people are needed.
6. **Limitation that we state honestly.** Without our own participants, we cannot claim that the images are "psychologically meaningful to people": we can only state that they were constructed according to published norms and that VLMs interpret them as such. Color and shape do not measure personality (Jonauskaite et al. 2021; Lilienfeld et al. 2000) — the image is merely a channel for encoding responses.

## Target Publication

☑ Journal article: *Behavior Research Methods*, backup option — AMPPS.
☑ Simultaneously, a short version at ACL/EMNLP Findings (methodological part). If journal rules prohibit dual submission, we choose one venue.
☑ Preprint on arXiv after internal review.

## Expected Results

- **Positive for LLM.** T2 or T3 is more accurate than ridge and the factor model on the full cohort, and the gain requires pairing. Then text provides information beyond the cohort, and N\* > 2,000.
- **Expected.** LLM approaches use pairing, but their signal is a subset of the cohort signal (R4 on IPIP‑4 already shows this for T1). N\* — tens or hundreds of people; by pairing less than by precision.
- **Null.** Without pairing (LLM‑perm ≈ LLM‑real), LLMs operate at the level of response style or traits.
- **VLM.** Consistent mapping being better than arbitrary without training means that VLMs share human cross-modal associations. After training, the difference disappears. The image is not more accurate than text.

## Methodological and Ethical Risks

- Models may have seen the IPIP archive during training. This is a bias in favor of LLMs, therefore a negative conclusion is conservative.
- No `logprobs` for hosted models. The distribution over ratings is requested explicitly.
- Training seed on Adaption is not set. Therefore, R3 repetitions are needed.
- Multiple analyses. We consider only IPIP‑4 with frozen protocols as confirmatory; the rest are replications and exploratory analysis.
- Sending anonymous responses to hosted models: with `store=false`, by user mandate.
- The VLM branch must not be read as a projective personality test. We create the image from a person's responses, not judge the person by their drawing.

## Feasibility

- **Computations.** CPU with 4 cores and 15 GB of memory. Evaluation of 4B — hours per one model. 7B — after a pilot on memory. 27B is impossible locally: evaluated only with access to inference of a trained model; otherwise, we exclude the branch.
- **Adaption Budget.** About 6,000 USD for 4 accounts; keys exist for three.
- **Timeline** — on the order of weeks.

## Boundaries (what is not investigated)

- Situational variability of behavior (Mischel and Shoda): data with intra-subject situations are needed.
- Public opinion surveys.
- Prediction of external life outcomes.
- Personality from real photographs of people.
- Collection of new data and any experiments with participants, including image evaluation by people.

## Next step

Next step: prepare `input/ideas/text-vs-cohort-plan.md` with hypotheses, tasks, and criteria. The plan will include existing frozen protocols R1–R6 and new ones: goal rotation, ML opponents, R3‑rep and R3‑perm, 7–27B, VLM.
