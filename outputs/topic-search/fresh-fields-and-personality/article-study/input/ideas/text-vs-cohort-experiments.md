---
title: "Text vs. Cohort — specification of experiments, data, metrics and benchmarks"
type: spec
created: 2026-12-04
plan: "[[text-vs-cohort-plan-v3]]"
status: working
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Experiment Specification

**What this is.** Working specification for plan v3: which experiment, on which data, with which opponents and metrics, and by which criterion it is decided. Hypotheses and thresholds are set **only** by `text-vs-cohort-plan-v3.md`. If files diverge, the plan takes precedence. Experiments marked "project" do not start until user decision.

Paths are given from `outputs/topic-search/fresh-fields-and-personality/article-study/`. Individual responses and predictions reside only in `work/`. Only JSON aggregates go into git.

---

## 1. Data

| Code | Corpus | People (training / test) | History → target | Role | Where |
|---|---|---|---|---|---|
| IPIP‑1…3 | IPIP‑FFM, Open Psychometrics 2018; lottery `Random(28477)` < 0.025, `IPC == 1`, complete responses; blocks of 3,600 with shift | 2,000 / 1,600 in each block | E+A (20) → C (10); ES+O (20) → C (10) | development (open) | `work/adapter-evidence/ipip50.zip` |
| IPIP‑4 | same archive, offset 10,800 | 2,000 / 1,600 | same | exploration, pre-tests; **cohort for all opponents on IPIP‑5** | same location |
| **IPIP‑5** | rows with first lottery ≥ 0.025; second `Random(50505)` < 0.01 (plan v3 §6) | — / 1,600 (training — IPIP‑4) | same | **confirmation, closed** | same location |
| Twin | Twin‑2K‑500, BFI‑44, wave 1 | 1,655 / 208 / 195 | two BFI histories → target BFI scale | transfer (secondary) | `work/twin-bfi-wave1_3.csv`; Brockbank archive needed (cloud does not provide it) |
| HEXACO | HEXACO‑100 T1/T2 (Henry et al. 2022), CC BY 4.0 | 208 / 104 / 104 | 2 × 32 items → 32 items; T1 → T2 | retest (secondary) | `work/adapter-evidence/hexaco100-*.{xlsx,csv}` |
| 100NP | 100 Nuances of Personality T1/T2; HEXACO people excluded | 433 complete; 122 test pairs | 3 domains × 3 items → targets; T1 → T2 | retest (secondary) | `work/adapter-evidence/100np.RData` |
| Synth | Factor model on training IPIP‑4, conditions N0/N1/N2 | 200 sets × (2,000 / 1,600) | as IPIP | instrument calibration | generated |

**Unit of observation:** person (MSE) and pair of people, paired by history histogram (C).

**Independence:** IPIP‑1…5 — one population. Transfer is checked only on Twin, HEXACO and 100NP.

---

## 2. Metrics (unified for all experiments)

| Metric | Definition | Code |
|---|---|---|
| **MSE** | Mean across 10 target items and two histories within a person: (prediction − answer)². Prediction — expectation based on probabilities 1–5 | `adapter_identity_audit.summary` |
| **Δ** | MSE(X) − MSE(P4), paired bootstrap across people, 10,000 samples, seed 42 | same as above |
| **L, D** | Level `L = MSE(X) − MSE(X‑mc)`; deviations `D = MSE(X‑mc) − MSE(P1)`. X‑mc — prediction of X with its item means replaced by cohort means | new, task 2′ |
| **C** | Centered assignment gain (adjusted): actual history minus mean across 4 permutations within domain and key (seed 1974) | `adapter_identity_lora.scores` |
| **C̃** | C on predictions rescaled to interpersonal SD ridge (k estimated on training people) | new |
| **S1** | corr(d_X, residual P4), d_X = real − perm; R4 verdicts, threshold 0.02 | `adapter_identity_r4.py` |
| **N\*** | Smallest N from {1, 2, 5, 10, 20, 50, 100, 200, 500, 1,000, 2,000} at which median MSE of the envelope min(P1, P4) ≤ MSE(X); 200 subsamples, p10–p90 | R6 |
| Option accuracy | Proportion of people and items where round(prediction) = answer; for distributions — argmax | secondary |
| De-centered R² | 1 − Σ(errors²)/Σ(answer − item mean)²; as in Ahn et al. | secondary (B1) |
| Profile r | Correlation of predicted and true C scores across people | secondary |
| Signal SD | √max(0, Var between people(real) − Var repeat) | technical gate |

**Decision rules** — per plan v3 §5: three outcomes, Holm for refutations.

---

## 3. Competitors (ladder on a single input)

