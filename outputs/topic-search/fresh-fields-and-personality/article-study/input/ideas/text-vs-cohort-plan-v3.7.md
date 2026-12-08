---
title: "Text vs. Cohort — amendment v3.7 (R5 volumes for deadline 2026-12-06 15:00; all already calculated data is used)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.7
amends: "[[text-vs-cohort-plan-v3.3]] (R5 volumes and priorities), [[text-vs-cohort-plan-v3.2]] §3–§4"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.7

**When.** 2026-12-05 ≈ 01:40, before any R5 calls to IPIP-5. Basis: user set preprint deadline 2026-12-06 15:00. API limit ≈ 66 calls/min on 3 keys (≈ 88 with the fourth). Queue v3.3 — 235 thousand calls (≈ 59 h) — does not fit within the deadline. Decision made without viewing any R5 results (R5 training responses collected but not analyzed).

## 1. What already exists and is used in full

- R5 base, training IPIP-4 0–399 (+ repeat 100) — all 4 models, 18,400 records: for technical gate, stack/cal (cross-fit β), scale k, and signal SD.
- R5-icl, training: gemma-4-31b-it — 1,008 records (people 0–~100).

## 2. New queue (order — priority; blocks alternate models so that upon stoppage all 4 models have equal N)

| # | Block | Calls |
|---|---|---|
| 1 | R5 base IPIP-5, people 0–799, 4 models | 35,200 |
| 2 | R5-icl training 0–99, 4 models (top-up) | ≈ 3,000 |
| 3 | R5 base IPIP-5, people 800–1599, 4 models | 35,200 |
| 4 | R5-icl IPIP-5, people 0–399, 4 models | 16,000 |
| 5 | R5 base test IPIP-4, people 0–199, 4 models (exploration, L/D decomposition) | 8,800 |
| 6 | further per v3.3 (R5-icl IPIP-5 400–799, test IPIP-4 200–799, secondary models, robustness) — if time remains | — |

## 3. Cutoff rule (recorded in advance)

- **Cutoff time for IPIP-5 calls — 2026-12-06 05:00.** What is collected by this moment enters the forecast manifest; the rest — "not tested (deadline)".
- If block 3 is not completed for all 4 models, confirmatory analysis of R5 proceeds on the **first 800** people of IPIP-5 (rule 800, plan v2); other X — on all 1,600 and, for comparison, on the same 800.
- R5-icl: H12 is tested on those IPIP-5 people for whom R5-icl exists for all 4 models (at least 400; otherwise H12 — "not tested (deadline)"); k and stack for icl — on training 0–99 (instead of 0–199).
- Secondary host models (v3.2 §3) and robustness (v3.2 §4) — "not tested (deadline)" if they do not enter block 6.
- Technical admission of R5 (≥ 95 % valid, signal SD > 0.05) is calculated on already collected training responses; a model failing admission is excluded prior to IPIP-5 and recorded in the log.

## 4. The rest

GPU evaluation of T5 and forecasts for task 7 remain unchanged. Forecast manifest — per v3.6 §4 (closed list with statuses).
