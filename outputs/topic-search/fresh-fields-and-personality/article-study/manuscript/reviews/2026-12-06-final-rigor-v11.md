---
title: "Final rigor review of preprint v1.1"
date: 2026-12-06
object_commit: ee720b8
object_pdf: manuscript/build/preprint-v3-draft.pdf (53 pages)
purpose: "readiness of a specific version for preprint; verification of the central conclusion and the positive finding H16-G"
status: "narrow conclusions supported; external test v3.22 registered, its result is not included in this review"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Two independent conclusions

**Value of the initial question for the field — high under a narrow methodological reading.** The question does not reduce to another model ranking: "how many real responding people does LLM knowledge replace, and when does a small cohort become stronger?" Equal input, cohort regression, decomposition of error into level and deviations, as well as pairing permutation compel a reconsideration of digital twin evaluation practices. The result itself that "LLM is weaker than a simple statistical competitor" is not new: this is shown by Ahn et al. and Holtdirk et al. Independent value here is provided by the registered equal-input test, expression of error in cohort size, and a separately tested hypothesis about the utility of a calibrated prior at N = 100.

**Provenness of result v1.1 — supported within narrow bounds, not as a general law about LLMs.** On the specific IPIP‑50 task, all declared LLM approaches are inferior to ridge on 2,000 people by pointwise MSE; the conclusion about the value of prompted models in 10–20 people is based on four specific host models and one prompt. The positive result H16‑G was independently replicated on 800 new people from the reserve, but the model and N were chosen after inspecting IPIP‑5, and the primary envelope contains only P1 and under-regularized P4. Therefore, the superiority of one calibrated Gemma forecast over the **original** envelope is proven, not a universal advantage of an LLM prior over tuned cohort models.

# Object and central claim

The author's central phrase: **"On this task, a language model does not replace surveyed people."** The population consists of OpenPsychometrics IPIP‑FFM records after filters and fixed lotteries; the independent unit of MSE is a person. For each person, two histories of 20 responses and 10 target items C are averaged within the person. Predictions X and cohort models are compared; for H16‑G, Gemma calibration and cohort competitors use independent random subsamples of identical N, not an identical composition of people. Generalization beyond IPIP‑50, a single target, the selected models, and prompts is not proven.

The strongest defensible claim: **on the sealed IPIP‑5, no registered LLM approach outperformed ridge on the same input and training cohort, while prompted models without a cohort are comparable in MSE to a cohort of only 10–20 people.** A stronger practical claim about the gain from Gemma at N = 100 requires a caveat regarding the initial envelope and a subsequent external test.

# Mapping claims to evidence

| Statement | Our evidence and denominator | Check against published analog | Alternative explanation | Consequence |
|---|---|---|---|---|
| No LLM approach is more accurate than ridge on 2,000 | IPIP-5, **1,600 people**, not 16,000 independent responses; H1: Δ from +0.058 to +0.576; H11a/H12a also show no gain; P4-CV specified as a separate qualifier | Ahn et al., Table 1–2 and §2.1: four public datasets; item mean higher than LLM in all four; they use different input and metrics | One instrument/goal; α = 30 not optimal; GEMS/MIRT/TabPFN not run | Conclusion about tested approaches supported; overall ranking of all possible methods not established |
| Prompted models cost 10–20 people | Four R5, 1,600 people; H4 via curve from 200 cohort subsamples; this is N*₀, not the number of rows in the prompt and not N_eq | Holtdirk et al., §3–4: 84 ICL configurations, six open-weight LLM, four surveys and several skipping mechanisms; best ICL at most competitive with MICE/TabPFN | Value depends on envelope and N grid; another prompt may shift the level | Useful local measure, not an invariant model characteristic |
| H16-G: Gemma-cal₁₀₀ better than cohort | Reserve **800 people**, one primary N = 100; Δ = −0.0186419 [−0.0318898; −0.0039186]; 200 calibration and cohort subsamples; people × subsample in bootstrap | Holtdirk et al. show importance of strong MICE/TabPFN and sensitivity to topics, but do not test this hybrid; Ahn et al. provide no similar positive test | Gain may disappear against P4-CV/P2/P3; calibration, not knowledge of texts, may produce the entire effect | Narrow positive result confirmed on new people; strong interpretation tested S-wide in v3.22 |
| About half of pairing is linked to item texts | Open IPIP-4 and IPIP-5, **400 people** each; R = 0.545 and 0.560, both registered verdicts "not distinguished" | No direct analog of relabeling in Ahn/Holtdirk; their controls eliminate other alternatives | One 2B model, one text permutation, wide confidence interval | Cautious point interpretation correct; cannot assert precisely measured 50% share |
| Size increase improves level, but not pairing | Four hosted models from different families; 1,600 people per behavioral point; H17 acknowledged a priori as descriptive | PRH in Huh et al. relies on other representations and benchmarks; this is not independent confirmation of our behavioral implication | Mixing of families and only four points; p of permutations cannot be below 0.083 | Description only, not a test of PRH or LeCun's position |