| Code | Competitor | Cohort | Tuning |
|---|---|---|---|
| P0 | Scale midpoint (3) | no | — |
| P1 | Item mean | yes | — |
| PS | Response style: histogram 1–5 and history mean → ridge | yes | alpha=30 |
| P2 | History domain scores → ridge | yes | alpha=30 |
| P3 | Factor model (5 factors), conditional expectation of target | yes | — |
| **P4** | **Ridge on 20 items, standardization, alpha=30 — reference** | yes | frozen |
| P5 | kNN, Euclidean distance | yes | k ∈ {10, 20, 50, 100, 200} via 5-fold CV on training people |
| P6 | Soft-impute (MF) | yes | rank by CV |
| P7 | HistGradientBoosting per target item | yes | default parameters, early stopping |
| T0 | Item embeddings (Qwen3‑Embedding‑0.6B) → ridge | yes | as R6 T4 |
| H9‑a | Text rule: midpoint + 0.5 × sign similarity with history answers | no | slope 0.5 frozen |
| **H9‑b** | **Abdurahman et al. 2023:** personal prediction by similarity of item text embeddings | no | specification from original source; variants selected on training people |

---

## 4. Experiments

Format of each: question → data → procedure → metrics → criterion → resource → status.

### E1. Calibration of instrument C (plan v3 §4)
- **Question.** Does permutation within key C(P4) ≈ 0 where there is no pairing by construction?
- **Data.** Synth N0 (equal loads and thresholds in the "domain × key" group), N1 (empirical factor model, λ = 0), N2 (λ ∈ {0.5; 1; 2}). 200 sets each.
- **Procedure.** P2 and P4, 4 permutations, pairs by histogram, same code C and S1.
- **Metrics.** Proportion of sets with lower bound of 95 % CI C(P4) > 0; mean C under N1.
- **Criterion.** N0 ≤ 7.5 %; N2 at λ = 1 ≥ 80 %. Otherwise scenario G: H2 and H3 become exploratory.
- **Resource.** CPU, about 2–4 h. **Status:** not started. **Files:** `synthetic_control.py`, `synthetic-control.json`.

### E2. Ladder of rivals R7 and negative control target (development)
- **Data.** IPIP‑1 — code check; IPIP‑4 — exploration.
- **Procedure.**
  - P0–P7, T0, H9‑a, H9‑b.
  - Target rotation: each domain in turn, histories — remaining domains in codebook order, pairs (1, 3) and (2, 4).
  - Negative target: C responses permuted between people (seed 4040).
- **Metrics.** MSE, L/D, C̃, variant accuracy, de-centered R².
- **Criterion.** On negative target C̃ of all X equivalent to zero. Order of rivals — descriptive.
- **Resource.** CPU. **Status:** not started. **Files:** `adapter_identity_r7.py`, `adapter-identity-r7-protocol.md`.

### E3. R5 — prompt of four host models (Adaption, paid)
- **Models.** qwen3.5‑397b, deepseek‑v4‑flash, glm‑5.2, gemma‑4‑31b‑it; `reasoning_effort=none`, `max_tokens=1500`, `temperature=0`, `seed=0`, `store=false`, JSON with probabilities 1–5.
- **Data and conditions.**

| Block | People | Conditions | Calls per model |
|---|---|---|---|
| E3a, pilot | training people IPIP‑4, 0–19 | real, 4 perm, none, repeat real | 240 |
| E3b, training people | training people IPIP‑4, 0–1 999 | real, 4 perm, none; repeat real for 0–99 | ≈ 22,200 |
| E3c, test people | test people IPIP‑4, 1,600 | real, 4 perm, none | ≈ 17,600 |
| E3d, confirmation | IPIP‑5, 1,600 | same; answers not read | ≈ 17,600 (in E7) |

- **What is taken from E3b.**
  - Parameters R5‑mc (item-wise forecast means), R5‑cal (a_j + b_j·R5, OLS), R5‑stack (β_j, 5-fold cross-fit).
  - Scale k for C̃.
  - Technical gate: ≥ 95 % valid responses and signal SD > 0.05.
- **Metrics on E3c (exploration).** MSE, Δ, L/D, C̃, Δ(real − none), N\*.
- **Resource.** About 440 input and 370 output tokens per call. Block E3b — approximately 34 credits for qwen, 48 for glm, 4 for gemma, 1.5 for deepseek, total about 90 credits. Block limit — 1,500 USD.
- **Status.** Pilot interrupted at 50 calls of gemma. Subcommand `train` is ready.

