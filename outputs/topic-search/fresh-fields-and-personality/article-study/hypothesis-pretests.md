---
title: "Pre-tests of hypotheses H1–H9 before freeze"
type: report
created: 2026-12-04
status: draft
plan: "[[text-vs-cohort-plan]]"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Pre-tests of hypotheses H1–H9 before freeze

**Objective.** Before preregistration, test each hypothesis on already unsealed data and decide for each: retain, amend, add, or move to exploratory. The decision must reflect an honest forecast, not a convenient outcome. New hypotheses and criteria must provide a risky test, not a trivial confirmation.

**Data.** Only open IPIP‑4 (offset 10,800, train 2,000 / test 1,600). IPIP‑5 remains untouched. No pre-test constitutes confirmation.

**Sources of numbers.** Only aggregates are stored in the repository:

| File | What was calculated | Script |
|---|---|---|
| `hypothesis-pretests.json` | T1 on IPIP‑4 test, H2–H4, boundary H5, H8 and H9 on responses | `hypothesis_pretests.py` |
| `pretests/r5-summary.json` | R5, 4 models, 60 training people (rows 20–79), conditions real / 4 perm / none | `pretest_r5.py` |
| `pretests/vlm-summary.json` | 2 VLM, 120 training people (rows 100–219) | `prototypes/pretest_vlm.py` |
| `pretests/extra.json` | H9 on the same R5 sample; ceiling H8 on six numbers | `pretest_extra.py` |

In the VLM pilot, three mappings (face, color, shape) were compared, each consistent and inverted (z → −z).

**Notation.**
- Δ = MSE(X) − MSE(P4), where P4 is ridge on items.
- C — pairing contrast (true story vs. permuted).
- "Without cohort" — an approach that does not require responses from training people on target items.

## Summary of decisions

| Hypothesis | Decision | Main reason |
|---|---|---|
| H1 accuracy | **keep and sharpen** | Δ ≥ +0.24 for all X; old threshold −0.02 passes trivially → added H1+ (lower bound Δ > +0.10) and technical gate |
| H2 pairing | **modify** | For R5 C ≈ 0, therefore C(P4) > C(X) trivially. H2b becomes primary: sign of C(X) (T1 > 0; R5 equivalent to 0) |
| H3 subset | **modify (conditional)** | S1 is uninformative by noise. Tested only for X with C(X) > 0 |
| H4 cost in people | **modify** | For approaches with cohort N\* — artifact. Confirming only for R5, by envelope min(P1, P4), threshold sharpened to N\* ≤ 50 |
| H5 VLM without training | **modify** | Only face gives effect. All images worse than item average. Shape drawn incorrectly. Tolerance by readability with sign; Holm |
| H6 VLM after training | **to exploration** | Branch for fine-tuning VLM on Adaption, apparently, infeasible; no pre-test |
| H7 types on images | **keep** | Choice redundant: all 6 lower bounds > 1/3 |
| H8 kNN on images | **reformulate** | Even ideal kNN on six numbers worse than kNN on answers by 0.024–0.031. Testing correctness of image embedding, not victory over P5 |
| H9 new items without cohort | **add (secondary)** | Only glm outperforms best competitor without cohort. Forecast mixed — honest risk |

Below for each hypothesis are tests, numbers, and decision.

---

## H1. Accuracy

**What was tested.**
- T1 on 1,600 test people IPIP‑4.
- R5 with four models on 60 training people (ridge overfitted without them).

| X | MSE | Δ vs P4 | 95 % CI | Δ vs "no history" | 95 % CI |
|---|---|---|---|---|---|
| T1 personal LoRA | 1.883 | +0.567 | [0.532; 0.603] | — | — |
| R5 gemma‑4‑31b | 1.642 | +0.350 | [0.245; 0.458] | −0.009 | [−0.113; 0.095] |
| R5 qwen3.5‑397b | 1.689 | +0.397 | [0.239; 0.560] | +0.125 | [−0.027; 0.285] |
| R5 glm‑5.2 | 1.530 | +0.238 | [0.152; 0.331] | −0.068 | [−0.133; 0.000] |
| R5 deepseek‑v4‑flash | 1.647 | +0.355 | [0.252; 0.456] | +0.071 | [0.024; 0.118] |

