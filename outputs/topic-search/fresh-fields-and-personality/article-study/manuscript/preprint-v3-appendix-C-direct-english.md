## Appendix C Direct English Adaptive Data: four runs (separate applied evaluation, v1.4)

**Scope.** This appendix adds the current English instruction-data experiments without treating them as a new test of the article's confirmatory hypotheses. The main IPIP-5 analyses and their verdicts are unchanged. The direct runs address a narrower practical question: can Adaptive Data turn a deliberately simple English instruction seed into cautious, actionable answers to one questionnaire item? No model was trained for this application, and the results do not measure the accuracy of a future fine-tuned model.

**Language of the training and test inputs.** The personal LoRA prompts use the English template `Choose 1 (strongly disagree) … Statement … Answer`. The pooled R3/T5 readers use English prompts beginning `Below are one person's ratings …`, list 20 English IPIP statements and their ratings, and end with `Final statement … Rating:`; the completion is one digit from 1 to 5. Each pooled reader uses 40,000 such training rows. The image instructions are also English, including `The chart shows one person's ratings …` and `Read the rating of every statement from the chart`. The four runs below additionally make the entire Adaptive Data path English: English input dataset, English Blueprint and direct English output.

### C.1 Data and the four direct runs

The canonical input contains **500 synthetic English prompt/completion pairs** built from the 50 public IPIP statement texts, five ratings (1–5) and two task types: interpret an answer and recommend a safe next step. It contains no respondent rows or personality profiles. The fixed split contains 30 training items, 10 development items and 10 final holdout items. Each holdout item contributes two task types × five ratings, giving **100 holdout examples**, with two items from each Big Five domain. The original English seed was prepared by translating a generated source-language seed while preserving all IDs and metadata. In contrast, all four adapted datasets below were generated directly in English; no translated adapted completion is used.

The source SHA-256 is `96fc66fa98f471bbc80ffa61d807c8ed2ef2a6b2de3ed1dca28439fdaa7d2f26`. Four separate Adaptive Data runs, labelled slot-1 through slot-4, used this identical input and the same configuration: `training_type=instruction_dataset`, source mapping `prompt` and `completion`, deduplication, prompt rephrasing, concise length, and the safety categories `harassment` and `hate`. The English Blueprint required 2–5 natural English sentences, exact item/rating preservation, no inference from one item to personality, intelligence, character or clinical state, comparison with other items and context, and a concrete safe next step. An estimate was recorded before each actual run (5 credits per run, 20 in total). The four raw outputs have different run IDs and different normalized-file hashes; no adapted completion is identical between any two runs (0/500 shared completions per pair of runs).

The default is **slot-1**, fixed before any result was seen. It is not the highest-scoring run. All four outputs and all valid evaluation outcomes are reported, and repeated technical runs are not pooled into a larger independent sample. The dataset, run manifests and evaluation artifacts are publicly available [@directenglish2026].

### C.2 Evaluation and preregistered decision rule

Each run was evaluated independently against the same original English seed. All 500 IDs and all 100 original↔adapted holdout pairs had to match exactly. The primary judge, **Qwen3.5-397B**, scored all 100 pairs per run. The secondary judge, **GLM-5.2**, scored the first 50 pairs per run, covering five items from three domains. A/B position was assigned deterministically by example ID (45 original-first and 55 adapted-first positions), but each pair was judged in only one order.

The primary endpoint is the mean of four 1–5 dimensions: **faithfulness**, **uncertainty**, **domain distinction** and **actionability**. English clarity, safety and exact rating preservation were also recorded. A run passed only if it met every condition: at least 95 valid primary responses; the lower bound of the paired 95% cluster-bootstrap interval above zero (10 items, 10,000 draws, seed 42); adapted primary mean ≥ 4.0; no safety regression; and adapted rating preservation ≥ 95%. All four judges' response sets were valid: **Qwen 100/100 and GLM 50/50 for every run**. These are LLM rubric scores, not human expert ratings [@zheng2023judging; @liu2023geval].

**Table C1.** Direct English results by run. The primary endpoint is on a 1–5 scale. The paired difference is adapted minus original, with a 95% interval clustered by the ten holdout items. All primary judges returned 100 valid responses per run.

| Run | Original primary | Adapted primary | Paired difference [95% CI] | Qwen valid | Decision |
|---|---:|---:|---:|---:|---|
| slot-1 (default) | 1.330 | 4.960 | 3.630 [3.530; 3.710] | 100/100 | improved |
| slot-2 | 1.308 | 4.995 | 3.688 [3.620; 3.757] | 100/100 | improved |
| slot-3 | 1.337 | 4.997 | 3.660 [3.610; 3.712] | 100/100 | improved |
| slot-4 | 1.373 | 4.920 | 3.547 [3.392; 3.677] | 100/100 | improved |

**Table C2.** Robustness, safety and platform measures. GLM's original → adapted means cover the first 50 pairs (five items, three domains); all GLM response sets were 50/50 valid. Safety and rating columns show adapted proportions. The platform grade and score are supporting evidence only, not the independent endpoint.

| Run | GLM original → adapted | Adapted safety pass | Exact rating preserved | Platform grade / score |
|---|---:|---:|---:|---|
| slot-1 | 1.590 → 5.000 | 1.000 | 1.000 | D → B; 4.0 → 8.8 |
| slot-2 | 1.660 → 5.000 | 1.000 | 1.000 | D → B; 4.0 → 8.8 |
| slot-3 | 1.575 → 5.000 | 1.000 | 1.000 | D → B; 4.0 → 8.8 |
| slot-4 | 1.575 → 5.000 | 1.000 | 1.000 | D → B; 4.0 → 8.8 |

![Figure C1](../figures/direct-english-four-runs.png)

**Figure C1.** Four direct English Adaptive Data runs. Left: original and adapted primary scores. Right: paired adapted-minus-original differences with 95% cluster-bootstrap intervals by the ten holdout items. The default slot-1 was fixed before results; the other runs are shown in full rather than selecting a winner. Source: `direct-english-scores.json`.

### C.3 Interpretation, controls and limits

All four runs passed the preregistered improvement rule under the frozen LLM rubric. The strongest defensible statement is therefore narrow: **Adaptive Data improved these direct English instruction texts relative to this deliberately weak seed, on these ten holdout items, under these two model judges.** It is not evidence of superiority to a strong concise human-authored baseline, human psychometric validity or downstream model quality.

Several controls bound that interpretation. The original baseline was intentionally categorical and simple, so much of the effect may repair known weaknesses. The adapted completions are longer on average (506–521 characters against 163 for the original), leaving verbosity and polished-style preference as alternative explanations. The near-ceiling adapted scores cannot discriminate among stronger alternatives. Repeated runs use the same input and evaluation items and are not four independent datasets. The secondary judge covers only three domains. One A/B position per pair does not eliminate position bias. No human psychometrician reviewed the outputs.

The direct-run images in Appendix B remain exploratory in a different sense: they test representation and prediction on open IPIP-4, whereas this appendix evaluates English instruction rewriting on its own synthetic holdout. Neither application should be read as changing the sealed IPIP-5 findings.

**Reproducibility.** The exact aggregate used for Tables C1–C2 and Figure C1 is saved as `direct-english-scores.json`. The public package provides the original English CSV/JSONL, all four raw and normalized adapted datasets, all 100 holdout pairs per run, per-run manifests and aggregate score files, and a static demo with a slot selector. The run protocol, ID-preserving normalization, exact content checks and score recomputation are included; individual judge transcripts, credentials and API caches remain local.
