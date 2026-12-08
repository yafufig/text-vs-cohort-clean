---
title: "Text vs. Cohort — amendment v3.19 (per reviews prior to unsealing: H11b sensitivity, N* separation, 'scale key' base, reference reader E11f, MICE, text relabeling control)"
type: plan-amendment
created: 2026-12-06
status: pre-registered
version: v3.19
amends: "[[text-vs-cohort-plan-v3]], v3.4, v3.8, v3.10, v3.12/v3.16, v3.15"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.19

**When and why.** 2026-12-06, after two reviews (`manuscript/reviews/2026-12-06-review.md`) and the user's decision to "accept recommendations" (log, 08:20). IPIP-5 targets were not read; the prediction manifest was not committed. Everything below saw **open IPIP-4** (exploration). Therefore, no item changes the core verdict rules of v3/v3.4/v3.14: only **registered sensitivities and descriptive blocks** are added, which are reported alongside the main ones. If the main verdict and sensitivity diverge, the article states "depends on ..." with both numbers.

## 1. H11b (and H10b, H12b): stacking fit sensitivity (review M2)

- The main analysis does not change: β_j by OLS without an intercept on training people 0–399 (cross-fit P4), threshold −0.005.
- **S-stack (new).** β_j is fitted on **test IPIP-4** (1,600 open; for T5-27B — its 800; for R5 — the first 200, if the block is full for the model) — people the adapter did not see during training; P4 on them is the usual cohort prediction (α = 30). β_j is then applied to IPIP-5 unchanged. Decisions follow the same thresholds, on a separate line "S-stack".
- Scale k for C̃ remains from training; the word "conservative" regarding k is removed from the text (by IPIP-4 numbers k_train 1.297 > k_test 1.230).

## 2. N*: separation and competitor sensitivity (M4)

- **N*₀** — for X without cohort calibration (R5, text-only without cohort): as in v3.10. **N*_trained** — for X trained on 2,000 cohort people (T5, T1, R3): reported with the note "upper-bounded by its own training cohort; grid upper limit — 2,000".
- **Envelope sensitivity (descriptive):** min(P1_N, P2_N, P3_N, P4_N, P4-CV_N), where P4-CV_N is ridge with α by 5-fold CV within N subsample (α grid as for P4-CV); same seed 6060 and 200 subsamples.
- **Interpolation:** N* is additionally reported via log-linear interpolation between grid nodes (descriptive). The text indicates if ρ(size, N*) holds at a single point (conclusion without 27B).

## 3. P4-CV alongside P4 (M9)

In all tables S4/S5/S6, Δ to P4-CV stands next to Δ to P4. The word "parity" is used only with specification of the reference.

## 4. MICE as a descriptive competitor (M9)

- **P8_mice:** `sklearn.impute.IterativeImputer(BayesianRidge, max_iter=10, sample_posterior=False, random_state=0)`, training on 2,000 training people IPIP‑4 (all 50 items), prediction of 10 C items from 20 history items (the remaining 20 — missing). No verdict; included in the "All X" table and in the IPIP‑5 prediction manifest.

## 5. E11: "scale key" database (M5)

- **K_key** = binary kernel 50 × 50: +1 if items are of the same domain and same key sign; −1 — same domain, different sign; 0 — different domains (diagonal 1). The key is the published IPIP‑50 key.
- Reported: similarity of K_key with K_ref (mknn k ∈ {3, 5, 10, 20}, RSA, CKA), its N_eq, and **gain of model kernels over the key**: (a) difference of metrics model − K_key with bootstrap of people K_ref (1,000, seed 4242); (b) partial RSA: Spearman(model vector, K_ref vector | K_key vector). Interpretation: "knowledge beyond the key" if the lower bound of (a) > 0 by CKA and RSA.

## 6. E11f: reference reader on raw responses (M7)

- Same reader protocol (ridge, fitting on people 0–199 IPIP‑4‑test, evaluation 200–399), but input — 20 raw history responses. This is the ceiling of what a linear reader can extract at n = 200. Shares and gains of hidden state readers are reported relative to this reference as well.
- In E11e CKA to C responses is divided by the ceiling (CKA of history response kernel to C kernel: 0.039 / 0.064) — descriptively.

## 7. Control of item text relabeling (M3; user assignment 2026‑12‑06 "if you have time, do it")

**Question.** Does the fine-tuned model derive the "response ↔ item" pairing from the cohort data or from a priori knowledge of text meanings? The real versus perm control does not distinguish this.

**Design.**
- Permutation π of texts of 50 items: `np.random.default_rng(9393).permutation(50)`, if fixed points exist — repeated call of the same generator until a permutation without fixed points is obtained. Item j is shown with the text of item π(j) **both in training and in evaluation**; responses, order, template, and recipe remain unchanged.
- **T5‑2b‑relabel:** `Qwen/Qwen3.5-2B`, recipe R3/T5 v1.0 (as t5‑2b‑real), CSV from 2,000 training people IPIP‑4 with relabeled texts, Adaption AutoScientist, `max_iterations=1`.
- Evaluation: merging LoRA with the corrected function `adapter_identity_t5_gpu.merge` (class by keys, tolerance B ≠ 0), reading on Apple MPS with the same template and format selection rule (200 training people), splits: training 0–399, test IPIP‑4 first 400, IPIP‑5 first 400 (if completed before the cutoff; otherwise "not tested (deadline)").
- Comparison — **t5‑2b‑real on the same people** (and t5‑2b‑perm).

**Metrics and reading (descriptive, without Holm).** C̃̄ (50 splits) and Δ to P4.
- Ratio R = C̃̄(relabel) / C̃̄(real) with people bootstrap.
- **R ≥ 0.7 (lower CI bound ≥ 0.5)** → "pairing is mainly from cohort data".
- **Upper CI bound R ≤ 0.5** → "a substantial part of the pairing relies on the meaning of item texts".
- Otherwise — "not distinguished".
- Author's forecast: R ≈ 0.8–1.0 (2B knows little about the meaning of items; real and perm differ by an order of magnitude).

## 8. Texts (M1, M6, M7, M8, M10)

- §3.8: full table v3.1–v3.19 with column "what was visible" (whether IPIP‑4 was opened; which results); mark v3.10, v3.14, v3.17, v3.19 as written after exploration.
- H17 — only descriptive (table for all metrics, without "outcomes").
- Formulations "PRH / LeCun / Plato's Key tested on people" → "we test implications … on behavioral data of people".
- Appendix B: caveats about pooling and resolution, generalization of Table 4 for images only for Qwen.
- Literature: GEMS (graph method without LLM), Ahn check against PDF, LeCun — `lecun2022path`, criticism of silicon sampling.

## 9. Budget and deadline

Adaption — one training of 2B (user limit does not restrict). vast.ai is not used (remainder ≈ $1.2 up to $55 limit). Everything in items 1–6 — locally on CPU. Data collection cutoff — 2026‑12‑06 15:00; unsealing of IPIP‑5 — only by user decision.
