<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R5. Large models with human history in the prompt: are they more accurate than ridge and do they need pairing of responses to items?

Version 1.0, fixed on December 4, 2026. At the time of fixing, only one technical request without questionnaire data was sent to the host models. Test responses for IPIP‑4 were not sent to the models. Results for R3 and R4 on IPIP‑4 have not been obtained.

## Why

A personal LoRA on 0.6–1.5B loses to ridge. A prompt with history was tested only on Qwen3‑0.6B on 100NP. A general 4B model fine-tuned to read history (R3) is still training. The main objection to the article: all tested models are small. R5 tests the same question on models from 31B to 397B from four families, without training. Metrics, people, and competitors are the same.

**Claim.** A large language model given 20 human responses to IPIP‑50 in the prompt predicts their responses to 10 conscientiousness items:

- no more accurately than ridge trained on 2,000 other people on the same 20 items;
- its gain in distinguishing people depends on the genuine pairing of responses to items.

**Reader's decision:** is an LLM with hundreds of billions of parameters needed for personalized questionnaire predictions if a training cohort is available.

## Data

IPIP‑4 from the [R3 protocol](adapter-identity-r3-protocol.md): records 10800–14399, 2,000 training and 1,600 test people. Histories E+A and ES+O (20 items each), target — 10 items C.

Primary analysis — on all 1,600 test people, this is 800 pairs. Separately, we report the first 800 people on which R3 is evaluated. Training people serve only for ridge, item mean, and a trial format run.

Data — an open anonymous archive from Open Psychometrics. Responses of test people are sent to Adaption host models with `store=false`, at the user's instruction and expense to Adaption. Responses are not saved in the repository.

## Models

Adaption host models, one per family:

| ID | Model |
|---|---|
| `qwen3.5-397b` | Qwen3.5‑397B‑A17B |
| `deepseek-v4-flash` | DeepSeek‑V4‑Flash |
| `glm-5.2` | GLM‑5.2 |
| `gemma-4-31b-it` | Gemma‑4‑31B‑it |

Call: Chat Completions with parameters `temperature=0`, `seed=0`, `response_format={"type": "json_object"}`, `store=false`. The minimum reasoning level is selected on a trial run (see below).

## Prompt and prediction

One call per person, history, and condition. The prompt consists of three parts:

- instruction;
- 20 history statements with the person's ratings in codebook order;
- 10 target statements, numbered 1–10.

The model returns JSON `{"predictions": [{"item": k, "probabilities": [p1, p2, p3, p4, p5]}, ...]}`. These are the probabilities that a person chose 1…5. The forecast is the expectation over the normalized distribution.

A response is considered invalid if the JSON does not parse, not all 10 items are present, or there are negative values. Then up to two retries are made with `seed=1`, `2`. If those are also invalid, the forecast for the item is replaced by the item mean among training people, and the case is recorded. A model with a proportion of invalid responses above 2% is reported, but no conclusions are drawn about it.

The exact prompt template is in `adapter_identity_r5.py`.

## Conditions

- **LLM‑real** — real history.
- **LLM‑perm** — history permuted within scale and direction (`shuffle_within_key`, seed 1974, as in R3). Four permutations per history, forecasts are averaged.
- **LLM‑none** — same prompt without history: the model knows only the item texts. One call per person.
- **Ridge**: `alpha=30`, standardization, trained on 2,000 training people.
- **Pooled** — item mean among training people.

## Statistics and decisions (for each model separately)

Bootstrap — 10,000 samples, by people for MSE (seed 42) or by pairs for assignment. Pairs are built from history histograms (`pairs_and_draws`), as in R1–R3.

- **Q1, primary.** MSE(LLM‑real) − MSE(ridge), averaging over two histories within a person. Threshold 0.02 and four outcomes — as in R3:
  - upper bound < −0.02 — LLM is more accurate than ridge;
  - lower bound > 0.02 — LLM is worse;
  - interval within ±0.02 — equivalence;
  - otherwise — insufficient precision.
- **Q2.** Centered assignment gain of LLM‑real minus LLM‑perm. The replication criterion is the same: both histories are positive and the lower bound is above zero. Alongside — the same quantity for ridge (R1a on the same people).
- **Secondary.**
  - MSE(LLM‑real) − MSE(LLM‑perm): whether pairing is needed for accuracy.
  - MSE(LLM‑real) − MSE(LLM‑none): whether the model uses history at all.
  - MSE(LLM‑real) − MSE(pooled).
  - Stacking `y ~ ridge + LLM‑real` by item with 5-fold cross-fitting on test people (seed 1221), MSE difference with ridge. This is an exploration: the models did not see training people.
  - Proportion of invalid responses and tokens spent.

**Overall conclusion for the model family:**

- if none of the four models is "more accurate than ridge" on Q1, in the article we write: "models up to 397B with history in the prompt did not surpass ridge";
- if at least one is "more accurate" — we report this as the main counterexample to the article's conclusion.

The number of models that yielded Q2 by criterion is reported as is. There are no corrections for multiplicity for Q2. Each model is a separate observation; we interpret only the agreement between them.

## Trial run (before test people)

On 20 training people, both stories, only LLM‑real. Only technical parameters are allowed to be changed:

- `max_tokens`;
- reasoning level (`reasoning_effort`, from the minimum available);
- JSON markup in the instruction — if the share of invalid responses exceeds 5%.

The meaning of the instruction, conditions, and solution rules do not change. All changes are recorded as an amendment with a version number before the first request with test people. MSE on trial people is not used for any selection.

## Premortem

| Cause of failure | Consequence | Protection |
|---|---|---|
| Model poorly outputs probabilities | Distributions compressed toward the center or degenerate, extra error | We separately report MSE of expectation and MSE of the distribution mode. Conclusion is drawn based on the primary expectation |
| Reasoning consumes token budget, response truncated | Invalid responses | Trial run, 2% threshold, retries |
| Model saw the IPIP archive during training | Overestimation of accuracy for LLM | Direction of bias favors LLM. A negative result remains conservative |
| Non-determinism of host inference | Small noise | `temperature=0`, `seed`. We log a repeated call for 50 requests |
| Inability to distinguish expectation and sample | No `logprobs` | Distribution is requested explicitly. This difference from R3 is stated in the limitations |

## Consumption

According to Adaption pricing, approximately 20–40 million input tokens are expected for all models. This amounts to tens of credits. We record actual tokens for each model. Keys are slots 2 and 3; slot 1 is occupied by R3.

## Amendment v1.1 (2026‑12‑04, plan v3, task 6′; before IPIP‑5)

- For all models `reasoning_effort=none`, `max_tokens=1500` (pre-test: with reasoning, glm and deepseek do not output a response).
- Added subcommand `train`: training people IPIP‑4 (keys `100000 + index`), real conditions, 4 perm (seed 1974 within block), none, and repeated real (`|rep`) for the first 100 people — for `Var_repeat` in technical gate v3.
- Predictions on training people are used only to estimate parameters R5‑mc, R5‑cal, R5‑stack, scale `k` of normalized C̃, and tolerance (plan v3, §2–§5). No parameter is tuned on test people.
- Pilot: 20 training people (indices 0–19), then full block 0–2000. Rows 20–79 were already used in the pre-test; their repeated call is permitted; the pre-test cache is not mixed with the v1.1 cache.
