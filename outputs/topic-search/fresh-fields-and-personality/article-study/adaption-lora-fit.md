<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# Adaption for the study of personal LoRAs

Verification on December 4, 2026: full documentation ([llms-full.txt](https://docs.adaptionlabs.ai/llms-full.txt)), SDK `adaption==0.20.0`, and read-only requests using three keys from the local environment. No datasets, training, or inference were launched. There are no expenses.

## What the keys showed

Keys for slots 1–3 are valid: `autoscientist.list_models()` and `models.list(type="hosted")` respond in all three organizations. Slot 1 shows 13 datasets from previous work and not a single AutoScientist launch. Slot 4 is empty. The balance API was not found in the documentation. To estimate training costs, there is only a confirmation screen in the application; `autoscientist.create` has no estimate mode.

The live AutoScientist catalog in these organizations is broader than the public table. It includes `Qwen/Qwen3.5-2B`, `Qwen/Qwen3-4B-Base`, `Qwen/Qwen3.6-27B`, `google/gemma-3-4b-pt` (SFT only), while `Qwen/Qwen3.5-0.8B`, `google/gemma-3-4b-it`, `meta-llama/Llama-3.2-3B-Instruct`, and `Mistral-7B` are absent.

## Applicability to the article's questions

| Experiment requirement | What the platform provides | Conclusion |
|---|---|---|
| Separate adapter for each person based on 15–32 responses | One run trains one adapter. SFT requires at least 1,000 effective rows; additional data is obtained via synthetic augmentation. [Row count](https://docs.adaptionlabs.ai/autoscientist/supported-models/#row-count) | The personal step of the article on the platform is infeasible without changing the studied mode. It remains local. |
| Identical recipe for real and shuffled history | It is possible to fix `model`, `hyperparams` (rank, alpha, modules, epochs, lr) and `max_iterations=1`. There is no training seed field. The AutoScientist loop itself changes the recipe between iterations. [Hyperparameters](https://docs.adaptionlabs.ai/autoscientist/recommended-hyperparameters/) | Paired runs are comparable only with one iteration and a fully specified recipe. Unreproducible initialization randomness remains. |
| Forecast as expectation over probabilities of options 1–5 | Chat Completions and Responses lack `logprobs`. Trained models are not served via API; the archive of the best iteration is downloaded (`adapter_model.safetensors`). [Download](https://docs.adaptionlabs.ai/autoscientist/download-the-model/) | Evaluation is performed locally on downloaded weights. |
| Quality metric | `best_win_rate` — pairwise comparison with baseline based on user data scores. | Uninformative for the article. We use our own metrics. |
| Hosted models for prompt control | 9 models from 26B to 397B, price from 0.039 to 1.40 credits per 1 million input tokens. Without `logprobs`. | Prompt control of a large model is possible based on generated scores, without expectation over probabilities. |

## Where the platform can yield a new observation

The platform is suitable for a general adapter conditioned on history, in the spirit of Centaur. A row is a prompt with a person's history and one target item; the response is their score. Tens of thousands of rows are obtained from training people. Two training versions: real histories and histories shuffled within scale and direction, with identical targets. This design tests a different question: whether the amortized model uses pairing of responses to items on new people, and whether it reduces the gap with ridge in terms of MSE. It does not replace the personal experiment. It should be run only if peer review shows that without a large model the article's conclusion changes. The decision and criterion must be fixed before running.
