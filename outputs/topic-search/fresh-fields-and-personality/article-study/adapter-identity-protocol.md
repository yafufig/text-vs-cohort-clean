<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# What does a personal LoRA preserve when the topic and response format change?

## Concept v1.3

Imagine two people whose response frequencies on four scales match for ratings 1–5, including items formulated both directly and inversely. They differ in **which specific questions** received these ratings. On a fifth scale, the same personal model may produce different predictions for these people. We check whether they can be correctly assigned to specific authors and whether the advantage remains if the "question–answer" link in the original history is broken, while preserving the distributions by scale and item direction.

**Hypothesis.** A personal LoRA uses the link between a specific answer and the question text to predict differences between people on new questions after accounting for the person's overall response level to them. This gain should exceed the result of training on the same answers shuffled among questions of the same domain and sign, and should manifest from two non-overlapping histories.

**Alternative.** The adapter requires only general ratings by topic and the habit of using the scale. In this case, it may outperform the general model on hidden items and even correctly distinguish some users when substituted with a random person. Comparison with shuffling within the group would in this case leave a comparable gain.

The unit of generalization is a person; for the matching metric, it is a pair of people without reusing members of the pair. The target outcome is the actual responses in the questionnaire. The block with repeated tasks assesses transfer to another task type and a separate session. The conclusion is limited to the measured forms and tasks.

## Nearest predecessors

