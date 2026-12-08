---
title: "Text vs. Cohort — amendment v3.16 (H17 formulation after Balestriero & LeCun 2026; E11 reporting by k)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.16
amends: "[[text-vs-cohort-plan-v3.12]] (H17), [[text-vs-cohort-plan-v3.8]] (E11)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.16 (formulations and reporting only; H17/E11 calculations on LLM kernels not yet performed)

1. **H17 — reformulation of positions (numbers and reading rule unchanged).** Balestriero & LeCun (2026, arXiv 2610.39302) formulate LeCun's position as a conditional PRH: representations converge (up to rotation) when trained on "good views"; next-token prediction is JEPA with "bad views". H17 outcomes are read as follows: (i) scale improves both structure and level → unconditional convergence (PRH, Huh et al. 2024); (ii) structure grows, level does not → text training ("bad views") yields form but not calibration (consistent with Balestriero & LeCun 2026; Dawid & LeCun 2024); (iii) neither → ceiling in this domain.
2. **E11 — reporting by k** (response to Koepke et al. 2026, arXiv 2604.18572): mutual-kNN is reported at k ∈ {3, 5, 10, 20} along with permutation null; RSA and CKA — alongside. Primary k remains 5 (v3.8).
3. **E11f** — layer is fixed in advance (middle and last), unlike layer selection by validation in Cheng et al. 2026; their transfer proportion (≈ 73% of self-swap) is a benchmark, not a comparable number.
