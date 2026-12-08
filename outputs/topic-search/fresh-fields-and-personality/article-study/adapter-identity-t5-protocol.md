<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# T5. Strong amortized adapter: does the "pairing — subset of ridge" conclusion hold for the 7–9B model class?

Version 1.0, 2026-12-04. Fixed **before** dataset creation and runs on the platform and before any forecasts on IPIP-5. Basis — plan v3 (`input/ideas/text-vs-cohort-plan-v3.md`, §2, H11, tasks T5-a…c) and specification E5 (`input/ideas/text-vs-cohort-experiments.md`).

## Why

The gap review (2026-12-04, §7) considers the main gap that our personal adapter is 0.6B with a recipe selected given known MSE growth. This is not the model class about which OPPU, Aplaud, and GEMS make conclusions: in GEMS, a fine-tuned 7–8B on Twin outperforms MF. T5 is the same setup as R3 (a general model reads a person's history in the prompt), but based on the 7–9B class.

**Claim.** On new people from IPIP-50, a general 9B-class LLM fine-tuned on the same 2,000 training people is not more accurate than ridge on the same input (H11a), adds nothing to it when stacking (H11b), and learns the "response ↔ item" pairing from the data (H11c: T5 vs T5-perm).

## Data

- Training — 2,000 training IPIP-4 (offset 10,800).
- Evaluation — test IPIP-4 (exploration) and test IPIP-5 (confirmation, forecasts before unsealing).
- Histories E+A and ES+O, target — 10 items C.

## Training variants

| Variant | Base | Histories in training | Slot | Role |
|---|---|---|---|---|
| **T5** | `Qwen/Qwen3.5-9B` | real | 2 | confirmation |
| **T5‑perm** | `Qwen/Qwen3.5-9B` | permuted within domain and key, seed 7070; targets the same | 3 | control H11c |
| **T5‑rep** | `Qwen/Qwen3.5-9B` | real (same CSV as T5) | 2 | recipe noise (no training seeds) |
| T5‑L | `Qwen/Qwen3.6-27B` | real | 3 | secondary, only if budget and GPU for evaluation allow |

## Rows and recipe (as R3 v1.1, only base changes)

- **Rows.** One row per person × history × target item: 2,000 × 2 × 10 = 40,000.
  - Prompt: R3 instruction, 20 history statements with answers in codebook order, then the target statement; ends with `Rating:`.
  - Completion — a single digit 1–5 without a space.
  - Template — function from `adapter_identity_r3.py`, unchanged.
- **Recipe:**
  - `training_type=lora`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_trainable_modules=all-linear`;
  - `n_epochs=2`, `learning_rate=1e-4`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`;
  - `train_on_inputs=false`, `max_iterations=1`, no augmentation;
  - `processing_mode="raw"`, mapping `prompt`/`completion`.

If the platform rejects a parameter for this database, the nearest permissible value is recorded before launch as amendment v1.1. The recipe is not selected.
- **Why recipe R3, and not OPPU.** OPPU is a personal adapter per person, but this is impossible on the platform (no fewer than 1,000 lines per launch). The amortized version in the spirit of GEMS and Centaur is the nearest class that the platform trains. The personal recipe OPPU is tested separately on GPU (E6).

## Before expenditure

1. `list_models` on slots 2 and 3 confirms `Qwen/Qwen3.5-9B` with LoRA. Checked on 2026-12-04, rechecked before launch.
2. CSV hashes, `dataset_id`, `run_id`, requested recipe, and actual recipe (`get`, `best_hyperparams`) are recorded.
3. Reading format is checked before test people. The platform does not document the SFT template, and R3 was found to have `digit_mass ≈ 0`. Therefore, by rule R3 v1.1, on 200 training people (seed 4049), the format with the lowest cross-entropy is selected among raw text with separators "empty / space / newline" and the chat template. **Technical gate:** probability mass on digits 1–5 > 0.9 for training and ≥ 95% for valid predictions. Test people do not participate in the selection.

## Evaluation (locally, by downloaded weights)

- Prediction is the expectation over probabilities of digits 1–5.
- Conditions: real and 4 permutations within domain and key (seed 1974, as for all X) × 2 histories.
- **Volume.** Test IPIP-4 and IPIP-5 — 1,600 people each. Stopping rule — first 800 (plan v2). Plus training IPIP-4 for T5-stack (5-fold cross-fit β_j) and scale `k` for C̃.
- **Computation.** 9B in bf16 on CPU with 15 GB RAM is infeasible. Evaluation awaits user GPU, history prefix cache.
- **Deadline.** T5 predictions on IPIP-5 are saved and hashed in `ipip5-manifest.json` before task 15. If GPU does not appear before launch of task 15, H11 receives the verdict "not tested (platform/GPU)", and this is recorded in the log **before** analysis.

## Statistics and decisions (plan v3, H11)

- **H11a.** Δ5 = MSE(T5) − MSE(P4). Confirmation: lower bound > −0.02. Refutation: upper bound < −0.02.
- **H11b.** MSE(T5-stack) − MSE(P4). Confirmation: lower bound > −0.005. Refutation: upper bound < −0.005.
- **H11c.** C̃(T5) − C̃(T5-perm). Prediction: lower bound > 0.
- **H2b and H3 for T5** — according to general rules v3.
- **Recipe noise.** |MSE(T5) − MSE(T5-rep)| and difference in C̃ are reported. If the difference in MSE exceeds 0.02, the verdict H11a is accompanied by the caveat "within recipe noise".
- **Descriptive:** L/D, option selection accuracy, T5-L.

## Premortem

| Reason for failure | Consequence | Distinguishing test |
|---|---|---|
| Incorrect reading format (as in R3) | Inflated error | Mass tolerance on digits for training people |
| Platform changes the recipe | Incompatibility with R3 | `max_iterations=1`, verification of the actual recipe |
| Model learns only item averages | T5 ≈ P1 | L/D and T5 versus T5‑perm |
| Leakage of test people | Inflation | IPIP‑4 and IPIP‑5 do not overlap with training on construction |
| Pretraining saw the IPIP‑FFM archive | Inflation under scenario D′ | Repeat on 100NP and HEXACO (E8) |
| No GPU by deadline | H11 not tested | Recorded in advance, thesis is narrowed |

## Expenditure

The block "T5, T5‑perm, T5‑rep (+ R3b)" is limited to 3,000 USD (plan v3 §11). The estimate is visible only on the platform confirmation screen. The actual charge for each run is recorded in `knowledge/_meta/log.md`.