### E4. T2 — R3, fine-tuned reader Qwen3‑4B‑Base
- **Data.** Training: 2,000 training people IPIP‑4 × 2 histories (4,000 lines). Evaluation: test IPIP‑4, then IPIP‑5.
- **Procedure.**
  - Download adapter (run `c81dfb43…`).
  - Fix format reading: currently `digit_mass ≈ 0`.
  - Expectation over probabilities of digits 1–5.
  - R3b: two repeats (SD between runs) and R3‑perm (permutation in training, seed 7070).
- **Metrics.** Technical gate, MSE, Δ, C̃, S1.
- **Resource.** Evaluation of 4B on CPU: first 800 people. R3b — 3 trainings on Adaption.
- **Status.** Awaiting format fix.

### E5. T5 — strong amortized adapter (decisive; Adaption, then GPU)
- **Question.** Does a fine-tuned LLM of class 7–9B outperform ridge on the same cohort and same input? Does it add anything to it?
- **Base.** `Qwen/Qwen3.5-9B`, LoRA. T5‑L: `Qwen/Qwen3.6-27B`, secondarily.
- **Training lines.** Prompt — texts of 20 history items with answers and texts of 10 target items; answer — 10 digits. 2,000 training people IPIP‑4 × 2 histories = 4,000 lines, above the minimum of 1,000. Recipe fixed, `max_iterations=1`.
- **Variants.**
  - **T5** — real histories;
  - **T5‑perm** — histories permuted within domain and key (seed 7070), targets same;
  - **T5‑rep** — repeat of T5 to estimate recipe noise.
- **Evaluation.** Locally on downloaded weights: probabilities of digits 1–5 → expectation. Test IPIP‑4 and IPIP‑5 × (real, 4 perm) × 2 histories — about 16,000 forward passes per block. On training data — for T5‑stack (cross-fit).
- **Metrics.** MSE, Δ5, T5‑stack − P4, C̃(T5) − C̃(T5‑perm), S1, L/D.
- **Criterion.** Plan v3, H11. Outcome (a): "ridge subset" extends to class 7–9B. Outcome (b): scenario D′ with repeat on 100NP and HEXACO.
- **Resource.** Training — per estimate from Adaption confirmation screen, limit 3,000 USD for T5, T5‑perm, T5‑rep and R3b. Evaluation requires user GPU: 9B on CPU with 15 GB is infeasible.
- **Status.** Protocol `adapter-identity-t5-protocol.md` not written.

### E6. Personal adapters 7–8B per OPPU/Aplaud recipe (secondarily, GPU)
- **Question.** Does "personal step worse than pooled" and "pairing — subset of ridge" hold on the recipe adopted in this line of work?
- **Data.** Test IPIP‑4: first 400 people × 2 histories. Retest 100NP: 122 pairs.
- **Procedure.** General LoRA on training people, then personal LoRA on 20 responses of each person (recipe from the primary source). Control — same procedure on shuffled history.
- **Metrics.** MSE against general adapter and P4, C, S1, stacking on P4.
- **Resource.** GPU only. **Status:** awaiting GPU; protocol prior to launch.

### E7. Confirmatory block IPIP‑5 (tasks 0′, 7, 8, 15)
- **Order.**
  1. `load_ipip5()` and manifest (number of lines, SHA of index list, number of duplicates with IPIP‑1…4).
  2. All predictions: P0–P7, T0, H9‑a/b, T1, T2, R5 × 4, T5, T5‑perm — real and 4 perm — plus cohort curve (20 subsamples × N grid).
  3. Prediction hashes in manifest.
  4. Analysis by single command `adapter_identity_confirm5.py`.
- **Hypotheses.** H1/H1+, H2a/H2b, H3, H4, H9, H10, H11 (plan v3).
- **Output.** `adapter-identity-ipip5.json`, Table 6, Fig. 3.
- **Resource.** R5 about 70,000 calls; LoRA T1 on CPU (rule 800); T2 and T5 — per E4 and E5.

### E8. Transfer and retest (secondarily)
- **Data.** 100NP T1 → T2, HEXACO T1 → T2, Twin (if archive available).
- **Procedure.** Ladder P0–P7 and T0; R5 by one model (qwen3.5‑397b) on 100NP; T5 on 100NP and HEXACO under scenario D′.
- **Metrics.** MSE, C, decomposition by G‑theory: proportion of variance "person × item", stable between waves (as in Ahn et al.).
- **Status.** Ladder partially computed in R6; no G‑decomposition.

### E9. Method V — project, awaiting user decision, registered as v3.1
Rationale — `manuscript/reviews/2026-12-04-clustering-search.md`.

- **E9‑M1. Mixture of response styles.**
  - GMM-conditional expectation of the target given known history and mixture of regressions. Number of components — by 5-fold CV on training IPIP‑4 from {1, 2, 3, 4, 6, 8, 12}; one component — linear model.
  - Competitors: P4, PS + P4, P5, Grimmond 2025.
  - Metric: MSE, Δ to P4.
  - Rejection: gain < 0.01 or CV selects 1 component.