For comparison: P4 gives 1.316 on test and 1.292 on R5 sample; item average — 1.402 and 1.378.

**What else was found.**
- **Reasoning breaks the conclusion.** With reasoning enabled, glm and deepseek exhausted the entire limit of 1,500 tokens. 648 out of 660 glm responses and 365 out of 365 deepseek responses were invalid. With `reasoning none`, there were 0 invalid responses out of 660 for each model.
- **Weak use of history.** Correlation of forecast deviations of X with ridge deviations: T1 0.44; R5 0.06–0.31.
- **Spread of forecasts between people.** Standard deviation — 0.14–0.29.
- **deepseek gets worse with history.**

**Decision: keep and sharpen.**
1. The original H1 (lower bound Δ > −0.02) remains minimal, but passes the pre-test with a margin of 0.25+. It tests almost nothing.
2. **Add H1+:** for each X, the lower bound Δ > +0.10, meaning X is worse than P4 by at least 0.10.
   - This is a risky prediction: for glm, the lower bound on 60 people is 0.152.
   - Refutation: for any X, the lower bound Δ ≤ +0.10.
3. **Technical gate instead of utility tolerance.** X enters the confirming analysis if three conditions are met:
   - ≥ 95 % valid responses with fixed decoding (reasoning disabled, limit 1,500 tokens);
   - standard deviation of forecasts between people > 0.05;
   - all this is tested on training people before IPIP‑5.

   The tolerance "X is better than without history" is discarded: it would exclude T1 and half of R5 and substitute the question.
4. **Secondarily, descriptively:** Δ(real − none) for each model — whether history helps at all.

**T2 (R3).** Did not pass the pre-test due to a known format defect (`digit_mass ≈ 0`). Its tolerance is checked after fixing the format (task 4).

## H2. Pairing to own history

| X | C(X) | 95 % CI | C(P4) − C(X) | 95 % CI |
|---|---|---|---|---|
| P4 | 0.090 | — | — | — |
| T1 | 0.037 | [0.019; 0.056] at 800 pairs; [0.010; 0.065] at 400 | 0.053 | [0.031; 0.075] at 800 pairs; [0.016; 0.080] at 400 |
| R5, 4 models | −0.028 … −0.009 | all include 0 | — | — |

For R5 this is not C, but its substitute: MSE on permuted minus MSE on real history, 60 people. Intervals:
- gemma: [−0.045; 0.026];
- qwen: [−0.093; 0.035];
- glm: [−0.053; 0.026];
- deepseek: [−0.045; 0.002].

**Conclusion.** R5, according to the pre-test, does not use at all whose history it is. Therefore, C(P4) − C(X) > 0 for R5 will be confirmed trivially.

**Decision: change.**
- **H2a** (as was): C(P4) − C(X), lower bound > 0 for each X. Keep, but report as expected.
- **H2b** (main, new) — sign of C(X):
  - T1 and T2: prediction C(X) > 0 (lower bound > 0).
  - Each R5: prediction "C(X) equivalent to 0", 90 % CI within [−0.02; 0.02] (TOST).
  - Refutation for R5: lower bound of C(X) > 0, i.e., the model uses history as its own.
  - CI width at 400 pairs ≈ ±0.03 (at T1) — equivalence is achievable only at 800 pairs. If 400 pairs are primary (stopping rule), H2b for R5 is declared to have insufficient precision, not confirmed.

## H3. Subset (S1)

**Pre-test (T1).**
- S1 = 0.002 [−0.010; 0.015] at n = 1,600, verdict "subset within precision".
- At n = 800: −0.006 [−0.026; 0.012] — verdict the same, but upper bound closer to threshold 0.02.

**Problem.** S1 = corr(d_X, residual P4), where d_X = actual − permuted. If C(X) ≈ 0 (R5), d_X is noise, and S1 ≈ 0 will "confirm subset" without any substance.

**Decision: change (conditional).** H3 is tested only for X where in H2b the lower bound of C(X) > 0. For others, verdict — "not applicable: no pairing signal". Threshold and rules R4 do not change.

## H4. Cost in people (N\*)

Median MSE P4 curve by N: 10 → 1.569; 20 → 1.572; 50 → 1.495; 100 → 1.445; 200 → 1.406. Mean by item (P1) at N = 10 → 1.486.

