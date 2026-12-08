<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R2. Does personal LoRA add anything to ridge? Confirmation on a fresh IPIP‑3 sample

Version 1.0, fixed on December 4, 2026. The fresh sample was not unsealed: it was only verified that after offset 7200 in the same random permutation of the archive, there are 3,600 suitable records. Responses were not read, and models were not run on it.

## Why this test

The novelty check ([report](manuscript/novelty-review.md)) and confirmation aggregates point to one gap that could change the article's conclusion. On the same people, ridge is more accurate than LoRA and yields greater centered assignment. Hence two interpretations:

- **A. Subset.** LoRA extracts a smaller portion of the same information from history as ridge. Its personal signal adds nothing to ridge.
- **B. Different information.** LoRA, reading item texts, stores a signal absent in ridge but loses due to calibration. Then the "ridge + LoRA" combination is more accurate than ridge alone, and the gain requires genuine pairing of responses to items.

The distinguishing observation is the combination error on new people compared to ridge and to a combination where LoRA is trained on permutations.

## Data and splitting

IPIP‑50, archive and filters from the [IPIP protocol](adapter-identity-ipip-confirmation.md): 2.5% of rows by lottery `28477`, `IPC=1`, all 50 responses 1–5, permutation `99860`. We take records 7200–10799: the first 2,000 for training, the next 1,600 for testing. Records do not overlap with samples IPIP‑1 (0–3599) and IPIP‑2 (3600–7199). Repeat questionnaires from other addresses cannot be excluded. Histories E+A and ES+O, target C, official key.

## Models and recipe

The training and prediction recipe from [adapter_identity_lora.py](adapter_identity_lora.py) without changes: a general adapter of rank 4 on the last `down_proj` (60 steps), a personal adapter of the same rank (35 steps AdamW, lr 0.005, seed 862), eight permutations within scale and direction, the same matching and bootstrap seeds.

- **Main model:** Qwen3‑0.6B, revision from the manifest.
- **Second model (scale):** Qwen3‑4B, revision fixed by hash upon download. Deviation from the recipe: the forward pass for feature caching is performed in bfloat16 because the float32 model does not fit in 15 GB of memory. Adapter training and the head are computed in float32 on cached features, as before. We perform the logit match check with a tolerance corresponding to bfloat16 and record the actual discrepancy.

## Combination with ridge

For each history and each of the 10 target items separately:

1. Ridge (`alpha=30`, standardization) on history responses. On training people, we take ridge predictions across 5 folds (`KFold(5, shuffle=True, random_state=1221)`); on test people — ridge trained on all 2,000.
2. Personal LoRAs are trained by the same recipe and on training people: real history and eight permutations, permutation predictions are averaged. The common adapter is the same, trained on all 2,000.
3. Linear regression with an intercept on training people: `y ~ ridge + lora_real` (combination R) and `y ~ ridge + lora_shuffled` (combination S). Coefficients are applied to test people without changes.

## Primary and secondary statistics

All intervals are 95% CI based on 10,000 bootstrap samples of people (for MSE) or non-overlapping pairs (for assignment), conditionally on trained models. Metrics are averaged over two histories within a person or pair.

- **Primary P1 (Qwen3‑0.6B).** Δ = MSE(R) − MSE(ridge) on 1,600 test people.
- **P2 (Qwen3‑0.6B).** MSE(R) − MSE(S): whether the gain of the combination requires genuine pairing.
- **P3, replication of the original effect (Qwen3‑0.6B).** Centered gain of LoRA assignment with real history minus with permutations; confirmation criterion: both histories are positive and the lower bound is above zero.
- **Secondary.** P1–P3 for Qwen3‑4B. Centered assignment of combinations R and S minus ridge. Ridge increment over R1a. Absolute MSE of all predictions.

## Decision rules (prior to unsealing)

Practical significance threshold for P1 — 0.005 MSE: about 0.4% of ridge error on IPIP and about 1% of the MSE difference between ridge and the common model.

- **Reading B confirmed**, if the upper bound of P1 is below −0.005 and the upper bound of P2 is below zero. Then in the article: LoRA stores a signal additional to ridge, and this signal requires genuine pairing.
- **Partial support for B**, if the upper bound of P1 is below zero, but P2 includes zero or the gain is below the threshold. Then LoRA adds to ridge, but the link of the addition to pairing is not established or the addition is practically small.
- **Reading A confirmed**, if the P1 interval lies entirely within [−0.005; +0.005] or is above zero. Then personal LoRA in this mode does not add practically significant information to ridge.
- **Insufficient precision** — in all other cases. We do not declare absence of an effect.
- **P3** counts as a third independent replication of the original effect only by the confirmation criterion. Otherwise, we report the result as a non-replication.
- The same rules apply to Qwen3‑4B; the conclusion pertains to the 4B scale under bf16 deviation.

The divergence of bf16 logits exceeding 0.05 in absolute value for Qwen3‑4B halts the 4B branch until the cause is clarified. The main 0.6B branch does not depend on it.

## Exploration part on already unsealed data

The same P1 and P2 are calculated on IPIP‑1, IPIP‑2 and 100NP (Qwen3‑0.6B). For 100NP, the target answers are T2, ridge, and the combination trained on T2 training people. These results are marked as exploratory and do not change decisions regarding IPIP‑3.

## What is saved

Aggregates, combination coefficients, input and weight hashes, actual bf16 divergence. Individual predictions and answers — only in `work/`.

## Amendment v1.1 (before obtaining Qwen3‑4B results)

The first run of the 4B branch was halted by the rule above: logit divergence of 0.070 without update and 0.104 with random update. Diagnostics on the same 50 prompts: final `norm` and `lm_head` in bfloat16, applied to the cached hidden state, reproduce the logits of the full bf16 model with a divergence of 0.0. The hidden state cache is exact. The divergence is entirely caused by bf16 rounding in the last operations of the reference pass at a logit scale of about 30. For the expected estimate, it does not exceed 0.022. The head in float32 used by the experiment is more precise than the reference.

The check for the 4B branch is replaced: bf16 emulation of the head on the cache must match the full model with a precision of 1e‑3. Divergences of the float head are recorded without a threshold. The 0.6B branch and decision rules remain unchanged. The 4B results at the time of the amendment have not been obtained.
