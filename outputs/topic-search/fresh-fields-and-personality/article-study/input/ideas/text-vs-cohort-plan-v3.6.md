---
title: "Text vs. Cohort — Amendment v3.6 (H4 cohort curve; T1 cross-fit; completeness of the prediction manifesto)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.6
amends: "[[text-vs-cohort-plan-v3]] (H4, §3, tasks 7–8, 15), [[text-vs-cohort-plan-v3.4]] (§2.3, §5)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.6

**When.** 2026-12-05, before the IPIP-5 prediction manifesto and before unsealing the targets. Basis — review of task 7 (FAIL: lack of H3 placebo gates, control of leakage into training, cohort curve; T1-train not by cross-fit; no closed list of X). No IPIP-5 results are visible; for IPIP-4, no new numbers were examined for these decisions.

## 1. Cohort curve (H4) — resolution of contradiction

Plan v2 task 8 — "20 subsamples, seed 6060"; H4 v2/v3 — "p10–p90 over 200 subsamples". **200 subsamples** apply for each N of the grid {1, 2, 5, 10, 20, 50, 100, 200, 500, 1,000, 2,000} (for N = 2,000 — one, full cohort), seed `default_rng(6060)`; subsamples — without replacement from 2,000 training people of IPIP-4. On each, P1 and P4 are trained (α = 30; for N < 21 — only P1, as in v3 H4: P4 is not trained and the envelope = P1); predictions on 1,600 test people of IPIP-5 (only real) are saved until unsealing (`work/ipip5/curve-*.npz`). The same for IPIP-4 (verification). The envelope and N* are calculated after unsealing by frozen code.

## 2. T1: k for C̃ — by cross-fit

As required by v3 §3: T1 training predictions — 5-fold cross-fit (`KFold(5, shuffle, 0)`; global LoRA on marginals 4/5 of training, personal ones — unchanged). The "direct" prediction is saved and reported alongside.

## 3. What else is added before the manifesto (clarification of v3.4)

- Placebo gates H3 (v3.4 §2.3): ridge α = 100 and α = 1,000 (real, 4 perm, train crossfit5).
- Control of leakage into training (v3.4 §5) for local X, learning only by cohort: PS, P2, P3, P4, P5, P6, P7, T0, P4-CV, PS+P4, V-M1, V-M1 v1.1 (descriptive), ridge path (descriptive): 100 permutations of training targets (seeds 6041…6140; targets are permuted within the training matrix before fitting), real and 4 perm predictions on IPIP-5; self-check on IPIP-4.

## 4. Prediction manifesto: closed list

`ipip5-predictions-manifest.json` contains a **closed list** of all X of the plan (v3–v3.6) with the status of each: "present, sha256" or "not tested (reason), decision in the log from <date>". Task 15 refuses to work if the list contains an X without one of the two statuses. Before committing the manifest, the following are recorded in advance: the T5 9B → 4B replacement rule (v3.2 §2), rule 800 (v3.3), and the list of calculations that Task 15 performs after unsealing with frozen code (SD by bootstrap of training people for S1p, LOO calibration S1c, rotation of targets is impossible by construction — histories contain C).