| X | MSE | N\* by P4 | N\* by envelope min(P1, P4) | p10–p90 |
|---|---|---|---|---|
| T1 personal | 1.883 | 10 | 10 | 10 |
| T1 general LoRA | 1.496 | 50 | 10 | 50–100 |
| T4 semantic | 1.389 | 500 | 500 | 200–500 |
| R5 (4 models) | 1.53–1.69 | 10–50 | 10 | — |

**Problems.**
- **N\* by P4 only contradicts P1.** P4 at N = 200 (1.406) is still worse than the mean by item, calculated on the entire cohort (1.402). Hence, any approach calibrated on the entire cohort (T1 general, T4) obtains N\* in hundreds of people merely because it knows the means.
- **N\* for approaches with cohort** measures not text, but cohort.

**Decision: change.**
- Confirming H4 only for approaches without cohort (R5): N\* by envelope min(P1, P4) with p10–p90 over 200 subsamples.
- Prediction sharpened to **N\* ≤ 50** for each R5; by pre-test all have 10. Refutation: N\* > 200.
- For T1/T2/T4 N\* is reported descriptively, with note "includes calibration on cohort".

## H5. VLM without training: consistent versus inverted mapping

**Pilot:** 120 people × 2 stories = 240 images per mapping.

| Display | VLM | Reading (r, congruent / inverted) | Δ_V congruent − inverted | 95 % CI | Congruent − item mean |
|---|---|---|---|---|---|
| Face | gemma | A 0.86 / −0.62 | −0.772 | [−0.949; −0.602] | +0.769 |
| Face | qwen | A 0.83 / −0.65 | −0.043 | [−0.124; 0.036] | +0.218 |
| Color | gemma | E 0.68 / −0.65; O 0.48 / 0.24 | +0.028 | [−0.040; 0.099] | +0.192 |
| Color | qwen | E 0.86 / −0.74; O 0.56 / 0.42 | +0.005 | [−0.038; 0.048] | +0.288 |
| Shape | gemma | A −0.75 / 0.65 | −0.007 | [−0.043; 0.029] | +0.136 |
| Shape | qwen | A −0.82 / 0.51 | +0.003 | [−0.017; 0.022] | +0.260 |

Informational boundary (ridge on six numbers of the image) is better than the item mean by 0.019 [0.009; 0.029] (E+A) and 0.058 [0.041; 0.075] (ES+O).

**What this means.**
1. **Images are readable.** Each method yields at least one domain with |r| ≥ 0.5 in both displays.
2. **All images worsen prediction** relative to the item mean (+0.14 … +0.77). No VLM extracts even the small amount of information that exists (≤ 0.06).
3. **Large Δ_V for face in gemma is a reading bias, not information.** An inverted face (frowning on a pleasant person) shifts the C prediction more strongly than a congruent one. This is a "halo" on C.
4. **Shape is rendered incorrectly.** The "pleasant" image turned out to be a triangle with a jagged edge, the "unpleasant" one—a smooth star-flower (verified visually). Therefore, the sign of reading A is reversed. This is a renderer defect (`ladder_render.l4_shape`: base `cos 3θ`, jagged edge from ES), not an argument against bouba-kiki.

**Decision: modify.**
- **Readability tolerance with sign.** A method is admitted to H5 if, in the congruent display, at least one domain is read with r ≥ 0.5 of the *expected sign*, and in the inverted display—with r ≤ −0.5. Verification on training people before IPIP-5.
  - Face and color pass.
  - Shape in its current form does not pass. Its correction (circle for high A, jaggedness separately) is a new method version requiring re-audit.
- **Test H5**—for each method × VLM pair, Holm correction across all admitted pairs.
  - Prediction: upper bound of Δ_V < 0 for at least one pair. Expected for face in gemma.
  - Refutation: lower bound > 0 for any pair.
- **H5b** (mandatory interpretive caveat, descriptive): MSE(congruent) − MSE(item mean) for each pair.
  - If it is > 0 (as in the pilot), the advantage of the congruent display is formulated as "smaller reading bias," not "the image carries information."
- **Link to text.** Add a comparison of the same VLM on a textual story (R5 format)—how much is lost when switching to an image.

## H6. VLM after training

Pre-test impossible. Further training of VLM on Adaption appears unavailable (task 11).

**Decision: move to exploration.** The formulation is preserved, but in the manuscript it is marked "exploratory" and does not participate in conclusions.

