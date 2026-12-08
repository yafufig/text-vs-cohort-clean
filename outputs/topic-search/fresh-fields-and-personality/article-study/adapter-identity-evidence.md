<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# Personal LoRA and Transfer of the "Question — Answer" Link

The chart shows four main checks. In the first two panels, the bootstrap unit is a pair; in the third, it is a person. [Chart of effects and 95% CIs](adapter-identity-results.png)

## Scientific Result

We evaluated 3,744 questionnaires from four corpora without reusing records. For Qwen3, the contribution of original pairings to the centered assignment metric is confirmed on two IPIP samples and in the repeated 100NP session. On the second IPIP sample, the effect persists after fixing dispersion for Qwen3‑0.6B and Qwen2.5‑1.5B. For simple regression, the ordinary prediction error is smaller in all tested pairwise comparisons with these models. Generalization to the order of responses in the repeated session remains open. This concerns the contribution of responses to specific items in adapter operation and the limits of assessment by a single metric.

By design, the study complements works on personal adapters, generalization to new questions, and zero models for digital twins. We keep the composition of evaluations separate within domain and direction, intervening only in the pairing of the response to the item. We check assignment gain together with prediction error. [Personal OPPU Adapters](https://arxiv.org/abs/2402.04401) · [New Questions in GEMS](https://aclanthology.org/2026.acl-long.2157/) · [Control of Item-Mean Surrogates](https://arxiv.org/html/2608.29455v2)

## Data

| Corpus | Training / validation / closed evaluation | What becomes new during evaluation |
|---|---:|---|
| [Twin‑2K‑500, BFI‑44](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500) | 1,655 / 208 / 195 people | Participant and their responses to the target scale. Both histories and the target relate to the BFI‑44 questionnaire. |
| [HEXACO‑100](https://doi.org/10.1371/journal.pone.0262465.s002) | 208 / 104 / 104 people | Participant, other items, and a repeated session after a median of 13 days. Two histories of 32 responses each and 32 other target items. |
| [OpenPsychometrics, IPIP‑50](https://openpsychometrics.org/_rawdata/) | 2,000 / — / 1,600 people in a fixed sample | Different Big Five wording, new participants, and target responses from the same session. [Sampling rule](adapter-identity-ipip-confirmation.md) |
| [100 Nuances of Personality](https://doi.org/10.17605/OSF.IO/TCFGZ) | 188 / — / 245 complete questionnaires | Different questions, a different re-measurement sample. 25 and 15 items in input histories, 10 target items T2. [Sampling rule](adapter-identity-100np-confirmation.md) |

HEXACO has two tables with 416 rows and 100 items each. Wave matching was verified by the order of author export. Restoration of the original response direction was verified by reproducing published facets on training people. Data publication permits exploratory use under CC BY 4.0. [Methodology](https://doi.org/10.1371/journal.pone.0262465) · [Repository and record license](https://datasetcatalog.nlm.nih.gov/dataset?q=0001826121)

In the 100NP matrices there are 263 candidate items across 871 rows. All 416 known HEXACO participants were excluded prior to splitting. Pairing of identifiers to rows for both sessions was cross-checked against separate author tables. All 2,496 available ratings of the six common items in each wave matched. Of the remaining 455 participants, 433 provided complete responses to the selected items. [100NP Aggregates](adapter-identity-100np-test.json) · [Publication](https://doi.org/10.31234/osf.io/zgwna_v2)

## What was recorded before the closed calculation

Genuine histories are compared with eight permutations of ratings within the original scale and direction. For each person, history, and variant, a separate LoRA of rank 4 is optimized within the final MLP of the transformer. The general adapter is fitted exclusively on training people. Implementation on cache verifies numerical coincidence of logits with direct substitution of the update into the transformer. The method, thresholds, and versions are fixed in the [protocol](adapter-identity-confirmation.md) and [manifest](adapter-identity-confirmation-manifest.json). Manifest verification is performed before loading closed responses.

## Closed results

Difference in gain of correct assignment of predictions after removing the general person level, original assignments minus shuffled ones. Units are MSE, intervals are conditional paired 95% CI. A positive number means that the original pairing of ratings to questions helped it more than the pairing after shuffling.

| Corpus | Pairs | Qwen3‑0.6B | SmolLM2‑135M |
|---|---:|---:|---:|
| Twin BFI | 97 | +0.0319 [−0.0228; +0.0827] | −0.0074 [−0.0272; +0.0133] |
| HEXACO T1 → T2 | 52 | +0.0063 [−0.0292; +0.0425] | +0.0124 [−0.0051; +0.0306] |
| IPIP‑50 | 800 | +0.0407 [+0.0214; +0.0599] | +0.0045 [−0.0031; +0.0120] |
| 100NP T1 → T2 | 122 | +0.0548 [+0.0115; +0.1008] | +0.0112 [−0.0078; +0.0310] |

For Qwen, signs diverge across two histories in the original Twin and HEXACO. Their joint confirmation criterion is not met. Intervals in both cases allow effects beyond the predefined range of small effects [−0.02; +0.02], especially with 52 HEXACO pairs. [Closed aggregates](adapter-identity-blind.json)

On IPIP‑50, both Qwen stories yielded positive estimates (+0.0459 and +0.0354), and the primary interval lies above zero. This is an independent result for predicting other items from the same session. For SmolLM2, the interval includes zero. A total of 25,218 rows were randomly examined, 14,893 passed filters. Of these, 3,600 were used for training and evaluation. [Frozen sampling rule](adapter-identity-ipip-confirmation.md) · [Aggregates](adapter-identity-ipip-test.json)

In the repeat session on 100NP, both Qwen estimates are also positive (+0.0483 and +0.0614). This is evidence of transfer of a narrow effect to responses on another day without overlap with HEXACO. A subsample of candidate items was used; the original T1 scale had six options, and three openness items gave a smaller role to O in the second story. A different protocol and differing interval widths do not establish a difference in effect between HEXACO and 100NP. [Aggregates](adapter-identity-100np-test.json)

The usual absolute error of Qwen LoRA is higher than the error of the general model and ridge in all four closed comparisons of Twin and HEXACO. The MSE averaged over the two stories is **1.456** versus **0.896** for ridge on Twin, **1.743** versus **1.204** on HEXACO. SmolLM2 shows qualitatively the same pattern. At the same time, for Qwen on Twin, the mean centered gain of correct assignment (before subtracting permutation) equals 0.335, while for ridge it is 0.312. Evaluating personalization quality solely by distinguishing people in this mode is risky: a personal model may better separate people by one method while yielding substantially less accurate values. The advantage of 0.335 over 0.312 is itself not statistically confirmed and is provided here to illustrate the difference in metrics. [Closed aggregates](adapter-identity-blind.json)

On IPIP‑50, the MSE for Qwen LoRA is **1.937**, for general Qwen **1.529**, and for ridge **1.321**. The positive effect of preserving pairings within the adapter coexists with a large loss compared to the ordinary predictor. The point MSEs themselves across corpora cannot be compared as a single ranking, since the sets of items and people change. [IPIP‑50 Aggregates](adapter-identity-ipip-test.json)

In an additional analysis, a person is compared by response profile with unit dispersion or by item ranks. On IPIP‑50, the effect intervals still include zero under both such metrics: +0.0129 [−0.0090; +0.0348] under normalization and +0.0185 [−0.0040; +0.0414] by ranks. Under ordinary MSE, the excess error of Qwen LoRA over ridge equals +0.616 [+0.579; +0.651]. Here, the first two estimates use dimensionless profiles, the last uses MSE on the response scale. [IPIP‑50 robustness check](adapter-identity-sensitivity-ipip.json)

At 100NP, the intervals for two additional metrics also include zero: +0.0269 [−0.0421; +0.0980] and +0.0347 [−0.0377; +0.1088]. The paired excess error of Qwen over ridge is positive in all four corpora. On Twin, it amounts to +0.559 [+0.456; +0.667], in HEXACO +0.539 [+0.443; +0.641], and on 100NP +0.334 [+0.276; +0.392]. Averaging is performed across histories within a person, bootstrap across people. [Twin](adapter-identity-sensitivity-twin.json) · [HEXACO](adapter-identity-sensitivity-hexaco.json) · [100NP](adapter-identity-sensitivity-100np.json)

In the second IPIP‑50 sample without reuse of records, Qwen3 replicated the result after centering: +0.0465 [+0.0290; +0.0638]. After scaling profiles to unit dispersion, it amounted to +0.0274 [+0.0073; +0.0480], and by ranks +0.0183 [−0.0025; +0.0400]. A single amplitude does not explain the entire observed gain in this sample. The rank estimate nearly coincided with the first IPIP sample and remains imprecise. The paired excess absolute error over ridge is +0.598 [+0.564; +0.634]. [Second sample, aggregates](adapter-identity-ipip-fresh-qwen3.json)

A fresh IPIP sample confirmed the directional effect for Qwen2.5‑1.5B‑Instruct as well. After centering, it amounts to +0.0286 [+0.0106; +0.0470], with unit dispersion +0.0241 [+0.0028; +0.0460], and by ranks +0.0143 [−0.0080; +0.0374]. MSE LoRA exceeds ridge error by 0.528 [0.495; 0.561]. These two Qwen models are compared on the same people. Two positive intervals confirm the presence of an effect for each model in this mode. Comparing their magnitudes requires a paired inter-model test. [Qwen2.5, aggregates](adapter-identity-ipip-fresh-qwen25.json)

In the main retest, ridge is trained on T2 outcomes of other people, whereas the general adapter is initially calibrated on T1. In an additional control, both schemes received access to T2 distributions. The general adapter was given ratings of target items from T2 of training people. The paired excess error of Qwen LoRA over ridge persisted on HEXACO (+0.522 [+0.427; +0.623]) and 100NP (+0.348 [+0.289; +0.408]). The estimate of the centered effect on 100NP remained positive (+0.066 [+0.023; +0.113]), while on HEXACO the interval still includes zero. Ridge models dependencies between responses to different items on training people; the general LoRA step fits distributions across items. [Retest HEXACO](adapter-identity-wave2-hexaco.json) · [Retest 100NP](adapter-identity-wave2-100np.json)

On the same 245 participants 100NP gave the base Qwen3‑0.6B the true T1 answers directly in the prompt. The MSE was 1,333, versus 1.259 for the personal LoRA and 0.925 for ridge. The paired excess of the prompt error over ridge is +0.408 [+0.349; +0.467]. Between LoRA and the prompt a point comparison is available here. For the prompt only the true history was tested, therefore its correct assignment gain of 0.019 enters the comparison as an absolute measure, without subtracting the permutation. [Prompt, aggregates](adapter-identity-100np-in-context.json) · [Prompt and implementation](adapter_identity_in_context.py)

On the same sample 100NP an additional run of Qwen2.5‑1.5B gave +0.0263 [−0.0089; +0.0604] for the centered assignment and +0.444 [+0.387; +0.505] for the MSE excess over ridge. Increasing the model preserved the regression loss. Transfer of the assignment gain to the retest is confirmed for the specific Qwen3, and the estimates for Qwen2.5 allow an effect in both directions. [Qwen2.5, retest 100NP](adapter-identity-100np-qwen25.json)

The primary metric answers the question of what error assigning predictions to their owners prevents. It is sensitive to the amplitude of predictions. For two people with answers `(4, 2)` and `(2, 4)`, exact predictions give a paired assignment gain of 4 and an MSE of 0. Predictions `(5, 1)` and `(1, 5)` give a gain of 8 with the same ranks and an MSE of 1. A single metric allows amplifying the advantage of assignment even when the absolute prediction worsens. The results after normalization have fewer grounds for claiming a stable improvement in predicting the profile shape. The width of the intervals leaves open the possibility of a useful signal.

## Own training variant

The conditional assignment function compares two admissible answers to a pair of items from the same scale and direction. The logit of the correct assignment equals the sum of the logits of the observed options, and the logit of the permuted assignment uses the same two options in reverse order. Any shift common to this group across options is reduced. The function is tested programmatically for invariance. This is an application of conditional estimation with fixed answers to LoRA. [Conditional paired estimation](https://doi.org/10.1177/00131644211046253) · [Code](adapter_identity_lora.py)

On the validation Twin, the conditional method yielded +0.081 [−0.065; +0.229] compared to permutation on the same conditional target, and on the validation HEXACO +0.074 [+0.002; +0.144]. Absolute MSE increased from 1.482 to 3.139 on Twin and from 1.744 to 2.546 on HEXACO. The assignment gain also cannot be directly considered an increase in useful signal under a different prediction scale. The conditional target algebraically excludes the group additive term in the training criterion, but by itself does not calibrate marginal probabilities. The method was evaluated only on validation. [Twin](adapter-identity-lora-qwen3-conditional-dev.json) · [HEXACO](adapter-identity-hexaco-qwen3-conditional-dev.json)

## Claim Boundary

The study compares rank-4 adapters within the final MLP of three models given 15–32 initial responses per person. Target items are known from other people. The conclusion applies to this training scheme and questionnaire texts. In psychometrics, it is known that response style helps predict missing responses. In simulations, violation of measurement invariance also generates a gain from detailing to individual items. Permutation in this study tests the contribution of precise assignment of responses to questions. The reason why specific assignments are predictive remains open. [Response Style Model](https://doi.org/10.1073/pnas.2412807122) · [Counterexample with Non-invariance](https://doi.org/10.31234/osf.io/9wtay_v1)

## Reproduction

In the project root `study=outputs/topic-search/fresh-fields-and-personality/article-study`, `data=work/adapter-evidence`. The first commands read archives and models only locally. Environment parameters for runs are `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4 HF_HUB_OFFLINE=1`. Environment versions: Python 3.13, PyTorch 2.13.0, Transformers 5.17.0, NumPy 2.5.1, scikit-learn 1.9.1 and SciPy 1.18.1. For 100NP, `rdata==1.1.0` and `xarray==2026.12.0` were used.

```bash
study=outputs/topic-search/fresh-fields-and-personality/article-study
data=work/adapter-evidence
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4 HF_HUB_OFFLINE=1
python3 "$study/adapter_identity_confirm.py" "$study/adapter-identity-confirmation-manifest.json" /tmp/replay-adapter-blind.json
python3 "$study/adapter_identity_ipip.py" "$data/ipip50.zip" /tmp/replay-adapter-ipip.json "$data/qwen3-0.6b" "$data/smollm2-135m"
PYTHONPATH="$data/python" python3 "$study/adapter_identity_100np.py" "$data/100np.RData" /tmp/replay-adapter-100np.json "$data/qwen3-0.6b" "$data/smollm2-135m"
python3 "$study/adapter_identity_sensitivity.py" "$data" work/twin-bfi-wave1_3.csv /tmp/replay-adapter-ipip-profile.json ipip --ipip-offset 3600
python3 "$study/adapter_identity_sensitivity.py" "$data" work/twin-bfi-wave1_3.csv /tmp/replay-adapter-qwen25-ipip-profile.json ipip --ipip-offset 3600 --model "$data/qwen2.5-1.5b"
PYTHONPATH="$data/python" python3 "$study/adapter_identity_sensitivity.py" "$data" work/twin-bfi-wave1_3.csv /tmp/replay-adapter-100np-wave2.json 100np --calibrate-pooled-wave2
PYTHONPATH="$data/python" python3 "$study/adapter_identity_in_context.py" "$data/100np.RData" "$data/qwen3-0.6b" /tmp/replay-adapter-100np-in-context.json
PYTHONPATH="$data/python" python3 "$study/adapter_identity_sensitivity.py" "$data" work/twin-bfi-wave1_3.csv /tmp/replay-adapter-100np-qwen25.json 100np --model "$data/qwen2.5-1.5b"
```

Archives for inputs are available from the authors. The confirmation manifest specifies file versions and checksums. IPIP and 100NP preserve SHA‑256 hashes of archives and weights together with the result. Aggregates do not include responses and identifiers. [HEXACO](https://doi.org/10.1371/journal.pone.0262465.s002) · [OSF, HEXACO keys](https://osf.io/wz3du/) · [IPIP](https://openpsychometrics.org/_rawdata/) · [100NP](https://doi.org/10.17605/OSF.IO/TCFGZ)