- **E9‑M2. Type as carrier of prior knowledge.**
  - Person → mixture component → image (corrected render) or textual description of type → VLM / LLM predicts target.
  - Cohort grid N ∈ {25, 50, 100, 200}.
  - Competitors: P1 and P4 at same N, R5 on raw history, same type as text without image.
  - Rejection: loss to P4 at N = 50, or text not worse than image (then image is redundant link).
  - Models: qwen3.5‑397b and gemma‑4‑31b‑it (accept images).
- **Associated.** Fix `l4_shape` in `prototypes/ladder_render.py` with new version and repeat audit C1–K5 and readability tolerance.
- **Resource.** M1 — CPU. M2 — about 20,000 calls with images, limit 1,000 USD.

### E10. Knowledge of structure (R6‑C with LLM, exploratory)
- 1,225 pairs of IPIP‑50 items → qwen3.5‑397b and deepseek‑v4‑flash estimate correlation. Metric — correlation with empirical IPIP‑4 matrix. Compared to C̃ by target items.

---

## 5. Benchmarks — replication of published results

General rules:
- Protocol of each replication fixed before launch.
- "Replicated" = sign and order as in original plus 95 % CI on people.
- On IPIP‑5 — only after E7.

**Main text (S5).**

| Code | Original (what we replicate) | Data | Procedure and metric | Our addition |
|---|---|---|---|---|
| **B1** | Ahn, Mao, Lee 2026, arXiv 2608.29455v2: item mean ≥ LLM in all 4 sets (Table 2A); ridge on other people 15.35 % vs 5.28 % de-centered R² on Twin (SI 1.1.7) | Twin, IPIP‑4, 100NP, HEXACO | De-centered R², permutation of predictions between people, G-decomposition on retest | Equal input, C̃, L/D |
| **B2** | Grimmond, Brown, Hawkins, PNAS 2025: response style predicts hidden domain (Fig. 4B) | IPIP‑4 (same archive), Twin, HEXACO, 100NP | Hide one domain; PS vs PS + 4 domains; MSE | Comparison with P4 and C |
| **B4** | Suh et al., ACL 2026 (GEMS): few-shot FT LLM 7–8B 66.36 % vs MF 62.77 % option selection accuracy, imputation 60 % (Table 1, 5) | Twin (direct replication), IPIP‑4 | Setting 1: MF, kNN, LLM; option accuracy | Ridge and P1 on the same input; T5 as our analog |
| **B5** | Aplaud/OPPU, arXiv 2609.04738v1: personal PEFT better than general on surveys | IPIP‑4 (T1 — available), E6 on GPU | General vs personal LoRA; MSE | P1, P4, permutation; our result is opposite |
| **B10** | Gerlach et al. 2018, Nat Hum Behav: 4 types by GMM with enrichment vs zero (Fig. 2b); criticism Katahira 2020, Freudenstein 2019 | IPIP‑4, Twin, HEXACO, 100NP | GMM on 5 points, BIC, enrichment vs shuffled zero | How many types survive 20-item history; input for E9 |

**Appendix F** (secondary, by residual principle):
- **B3** — Mõttus 2017/2019, stability of item residuals (median 0.23–0.34): 100NP, HEXACO.
- **B6** — Sui 2026, LoRA update energy vs pseudo-users: IPIP‑1…3.
- **B7** — Xu 2026 (VISTA), control "latent stranger" (+8.7 p.p.): all corpora.
- **B8** — Toubia 2025 / Park 2024, normalization by retest ceiling: Twin W1–W4, 100NP, HEXACO.
- **B9** — semantic predictability of item correlations: = E10.
- **B11–B13** — norms of visual encoding (Cleveland & McGill, Valdez & Mehrabian, Ćwiek): only with E9‑M2.

---

## 6. Resource summary and queue

| Queue | Experiment | With | Blocker |
|---|---|---|---|
| 1 | E1, E2, task 0′ | CPU | — |
| 2 | E3a → E3b → E3c | Adaption, slots 1–3 | permission to continue pilot |
| 3 | E4 (format R3), protocol T5 | CPU and Adaption (download) | — |
| 4 | E5: training T5, T5‑perm, T5‑rep | Adaption | protocol T5 |
| 5 | E5: evaluation; E6 | User GPU | GPU |
| 6 | E9 (after solution), registration v3.1 | CPU and Adaption | user solution |
| 7 | E7: all predictions on IPIP‑5, analysis | all of the above | E1–E5 |
| 8 | E8, B1–B10 | CPU and Adaption | after E7 for IPIP‑5 |