## H7. Types in images (selecting the odd one out of three)

Types: 4 classes of Gaussian mixture on six numbers (by BIC), 60 triples per method. Chance — 1/3.

| Method | gemma | qwen |
|---|---|---|
| Face | 0.53 [0.40; 0.67] | 0.57 [0.43; 0.68] |
| Color | 0.62 [0.48; 0.73] | 0.65 [0.52; 0.77] |
| Shape | 0.48 [0.35; 0.60] | 0.55 [0.43; 0.67] |

All 6 lower bounds > 1/3. The lowest (shape, gemma) — 0.35.

**Decision: keep.**
- Confirmatory version: 200 triples per method, types — from repetition of B10 (Gerlach 2018) on the training cohort.
- Criterion: lower bound of accuracy > 1/3 for each method × VLM pair, Holm.
- ARI of image clusters with types > 0 — secondary metric (not tested in the pilot).

## H8. kNN on images (U6) vs kNN on responses (P5)

**What was tested.** Ceiling for U6: kNN on the same six numbers from which the image is drawn. Euclidean distance, standardization, k selected via 5-fold CV on the training cohort from {10, 20, 50, 100, 200}.

| History | P4 | kNN on responses (k = 100) − P4 | kNN on six numbers (k = 200) − P4 | six − responses |
|---|---|---|---|---|
| E+A | 1.346 | +0.011 [−0.003; 0.026] | +0.035 [0.016; 0.055] | +0.024 |
| ES+O | 1.285 | +0.033 [0.019; 0.048] | +0.064 [0.046; 0.083] | +0.031 |

**Problem.** By construction, the image carries no more than the six numbers. Therefore, U6 almost certainly underperforms P5, and "U6 vs P5" is a predetermined test.

**Decision: reformulate.**
- **H8 (new):** image embedding preserves the information of the six numbers. Δ = MSE(U6) − MSE(kNN on six numbers), same k selection. Confirmation: upper bound of Δ < 0.02 (no worse than the ceiling by a practically significant amount).
- P5 vs P4 and U6 vs P5 are reported descriptively.

## H9 (new). New items without a cohort

**Question.** When the cohort has no responses to target items, is LLM better than simplest rules without a cohort?

**Competitors** (on the same 60 people):
- scale midpoint — 1.670;
- text rule with slope 0.5 — 1.622.

Slope fixed in advance; on grid 0.25 and 0.5 the best on test, no selection made on test.

| R5 | MSE | minus best competitor | 95 % CI |
|---|---|---|---|
| gemma | 1.642 | +0.021 | [−0.047; 0.086] |
| qwen | 1.689 | +0.067 | [−0.074; 0.212] |
| glm | 1.530 | −0.091 | [−0.183; −0.003] |
| deepseek | 1.647 | +0.025 | [−0.049; 0.095] |

**Decision: add as secondary.**
- **Formulation.** For each R5, calculate Δ9 = MSE(R5) − MSE(best of two competitors without cohort). The best is selected on training people, not on the test.
- **Confirmation:** upper bound of Δ9 < 0.
- **Refutation:** lower bound of Δ9 > 0.
- **Honest forecast:** confirmation only for glm; for the others — not distinguished. This is a real risk, not a formality.

---

## What changes in the plan

All changes have been made to `input/ideas/text-vs-cohort-plan.md`, section "Hypotheses", as version v2 before freezing. The old version remains in the git history (commit prior to this report). An entry has been added to the deviation log.

Additional tasks before IPIP‑5:
- fix the form renderer and repeat the audit and readability clearance for it;
- fix `reasoning none` and the token limit for all R5;
- check the technical gate for T2 after correcting the R3 format.

## Pre-test limitations

- **Small samples.** R5 — 60 people, VLM — 120. Intervals on IPIP‑5 will be narrower by approximately √(1600/60) ≈ 5 times for R5.
- **C surrogate.** C in R5 is estimated via the difference in MSE, not via a paired contrast. Definition of C on IPIP‑5 — as in the plan.
- **Threshold selection.** Pre-tests were performed on open data, and thresholds (+0.10, N* ≤ 50, clearance with sign) were chosen after them. Therefore, only IPIP‑5 will serve as independent confirmation.
- **Not tested:** T2 and types from B10.
