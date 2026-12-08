---
title: "H17 — assumption check (PRH vs LeCun position: structure or level)"
type: synthesis
status: draft
author: llm
created: 2026-12-05
sources: ["h17_prh_vs_lecun.py", "h17-prh-vs-lecun.json", "input/ideas/text-vs-cohort-plan-v3.12.md", "input/ideas/text-vs-cohort-plan-v3.16.md"]
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# H17 Assumption Check (run 2026-12-05, data: only T5 series by C̃̄ and L)

| Check | Expectation | Obtained | Result |
|---|---|---|---|
| A1: sha256 of T5 probs files = entries in adapter-identity-t5-ipip4.json | match | 4 out of 4 | yes |
| A1: cache key work/t5/analysis starts with sha256 of probs | yes | 4 out of 4 | yes |
| A1: k · mean(psi) = C̃̄ from T5 JSON | difference < 1e-12 | 4 out of 4 | yes |
| A1: mean L across people (same-people and R7-literal), recalculated from probs, = T5 JSON | < 1e-12 | 4 out of 4 (both variants) | yes |
| A1: percentile CI for C̃̄ (people influence) and L are reproduced by the same samples (default_rng(42), 10,000) | bit-for-bit | 4 out of 4 (three measures) | yes |
| A1: kernels — E11 JSON values = recalculation from hs-*.npz; E11 people CI (4242) is reproduced | match | not tested: hs-*.npz and `hidden_states` in E11 JSON not yet available | awaiting data |
| A3: ranks of HF sizes (safetensors.total) = ranks of n_params of loaded models | match | not tested (no hs-*.npz) | awaiting data |
| A4: ρ defined in bootstrap sample | proportion of undefined is small | 0 undefined out of 10,000 (C̃̄, L) | yes |
| D1: significance at n = 4 | permutation p ≥ 2/24 = 0.083 | confirmed (exact p 0.333 for C̃̄ and L) | limitation: significance possible only via people bootstrap |

**Synthetic self-test** (`selftest`, seed 1717): three scenarios (PRH, LeCun, ceiling) yield expected outcomes (i), (ii), (iii) for both structure measures in the T5 series; R5 with 4 points without individual data is never significant (permutation); combined series of 8 monotonic points is significant by permutation.

**Found limitation (unsealed):** people bootstrap K_ref keeps model kernels fixed, therefore stable differences between models caused by their own noise yield a "significant" ρ even under equal true structure (synthetic "ceiling" scenario, R5 series: ρ = 0.6, CI [0.4; 0.8]). Item bootstrap (S1, 5151) catches this (CI [−0.8; 1.0]). S1 is sensitivity, not rule v3.12.

**Borderline on real data:** for C̃̄ in the T5 series ρ = 0.8, lower bound of 95% CI exactly 0 (ρ > 0 in 97.2% of samples, = 0 in 2.4%); C̃̄ CI — conservative people influence bootstrap (decomposition v3.4 cannot be reassembled by people).

Not tested by code: comparability of 27B (800 people) with the others (1,600) — each point is compared with P4 on its own people, but the people samples are different.
