---
title: "Text versus cohort — amendment v3.23 (S-wide for H16-G on reserve IPIP-5 and on IPIP-5)"
type: plan-amendment
created: 2026-12-09
status: post-hoc-sensitivity-rule-fixed-before-computation
version: v3.23
amends: "v3.21, v3.22"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.23

**Status.** POST-HOC sensitivity. The targets for IPIP-5 and the reserve are open; the result for H16-G (Δ100 = −0.0186) and the sign reversal on 100NP against the wide envelope (+0.0147) are known. The S-wide itself for H16-G on these two samples was not calculated prior to recording the rule. The verdict for H16-G (v3.21) does not change.

**Question.** Does the gain of Gemma-cal_N hold if the cohort envelope is min(P1, P2, P3, P4, P4-CV), as in S-wide v3.22?

**Calculation.** Predictions, calibration, subsamples (6060/6061), and bootstrap of people × subsamples (42/6062) — as in H16-G. P2, P3, and P4-CV (α of five-fold CV within subsample) — code v3.19 §2. No new model calls.

**Interpretation.** The key number is the reserve (800 people), N = 100:
- upper bound of 95 % CI < 0 → "the gain holds even against the tuned envelope";
- lower bound > 0 → "the tuned cohort is better than the hybrid";
- otherwise → "the gain against the tuned envelope is not established".

N = 50 and 200 and the IPIP-5 sample (1,600 people, on which the finding was selected) — descriptive. All numbers are reported regardless of outcome; the annotation and conclusions are aligned with the result.