| Work | What is already known | What we test here |
|---|---|---|
| [OPPU](https://arxiv.org/abs/2402.04401) | Separate PEFT per person with competitors that receive history in the prompt or via search. | OPPU is included in the control. Input responses undergo pairwise permutation while preserving frequencies within scales. |
| [Meta-LoRA, Appendix E](https://arxiv.org/html/2608.12389#A5) | Uses two user histories to align preferences and tests transfer to new topics. | We do not claim novelty for two histories. Permutation changes the correspondence of responses to specific items while preserving the composition of responses. We measure the accuracy of assigning questionnaire predictions to the same pair of people. |
| [WASP, A.2](https://arxiv.org/html/2611.30134#A1.SS2) | Maintains a task-finetuned base and matches the correct history with shuffled foreign history. | We add comparison with a foreign person similar by available scales, and separately disrupt the link between response and question within the same person. |
| [GEMS, §5.4 and code](https://aclanthology.org/2026.acl-long.2157/) | Compared graph, few-shot, and SFT on Twin, including entirely new questions. | Graph is a competitor for questions that are hidden from all training participants. Ridge on the same items is suitable for the mode where items are available on other people. |
| [Item-Mean Surrogates](https://arxiv.org/html/2608.29455v2) | Decomposed stability into a per-person mean signal and a "person × question" effect. Permutation of predictions between people explains the identification problem. | We test two input interventions in the adapter: owner substitution and shuffling of the pairing of responses to questions with the same histograms. |
| [Deng, Ye and Candogan, §§4–5](https://arxiv.org/html/2608.20344v2) | On the same Twin purchase block, extracted from questionnaires general spending restraint and attitude toward differing brands. Tested textual representation on 30 new people and 20 new products in both waves. | The difference between general propensity to buy and choice of a specific product is already discussed and modeled. Here we test which of these components transfers the content of personal weights while preserving response frequencies to the original questions. |
| [Stability of response style in psychometrics](https://pmc.ncbi.nlm.nih.gov/articles/PMC8850762/) | Extreme, central, and acquiescent responses can be relatively stable across scales. | We include them as a specific alternative explanation for the LoRA result. |

Requests regarding personal adapters, alignment of multiple histories, owner substitution, and control of psychometric styles were tested. No exact published comparison of two interventions together with independent histories was found in the reviewed works. Publication rate — to determine which type of individual information enters the weights and to identify conditions under which the gain from personalization survives control by item scale and direction.

## What the cheap pilot showed

Splitting by people. Two histories contain E+A and N+O, target scale C. For each corpus, regressions were trained anew. From two histograms of available responses, non-overlapping pairs are constructed without access to C responses. We calculate how much lower the mean squared error is when correctly assigning two predictions to their owners. For a fixed question, this gain equals `(p_u - p_v)(y_u - y_v)`. Average item difficulty decreases. A positive number indicates improvement compared to cross-assignment.

| On validation | Twin, 104 pairs | Brockbank 2025, 19 pairs |
|---|---:|---:|
| Ridge on original "item — response" pairings | 0.445 | 0.490 |
| Ridge on means within each item scale and direction | 0.317 | 0.336 |
| Ridge after shuffling responses within item scale and direction | 0.320 | 0.373 |
| Gain of original pairings over shuffling | 0.126 [0.073, 0.177] | 0.117 [0.036, 0.214] |
| Gain over regression on full histograms of scales and directions | 0.150 [0.091, 0.212] | 0.111 [−0.005, 0.230] |

95% intervals were obtained by paired bootstrap, conditional on trained models and matching. On the second corpus, almost the entire gain of original pairings over shuffling came from the E+A history. Both corpora use BFI, so the similarity of results concerns one questionnaire. The gain from the "question — response" link is visible on Twin. The estimate for Brockbank under relatively strong control is uncertain. Validation shows the presence of a discriminating signal and the strength of a simple method. It does not yet measure LoRA.

**Additional check in a different format.** The same two BFI stories were used to predict 40 purchase responses in the fourth wave. Purchase responses were excluded from personal inputs. On 104 Twin pairs, original pairings yielded an assignment gain of 0.00446, permuted pairings 0.00138. The difference is 0.00308 [0.00122, 0.00520] in units of binary response MSE. Relative to the model based on full histograms, the difference is 0.00310 [0.00101, 0.00539]. In this calculation, price was not isolated as an input. The outcome is purchasing choice under randomized conditions, averaged over displayed prices. To analyze sensitivity to price, we check the pairing of displayed conditions with responses and compare predictions on the same stimulus or explicitly model price. Twin repeats the price of each item within a person across waves. [Data description](https://arxiv.org/html/2505.17479#S2) · [Question scheme and CSV](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500/blob/main/question_catalog_and_human_response_csv/question_catalog_README.md)

**When removing the general response level**, we subtract the mean across target questions separately for each person and separately from their predictions. This operation is performed only during metric calculation. After this, the advantage of genuine pairings over shuffling is 0.02784 [0.01508, 0.04127] on Twin BFI, 0.02851 [−0.00154, 0.06566] on Brockbank BFI, and 0.00034 [−0.00047, 0.00117] on Wave 4 purchases. For purchases, the observed transfer substantially depends on the general response level. Pilot precision is insufficient to assert a zero effect on specific purchases.

**Check with a language model.** From Qwen3.5‑4B, we extracted representations of the last tokens for 44 public questions. For each person, we fitted a separate linear head based on one of the two stories. The transformer was frozen. The gain of original pairings over shuffling before removing the general level is 0.03391 [0.00044, 0.06573] on Twin and 0.02931 [−0.06084, 0.11400] on Brockbank. On Twin, the result for the second story is close to zero. Regression using training people and their responses to target items remains a stronger control. A confirmatory experiment with full personal LoRA is needed to assess the transfer effect in model weights. [Code](adapter_identity_qwen_probe.py) · [Aggregates](adapter-identity-qwen-probe.json)

**Difference calibration.** A linear analog of the proposed method was tested. The difference weight was selected using five folds on the training set. On Twin, performance deteriorated by 0.024 [−0.056, +0.006]; on Brockbank, by 0.054 [−0.145, +0.042]. Pointwise prediction error increased in both corpora. Therefore, the amendment based on the difference of logits remains a secondary ablation. The central contribution is verifying which part of the personal effect requires specific "question–answer" pairings.

[Code](adapter_identity_audit.py) · [Aggregates](adapter-identity-audit.json) · [Twin sources](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500) · [Brockbank archive](https://github.com/erik-brockbank/deep_conversations_cogsci2025/tree/83436710c509e9d226cbafc9b9a7a50461b18e6c)

## Experiment with LLM

1. Train the general model only on training people, including the general ability to read answer options. Partition held-out participants into pairs based on available answers. In the main mode, held-out items are permitted for other people. In a separate mode, an entire family of questions is excluded from both the held-out set and the general training. Histories A and B for one person contain non-overlapping sources of equal size.
2. For each person and history, prepare genuine and permuted "question–answer" pairs. Permutation preserves the frequencies of each value within a person, as well as the scale and sign of the item. A frozen LLM with the history in the prompt and a standard LoRA receive the same sets. An additional control preserves the number of adapters and optimization steps by substituting independent subsamples of genuine answers. We evaluate MSE based on the expectation derived from answer option probabilities. The order of option codes is repeated with the permutation.
3. The secondary ablation uses a separately trained prediction based on histograms and an amendment from the difference of logits between two adapters. For each option, `logit = logit(histogram model) + λ · (logit(own LoRA) − mean logit(permuted LoRA))`. Probabilities are obtained via softmax over admissible options. `λ` is selected on the training/dev sets before viewing the test set and applied uniformly to all people. Controls include standard LoRA, histograms, simple ridge, a general adapter on the same data, prediction based on history in the prompt, and computation-equivalent averaging of standard LoRAs. An external graph-based competitor is required in the mode where questions are excluded for all people.
4. Primary effect — the difference in gain from correct assignment between genuine and shuffled pairings after removing the common level of target responses. We additionally show the result before centering. For a claim of stability, we require the direction to be consistent in both histories and publish each of them. We evaluate the method separately based on the improvement of personal forecasts over the strongest recorded competitor. We calculate paired intervals by people for absolute error and by non-overlapping pairs for the assignment effect. We fix thresholds on dev before accessing sealed responses. The working criterion for the main effect is 10% of the comparable paired gain of the best available ordinary forecaster on dev. We also publish sensitivity to 5% and 20% and the effect itself in MSE units.
5. In the external BFI corpus, we label its own train and blind. For Wave 4, we separately check transfer to repeated behavioral tasks. We exclude both waves of each target question from the personal history. For pairs, we use one presentation condition or reduce the comparison to the same stimulus. In the pricing task, we align the product and the price shown to the participant. Repeated BFI questionnaires from Wave 4 are not followed. [Twin Design, methods](https://arxiv.org/html/2505.17479#S2)

**Confirmation precision.** With 195 sealed participants, up to 97 non-overlapping pairs can be assembled. Based on the width of the pilot interval for centered gain over shuffling, the reference for the minimally detectable difference with a two-sided 95% CI and 80% power is about 0.019 MSE for BFI and about 0.0012 for purchases. These are estimates for a fixed ridge, not for LoRA models not yet trained. We recalculate the required repetition size based on the paired rows of the selected model. If strict matching reduces the number of pairs, we report the change in precision and the generalization bounds.

**What will cause rejection of the hypothesis.** If a narrow interval excludes a practically noticeable advantage of genuine pairings over the strong preserved contribution of histograms, we conclude that in this mode the personal effect does not require access to exact pairings. If an advantage is visible only in one source, we limit the conclusion to that history. A wide interval indicates uncertainty. If a new amendment loses to strict controls, the central result on the signal source retains independent value upon confirmation on LLM.

General SFT can be performed in Adaption with exact fixation of the weight version and recipe. The personal step on 17–18 responses is performed locally. AutoScientist requires a minimum of 1,000 effective rows per SFT, therefore artificially bringing an individual's history to the threshold would change the investigated mode. [AutoScientist Limits](https://docs.adaptionlabs.ai/autoscientist/supported-models/#row-count)

## Review of Prospective Design

- **Topic search.** The initial idea of a separate adapter and transfer between topics received a negative verdict on novelty. Version v1.1 tests a specific distinguishing effect that is measured neither by traditional accuracy nor by the "own vs. random" difference. A substantive example is provided.
- **Field check.** We account for personal OPPU weights, two Meta-LoRA histories, WASP owner substitution, testing of the new GEMS topic, and individual fidelity of Item-Mean Surrogates. The conclusion is limited to the tested combination of interventions. Historical OCR remains a separate alternative; in the existing protocol (`newspaper-reprints-protocol.md`, in git history), its advantage has so far been shown on one manually verified family of newspapers, while recent work confirms the availability of large archives with VLM transcription. [NCSE](https://doi.org/10.1093/llc/fqaf151)
- **Premortem.** The main risk is an algebraic gain from scale alignment rather than substantive personalization. Controls fix the available history, distributions, and item direction. Differences between corpora and the number of suitable independent pairs are explicitly stated. For the second corpus, accuracy is limited.
- **Empirical rigor.** Pilots in two separately collected corpora and an additional source of another format confirm the feasibility of comparison. Removing the general level changes the practical conclusion on purchases. Calibration is excluded from the main claim due to a negative pilot. Version v1.3 is suitable as a hypothesis and an audit plan. The provenness of the conclusion on personal LoRA remains open.

From the project root:

```bash
study=outputs/topic-search/fresh-fields-and-personality/article-study
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 "$study/adapter_identity_audit.py" \
  work/twin-bfi-wave1_3.csv /tmp/adapter-identity-audit.json \
  --brockbank-archive work/adapter-evidence/brockbank-pinned.zip \
  --wave4 work/twin-2k-research-wave4.csv
```

For separate verification on Qwen, a local C++ reader from the instructions of the previous pilot (`llm-review.md`, in git history) is used.

```bash
python3 "$study/adapter_identity_qwen_probe.py" work/twin-bfi-wave1_3.csv \
  work/adapter-evidence/brockbank-pinned.zip /tmp/adapter-identity-qwen.json \
  --model work/qwen/Qwen3.5-4B-Q4_K_M.gguf \
  --reader work/models/bfi-llm-last-hidden
```
