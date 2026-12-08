---
title: "Preprint Architecture: Text vs. Cohort (plan v3–v3.7)"
type: outline
target: manuscript/preprint-v3.md
plan_task: "text-vs-cohort-plan-v3.md §10, task «manuscript»; deadline 2026-12-06 15:00"
created: 2026-12-05
updated: 2026-12-05
target_words: 9000 (main text, English) + appendices
status: draft
supersedes_for_preprint: "manuscript/outline/manuscript.md (v0.4, plan v2) — remains as history; its results on personal LoRA are included in §4.4"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Preprint Architecture (STOP 1)

**Working title (v3.10).** *How many people is a language model worth? Exchange rates between pretrained knowledge and survey data, their scaling, and the crossover point.*

**Reinterpretation (2026‑12‑05, amendment v3.10).** All experiments measure a single quantity—the exchange rate "model ↔ people": N* (behavior), N_eq (representations, E11), crossover point N_x of the hybrid "LLM prior + calibration on N people" (H16). The negative result "LLM is not more accurate than ridge on 2,000 people" becomes part of a quantitative law: the rate is small, hardly grows with model size (H14), the loss is in the level, not in the structure (H15), and with a small cohort the LLM prior wins up to N_x (H16).

## Thesis

When 20 human responses on the IPIP‑50 questionnaire are known and it is necessary to predict their responses to 10 other items, none of the tested approaches based on language models is more accurate than ridge regression on a cohort with the same input:
- prompting of large models (4 host LLMs);
- the same models with 50 people from the cohort in the context;
- fine-tuned adapters 2B–27B, including recipe and family variants;
- personal LoRA;
- methods based on item texts.

The loss decomposes into **level** (wrong item means) and **deviations** (wrong pairing "response ↔ item"), and for different classes of models the source differs. What the models nevertheless extract from the history lies **within the ridge regularization path** on the same cohort. The thesis is tested preregistered on a sealed IPIP‑5 sample; outcomes that would refute it are listed in advance.

## Chain of statements

1. **§1.** Strong field claims compare LLMs to something that has no cohort or lacks the same input, and do not distinguish level, response style, and pairing. Among them: imputation in context (Holtdirk 2026), fine-tuned 7–8B (GEMS), personal PEFT (OPPU/Aplaud), and prediction from item embeddings (Abdurahman 2024). Therefore, it is unknown what exactly LLMs add to the cohort.
2. **§3. Design and tools.**
   - Single input and ladder of cohort competitors P0–P7 plus P4‑CV.
   - Decomposition MSE = level L + deviations D.
   - Pairing contrast C̄, averaged over 50 splits into pairs; normalized C̃.
   - S1p with control of the regularization path.
   - Negative control over 100 permutations and control of leakage into training.

   Each tool is calibrated on synthetic data with known truth (E1, v3.4). Every change to the plan is recorded before unsealing IPIP‑5, including found defects (S1 shifted downward, original negative control underpowered, reference undercompressed).
3. **§4. Exploration on open IPIP‑4.**
   - Cohort ladder: P4 is best on all 5 targets, while the level of cohort competitors ≈ 0.
   - Abdurahman's text method reproduces its number in source mode. But the normative profile—means by items—overtakes it, and on our task the method loses on level.
   - Smart clustering (mixtures of response styles, V‑M1) does not bypass the tuned ridge.
   - Fine-tuned 2B adapter fails on level at 184 training steps; recipe variants v3.5–v3.5.1 test whether this is the cause.
4. **§5. Confirmation on IPIP‑5.** One frozen team produces a table of verdicts: H1/H1+, H2a/b, H3 (S1p), H4 (N\*), H9, H10a/b, H11a–c, H12, H13 with Holm. The scenario is chosen by pre-recorded rules (§8 v3: G/H/D′).
4a. **§4.5 (E11).** Item representations in LLMs converge to the core of human responses with model growth (per PRH); training on real histories shifts them toward it more strongly than on permuted ones—but the core of the best model is worth only N_eq people.
4b. **§5 (H14–H16).** Exchange rate: N\* across all LLM‑X as a function of size; share of level in the loss; inflection point N_x of the hybrid—where LLM prior is useful.
5. **§6.** Language models indeed know the items: for text methods C̃ > 0, and without a cohort they are better than the scale midpoint. But in the presence of a cohort, this knowledge is worth less than one to two dozen people. Practical conclusion: personalization from questionnaires must be compared with regression on a cohort with the same input, with L/D decomposition and calibrated pairing control.

## Sections (budget; status)

### S0 — Abstract (~300 words; written last, after §5)
### S1 — Introduction (~900)
- **Claim:** main field claims evaluate LLMs without a cohort competitor on the same input and without separating "level / pairing".
- **Evidence:** Holtdirk 2026; GEMS (Suh 2026); Aplaud/OPPU; Abdurahman 2024; Ahn 2026; Mõttus 2017 (nuances); Huh et al. 2024 (PRH — representations converge to a statistical model of reality; for a questionnaire, reality = the core of joint human responses) — verified records in `references-verified.md`.
- **Not here:** method details.
### S2 — Related work (~700)
### S3 — Design (~2,000): data (IPIP‑1…5, lotteries, separate access), task, competitors (table), LLM approaches (T1, T2, T5‑series, v3.5‑variants, R5, R5‑icl), metrics (MSE, L/D, C̄/C̃, S1p, N\*), calibration and controls, registration chronology (v3→v3.7, unsealings).
### S4 — Exploratory results, IPIP‑4 (~2,300): R7‑ladder and goal rotation; H9‑b positive control; V‑M1; T5‑series and variants (as GPU readiness allows); R5 on training people (tolerance, level); **§4.5 "Platonic core of items" (E11, v3.8):** similarity of LLM cores (2B–27B, Gemma, embeddings, R5) with the core of human responses (mutual‑kNN per Huh et al. 2024, RSA, CKA), N‑equivalent of the core, shift of T5‑real vs T5‑perm, link between similarity and C̃ and Δ.
### S5 — Confirmatory results, IPIP‑5 (~1,500; after unsealing): verdict table, series figures, N\*.
### S6 — Discussion & limitations (~1,300): overarching argument "LLM knowledge about items is real but worth few people" — N\* (behavior, IPIP‑5) and N_eq (representations, E11b); public archive and pretraining; one tool; platform recipe; cuts by deadline (v3.7); what was not tested.
### S7 — Methods appendix: protocols, calibration (E1, v3.4), operating characteristics, all amendments and logs.

**Status of all sections:** outlined.

## Amendments to the chain after exploration (2026‑12‑06, before unsealing IPIP‑5)

- The thesis "what models extract lies within the ridge path" does not hold on open IPIP‑4: in the dry run 0612 H3 reads as "refuted" (T5‑9B S1p +0.021 [0.003; 0.039]). This is a nonlinear cohort structure; it adds no precision: stacking T5 atop P4 yields −0.0001. Final formulation — after IPIP‑5.
- §4a: cores of hidden states do not grow with size, and training does not shift them. Explicit judgments of 397B cost ≈ 130–180 people. Hence "structure diverges": behavioral pairing grows, representation core — does not.
- The phrase about "184 steps" refers to an invalid run (B = 0) and was removed from S4.
