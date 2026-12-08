---
title: "Final rigor review of preprint v1.2 after external 100NP test"
date: 2026-12-06
object_base: "preprint v1.1, commit ee720b8"
external_result_commit: 07ceb6c
supersedes: 2026-12-06-final-rigor-v11.md
status: "narrow conclusions supported; strong interpretation of H16-G narrowed per registered result"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Two independent conclusions

**Value of the original question for the field — high.** The external test was not a decorative confirmation: it demonstrated both the transferability of the size-matched result and its dependence on the strength of the classical competitor. This outcome changes the author's practical advice and makes the article more useful for evaluating digital twins than a one-sided positive result.

**Evidentiary status of result v1.2 — the main negative conclusion is supported within the stated bounds; the general positive thesis about the small cohort is not supported.** On IPIP-5, no tested LLM approach outperformed ridge on 2,000 people. The calibrated Gemma twice outperformed the original P1/P4 envelope at N = 100 — on the IPIP-5 reserve and on 100NP. However, the preregistered mandatory S-wide on 100NP reversed the point estimate sign: advantage over P1/P2/P3/P4/P4-CV was not established. Therefore, the strong phrase "LLM prior is better than classical models with a cohort of 100" must be replaced with the narrow one: "it is better than the original weak envelope, but gain against a tuned/wide model is not proven." The manuscript now formulates the result accordingly.

# Verification of new evidence

| Statement | Evidence and independent denominator | Alternative explanation and solution |
|---|---|---|
| H16-G transfers to another instrument | 100NP, **245 test people**, 188 training people; one primary N = 100; Δ = **−0.0338181 [−0.0487499; −0.0100271]** vs min(P1,P4) | Yes, but only against the original envelope. This does not prove an advantage over the best classical competitor |
| Gain does not depend on under-regularized P4 | S-wide₁₀₀ on the same people and X-cal: Δ = **+0.0146953 [−0.0002568; +0.0309411]**; mean = +0.0158423 [+0.0005107; +0.0314943] | Hypothesis not confirmed. Point estimate sign reversed; wide envelope includes P2, P3 and P4-CV, so the effect cannot be attributed solely to α selection |
| Gemma alone is better than the cohort | MSE Gemma 1.2051; P1(full188) 0.9825; P4(full188) 0.9253; Δ to P4 **+0.2798 [+0.2345; +0.3273]** | Refuted also on 100NP. Positive effect applies only to the calibrated hybrid and the original envelope |
| Result not created by omissions/duplicates | 3,071/3,071 responses, **100 % valid**, 188/188 and 245/245 complete people; fallback = 0; exact train/test duplicates of T1 and histories = 0 | These technical alternatives are closed. Pretraining on a public corpus remains an untestable limitation |

The unit of independence is the person, not 2,450 responses, two histories, or 200 subsamples. The H16 interval includes bootstrapping of people and subsamples. Calibration and cohort use independent subsamples of equal N; the article no longer calls them "the same 100 people".

# Reproduction and protocol integrity

- v3.22 committed before new calls (`7f66a09`); model, prompt, N and S-wide were not selected after 100NP results.
- Manifest of predictions and code committed before analysis (`9aa9632`); main analysis performed once, aggregates saved (`07ceb6c`).
- Verification recalculation from the same registered arrays gave primary = −0.03381814876926725, S-wide = +0.01469531717112571; **maxabs discrepancy across primary, S-wide and secondary = 0**. This is a computation check, not another independent replication.
- Synthetic checks cover all 3,071 keys, technical gate, fallback, direct curve recalculation, and exact reduction of S-wide to the original `h16_delta` at P1/P4.

# Main defect and what changed it

The main defect of v1.1 was the possibility to explain H16-G by a weak P4. The external S-wide test was precisely a distinguishing observation: if the gain had been preserved, the objection would have weakened; if it had disappeared, the strong conclusion should have been narrowed. The observation yielded the second outcome. The objection is not "removed"—it **confirmed the necessity of a limitation**, and this limitation is now the result of the paper.

Additional experiments are not needed for an honest preprint of the current narrow claim. They are needed only for new assertions: external transfer of other LLM approaches, advantage over a pre-selected tuned model, or universal crossover N. Insufficient precision of S-wide is not called evidence of absence of effect; the positive mean-over-subsamples interval is reported separately and does not replace the primary verdict.

# Conclusion for the manuscript and external communication

The abstract, contributions, §5.10/Table 19, and discussion report both outcomes without changing rules. Editorial corrections in v1.2 also eliminate the incorrect statement about all models having access to the cohort and the Russian captions of the main figures. After rebuilding the PDF and routine checks, the version is suitable as a preprint with narrow conclusions; this is not a verdict on journal acceptance.

**One honest sentence for the abstract:** "On the IPIP-5 reserve and on 100NP, the calibrated Gemma at N = 100 outperformed the original item-mean/ridge envelope, but on 100NP the gain was not preserved against a pre-specified tuned and extended envelope; no general advantage of the LLM prior over classical models was established."