# Check of primary analogs

- **Ahn, Mao, Lee, Item‑Mean Surrogates, arXiv:2608.29455v2.** In [the full text, Table 1 and §2.1–2.2](https://arxiv.org/html/2608.29455v2) four datasets perform different checks: Megastudy/Twin for comparisons of people and models, SocSci210 and ANES for transfer to other subject areas. In Twin, repeated measurement separates stable signal (61.2 % of deviations) from noise; person‑by‑item signal is approximately 8.5 times larger than person signal; previous responses recover 58 % of stable person‑by‑item signal versus approximately 10 % for LLM. Permutation of predictions between people eliminates the explanation "the model is only guessing the distribution". This supports our demanding baseline requirement but does not prove our equal‑input ΔMSE.
- **Holtdirk et al., Imputation of Public Opinion Data with LLMs, arXiv:2606.09351v2.** In [the full text, methods and main comparison](https://arxiv.org/html/2606.09351v2) more than five million imputed responses, four surveys, different missingness mechanisms, 84 ICL configurations and six models. MICE PMM and TabPFN check not only error but also coverage; the best ICL is at most competitive with them, costs 2–3 orders of magnitude more computation and depends on the topic. Independent units of variation are survey, question, missingness mechanism and configuration, not the number of imputed cells. This strengthens our requirement for statistical competitors, but the multiple imputation metric does not replace individual MSE.

# Reproduction of the most dangerous number

`prepare('reserve')`, `gemma_x` and `analyze` from `h16g_reserve.py` were re‑executed on saved predictions and targets after unsealing. Obtained Δ₁₀₀ = **−0.01864185839297261**, 95 % CI **[−0.031889839459311294; −0.003918646105985032]**, verdict "confirmed". Across all grid values and both interval boundaries, the maximum absolute discrepancy with `h16g-reserve.json` equals **0**. This confirms the computation but does not eliminate the choice of model/N after IPIP‑5.

An additional post-hoc audit after the main run found **0** people under S‑dup(a) and **0** under S‑dup(b) between 800 reserve people and IPIP‑1…4 (`h16g-reserve-duplicates-posthoc.json`). The primary analysis remained unchanged.

# Main defect and discriminating test

**Main defect of the strong positive interpretation:** H16‑G may measure the benefit of calibration relative to a weak P4, rather than the added value of the linguistic prior. Before v3.22, the new instrument lacked a mandatory comparison with P4‑CV and a broader envelope.

The best cheap distinguishing test is already recorded in `text-vs-cohort-plan-v3.22.md` prior to Gemma calls: a different tool and retest with 100NP, 188 training people and 245 test people, with a single primary N = 100. If the upper bound Δ₁₀₀ < 0, the original transfer is confirmed; if the lower bound > 0, it is refuted. The mandatory S‑wide₁₀₀ adds P2, P3 and P4‑CV, selected by five-fold CV within each cohort subsample. If the primary test is positive but S‑wide is not, the main objection remains: the conclusion is limited to the original P1/P4‑envelope. If both intervals are below zero, the objection regarding a weak competitor is substantially weakened.

# Significant correctable gaps and editorial defects

- External transfer and wide envelope — a significant gap; it is not replaced by a repeated precise recalculation.
- Abstract v1.1 incorrectly generalized access to the cohort: some approaches specifically worked without it. The wording is corrected; access is now described as a range from none to full training.
- Two main figures had Russian captions with English text. They were redrawn from the same JSON in English; numerical results did not change.
- "About half" for relabel should always be accompanied by the verdict "not distinguished" and a denominator of 400 people.
- Other caveats — one tool, one target domain, four mixed scale points, and a public archive — are significant and are not removed by editorial amendment.

**Conclusion:** as a preprint, the work supports a narrow negative result and methodological control. The positive result H16‑G has been computationally reproduced and independently verified on the reserve, but its strong interpretation must await an external S‑wide test. Until this result, an honest phrase for the abstract is: **"On one IPIP‑50 task, the tested LLMs did not outperform ridge on 2,000 people; one hybrid Gemma model selected after data inspection yielded a small gain over the original P1/P4‑envelope on a separate 800 people, while transfer against stronger competitors is being tested separately."**
