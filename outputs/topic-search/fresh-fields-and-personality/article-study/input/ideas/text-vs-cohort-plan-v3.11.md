---
title: "Text vs. Cohort — amendment v3.11 (mode «measure everything until 2026-12-06 15:00, decision after»; IPIP-5 sealed until user decision)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.11
amends: "[[text-vs-cohort-plan-v3.7]] (cutoff), task 15"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.11

**When and why.** 2026-12-05, by user decision: until 2026-12-06 15:00 — training and measurements without pairing to the manuscript; what to do next, the user decides after. No IPIP-5 target has been read.

1. **Cutoff for IPIP-5 predictions** is moved from 2026-12-06 05:00 (v3.7 §3) to **2026-12-06 15:00**. Rule 800 (v3.7) applies to the state at the new cutoff.
2. **Unsealing IPIP-5 (commit of the prediction manifest) — only by explicit user decision after the cutoff.** Until then, `load_ipip5_targets` is not called by anyone. If the user decides to change hypotheses, changes are registered as a new version before unsealing.
3. **R5 queue after blocks 1–5 v3.7** continues in the order: R5-icl IPIP-5 400–799; test IPIP-4 200–799; secondary host models (train 0–199, IPIP-5 0–799); V-M2-lite (v3.9); E11-R5 pairs (v3.8); stability (point, t1).
4. **GPU:** after queues A–C — evaluation of variants v3.5/v3.5.1 by training readiness (first 400 test IPIP-4/IPIP-5), E11/E11e; limit 35 USD.
5. All registered hypotheses (v3–v3.10) remain in force as the confirmatory analysis plan at the time of unsealing.
