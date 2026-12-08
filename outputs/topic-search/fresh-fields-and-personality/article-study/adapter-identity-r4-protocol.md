<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R4. Does personal LoRA have a pairing signal that ridge does not have?

Version 1.0, fixed on December 4, 2026. At the time of fixing:

- test responses IPIP‑4 (records 12800–14399) were not read, models were not run on them;
- predictions of the Qwen3‑4B branch on IPIP‑3 are still being computed, no one has seen them;
- an exploratory estimate on IPIP‑3 for Qwen3‑0.6B is already known from the review (see below). It motivates the test but is not part of the decision.

## Why this test

An independent review of manuscript v0.2 showed that R2 could not distinguish two interpretations:

- **"subset"** — the pairing signal of LoRA is entirely contained in ridge;
- **"own, but small signal"** — LoRA has a pairing signal that ridge does not have, but it is small.

Even if the LoRA signal were completely orthogonal to ridge, the MSE gain from the combination would be about 0.007. This is comparable to the threshold ±0.005, so at best R2 would give a "partial B". The manuscript claim "subset of what a linear model extracts" does not follow from R2. A direct measure is needed that does not depend on calibration.

## Statistics

Notation:

- `d` — prediction of personal LoRA on the actual history minus the average prediction of eight LoRA on permutations. This is the contribution of the pairing to the prediction;
- `e` — ridge residual on the test person: outcome minus prediction of ridge trained on all training people;
- `Y` — outcome.

**Primary S1.** For each history s and each target item j, we compute the Pearson correlation `corr(d_sj, e_sj)` across test people. Then we average over 2 histories × 10 items. Bootstrap: 10,000 samples of people, seed 42; within each sample, correlations are recalculated.

**Reference S0.** The same for `corr(d_sj, Y_sj)`: how much of the outcome the pairing contribution explains in total.

**Secondary:**

- ratio S1/S0;
- P1–P3 from protocol R2 on IPIP‑4. This is a repetition of R2 on a fresh sample, according to its rules.

## Data and models

- **Main check:** Qwen3‑0.6B, IPIP‑50, sample IPIP‑4. These are records 10800–14399 of the same lottery `28477` and permutations `99860`: the first 2,000 are for training, the next 1,600 are for testing. The training people are the same as in R3. The recipe, permutations, and seeds are taken from R2 without changes. Code — `adapter_identity_r2.py` with the added corpus `ipip4`, plus script `adapter_identity_r4.py`.
- **Secondary check:** Qwen3‑4B on IPIP‑3, from saved predictions of branch R2‑4B (bf16-cache, amendment v1.1 to R2).
- **Exploratory check (already unsealed):** Qwen3‑0.6B on IPIP‑3. The reviewer calculated S1 = 0.013 [−0.0003; 0.028] and S0 = 0.058 [0.044; 0.073]. We will recalculate this with the same script.

Evaluating LoRA on test people IPIP‑4 reveals their answers earlier than the R3 evaluation. Protocol R3 was recorded earlier (versions 1.0 and 1.1), and its analysis does not change.

## Decision rule (before viewing)

Threshold 0.02 is chosen as follows. Correlation 0.02 with the ridge residual (MSE about 1.35) yields even with ideal calibration no more than 0.02² × 1.35 ≈ 0.0005 MSE gain. This is an order of magnitude below the practical threshold R2 and about one third of S0 on IPIP‑3.

| Outcome S1 | Conclusion |
|---|---|
| Upper bound < 0.02 and lower ≤ 0 | "Subset within precision": no intrinsic signal of the pairing detected in LoRA beyond ridge, admissible maximum is practically negligible |
| Lower bound > 0 and upper < 0.02 | There is an intrinsic signal, practically negligible. The thesis "subset" is removed, it is replaced by "largely overlaps" |
| Lower bound > 0 and upper ≥ 0.02 | LoRA has an intrinsic signal of the pairing of notable magnitude. The thesis "subset" is removed, the conclusion of the article changes to "LoRA stores a partially different signal, which in this recipe does not yield precision" |
| Otherwise | Insufficient precision. In the article we write "largely overlaps" with an estimate, without "subset" |

For 4B the same rules apply, the conclusion refers to the 4B scale. The exploration evaluation on IPIP‑3 is reported separately and does not change the decision.

## What we keep

Aggregates S0, S1, their ratio and P1–P3 in JSON. Individual predictions remain only in `work/`.
