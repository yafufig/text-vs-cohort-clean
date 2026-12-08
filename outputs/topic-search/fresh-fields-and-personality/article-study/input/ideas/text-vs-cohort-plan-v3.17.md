---
title: "Text vs. Cohort — amendment v3.17 (T5‑auto‑9B on all 1,600 people)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.17
amends: "[[text-vs-cohort-plan-v3.5]] §2 (volume for variants)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.17

**Unsealing.** The decision was made after reviewing results on the open IPIP‑4 test (first 400): T5‑auto‑9B — Δ to P4 −0.003 [−0.023; 0.017], C̃̄ 0.095. IPIP‑5 is not unsealed.

- T5‑auto‑9B is additionally evaluated on **all 1,600** test IPIP‑4 and IPIP‑5 people (prediction name `t5-auto-9b-full`; the previous prediction on 400 is retained).
- Status — **secondary, descriptive** (as in v3.5); H11 continues to be tested on the main T5‑9B recipe (v3.2), the 9B→4B substitution rule remains unchanged.
- For IPIP‑5, the same metrics are reported for auto‑9B as for T5 (Δ, H11b‑analogue of stacking, C̃̄, S1p), with the note "variant selected after exploration on IPIP‑4".
