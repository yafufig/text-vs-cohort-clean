<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R3. General model, fine-tuned to read a person's history: is it more accurate than ridge and does it need pairing of responses to items?

Version 1.0, fixed on December 4, 2026, before creating datasets on the platform and before reading responses from the IPIP‑4 sample.

## Original claim and why we are testing it

The personal LoRA from the article loses to ridge in MSE and extracts approximately half as much from the genuine "item — response" pairing as ridge does (R1c on IPIP‑1 and IPIP‑2). The strongest objection from field validation comes from GEMS (Suh, Moon, Chang, ACL 2026, Tables 1 and 5). On Twin‑2K, few-shot fine-tuning of a single general 7–8B model, which receives 8 human responses in the prompt, yields 66.36% accuracy in option selection versus 62.77% for matrix factorization. Thus, the loss of our LoRA may be explained by the design of the personal step (rank 4, one projection, 35 steps on 20 examples), rather than by LLMs inherently extracting less than linear models.

**Claim R3 in one sentence.** On new people from IPIP‑50, a general LLM fine-tuned to predict the score of a target item based on a history of 20 responses in the prompt yields MSE no worse than ridge on the same 2,000 training people, and its gain in assignment depends on the genuine pairing of responses to items.

Unit of analysis — person (MSE) and pair of people (assignment). Population — respondents from the open IPIP‑50 archive with `IPC=1`. Reader's decision: is an LLM needed for personalizing questionnaire predictions, or is ridge on the same input sufficient.

## Thought experiment before launch

- **If R3 is more accurate than ridge and the gain requires pairing:** the article's conclusion narrows to "a small personal adapter loses, but a general conditioned model does not." This aligns with GEMS in direction and transfers it to MSE and the Big Five questionnaire with control via permutation.
- **If R3 is worse than ridge or does not differ from it:** the conclusion "ridge on the same input is no worse than LLM" extends from the personal LoRA to the general 4B model trained on the same people. This limits the transfer of the GEMS result to our setup.
- **If the interval is wide:** the question remains open; we do not declare an absence of difference.

Any precise outcome changes the formulation of the article's main conclusion. This justifies the expense.

## Data

IPIP‑50, archive and filters from the [IPIP protocol](adapter-identity-ipip-confirmation.md), same lottery `28477` and permutation `99860`. IPIP‑4 sample — records 10800–14399: 2,000 training and 1,600 test. Records do not overlap with IPIP‑1/2/3 or with other experiments. Before fixing, only the presence of 14,893 suitable records was verified; the responses themselves were not read. Histories E+A and ES+O (20 items each), target — 10 items C, as in the main experiment.

## Training on Adaption

- **Rows.** For each training person, each of the two stories, and each of the 10 target items — one row: 2,000 × 2 × 10 = 40,000 rows. Prompt: fixed instruction, 20 story statements with the person's answers in the original codebook order, then the target statement. Completion — a single digit 1–5. The prompt template is saved in the code.
- **Model.** `Qwen/Qwen3-4B-Base` from the live catalog. The Qwen3 architecture allows evaluating the downloaded adapter locally.
- **Recipe.** Specified explicitly: `training_type=lora`, `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`, `lora_trainable_modules=all-linear`, `n_epochs=2`, `learning_rate=1e-4`, `lr_scheduler_type=cosine`, `warmup_ratio=0.03`, `train_on_inputs=false`, `max_iterations=1`, without augmentation. The API does not set a training seed.
- **Dataset processing.** `processing_mode="raw"`, mapping `prompt`/`completion`.
- **One run**, slot 1. Repeat only upon platform error, with the same recipe and the same dataset. Record the reason for repetition.

## Local Evaluation

Download the best checkpoint, verify `adapter_config.json`, the actual recipe from `get`, and a snapshot of `get_best_launch_config`. Prediction — expectation over the five digits after the prompt.

**Prompt format.** The platform does not document the chat template for SFT. Before the test, compute cross-entropy on 200 random training people (seed 4049) for two formats: raw text and the tokenizer's chat template. Select the format with lower entropy and record all values. Refinement v1.1 prior to dataset creation: completion is a digit without a space, prompt ends with `Rating:`. Since the platform may insert a separator between the prompt and completion, three separator variants (empty, space, newline) are added to the raw format; selection among all variants follows the same rule on the same 200 training people. Test people do not participate in the selection.

**Conditions on 1,600 test people** (due to CPU budget, take the first 800 in permutation order, which is 400 pairs; if time permits, compute all 1,600 and report both results, with 800 remaining primary):

- **FT‑real:** real story.
- **FT‑perm:** same model, story permuted within scale and direction. Two independent permutations per story, predictions are averaged.
- **Ridge:** `alpha=30`, standardization, trained on the same 2,000 people.
- **Pooled:** mean per item across training people.

## Statistics and Decisions

Bootstrap 10,000 samples of people (MSE) or pairs (assignment). Pairs are constructed based on story histograms, as in the main experiment.

- **Q1, primary.** MSE(FT‑real) − MSE(ridge), averaging over two stories within a person. Threshold of practical significance 0.02 MSE (about 1.5% of ridge error).
  - Upper bound below −0.02 — FT is more accurate than ridge.
  - Lower bound above +0.02 — FT is worse than ridge.
  - Interval inside [−0.02; +0.02] — practical equivalence.
  - Otherwise — insufficient precision.
- **Q2.** Centered gain of assignment FT‑real minus FT‑perm. Repetition criterion from confirmation: both stories are positive and the lower bound is above zero. For comparison on the same people — the same value for ridge (R1a).
- **Secondary.** Centered assignment FT‑real minus ridge. MSE FT‑perm minus MSE ridge. Absolute MSE.

## Premortem: why the result may turn out to be incorrect

| Cause of failure | Evidence | Consequence | Cheap distinguishing test | When removed |
|---|---|---|---|---|
| Mismatch between training and evaluation format | SFT template not documented | Inflated FT error | Format selection by entropy on training people; proportion of probability mass on digits 1–5 | Mass on digits > 0.9 for training people |
| Platform re-selects the recipe | AutoScientist changes the recipe between iterations | Incomparability with the declared recipe | `max_iterations=1`, verification of `best_hyperparams` | Actual recipe matches the specified one |
| Leakage of test people | Shared archive | Inflation of accuracy | IPIP‑4 records do not overlap with training people | By construction |
| Model learns frequency by item, and ignores the story | Usual behavior | FT ≈ pooled | Comparison with pooled and FT‑perm | Q2 and difference with pooled |
| Repeated questionnaires from different addresses | Cannot be excluded | Slight inflation for all methods equally | — | Limitation is indicated |
| Insufficient CPU to evaluate 1,600 people | 4 cores, 4B bf16 | Lower accuracy | Primary 800, story prefix cache | Width of Q1 interval < 0.06 |

## Cost

Price of the run before creation is unknown: `autoscientist.create` has no estimation mode. Cost is approved by the user within 1,500 USD per account. We record the actual charge if it becomes visible.
