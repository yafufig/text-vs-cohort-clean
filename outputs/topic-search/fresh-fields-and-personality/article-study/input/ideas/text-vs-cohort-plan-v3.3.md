---
title: "Text vs. Cohort — Amendment v3.3 (Call Volumes under API Limit)"
type: plan-amendment
created: 2026-12-04
status: pre-registered
version: v3.3
amends: "[[text-vs-cohort-plan-v3]], v3.1, v3.2"
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.3: Volumes under Measured Adaption Limit

**Basis.** 2026-12-04 measured: about 25 requests per minute per organization, across all models combined. There are three keys, meaning approximately 75 requests per minute. The planned volumes for v3 and v3.2 (about 300,000 calls) would take more than three days.

Volumes are fixed **before** launching any test blocks and IPIP-5. Thresholds and hypotheses do not change. Calls proceed in the priority order specified below.

| Priority | Block | People | Status |
|---|---|---|---|
| 1 | R5 (4 models), training IPIP-4: real, 4 perm, none; repeat real for 0–99 | **0–399** instead of 0–1,999 | parameters R5-mc/cal/stack, k for C̃, technical gate |
| 2 | R5-icl (4 models), training IPIP-4 | 0–199 | parameters stack and k |
| 3 | **R5 (4 models), IPIP-5** | **0–1,599** (all) | confirmed |
| 4 | **R5-icl (4 models), IPIP-5** | **0–799** (rule 800) | confirmed H12 |
| 5 | R5 (4 models), test IPIP-4 | 0–799 | exploration |
| 6 | R5-icl (4 models), test IPIP-4 | 0–399 | exploration |
| 7 | 3 secondary models: training 0–199, IPIP-5 0–799, test IPIP-4 0–399 | — | secondary |
| 8 | Robustness (qwen3.5-397b, glm-5.2): point — test 0–399; t1 — test 0–199 | — | secondary |

- If by task 15 block 3 or 4 is not completed, the first 800 (400 pairs) are primary according to stopping rule v2. The decision is recorded before reading responses.
- R5-stack and R5-cal are evaluated on 400 training people: 5-fold cross-fit, two parameters per item.
