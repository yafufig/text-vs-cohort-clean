---
title: "E1 / task 3′ — testing assumptions of synthetic calibration C"
type: synthesis
status: draft
author: llm
created: 2026-12-04
sources: ["synthetic_control.py", "synthetic-control.json"]
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Testing assumptions (E1)

| Test | Expectation | Obtained | Result |
|---|---|---|---|
| Proportions of N1 categories versus training IPIP‑4 | match | max. |Δ| = 0.003 | yes |
| Correlations of N1 items versus real ones | close | mean |r| 0.119 versus 0.135; RMS Δ = 0.041 | partially (double attenuation: FA by Pearson + resampling) |
| Nuance estimator at N1, n = 100,000 | ≈ 0 | signal SD = 0.000 | yes |
| Nuance λ = 1 reproduces empirical estimate | 0.0331 | 0.0336 (iteration 2) | yes |
| Mirror code path (R6) versus ridge_reference on P4 | 0 | 0.0 | yes |
| C(P2) ≡ 0 (domain scores invariant to permutation) | 0 | 0.0 in all sets | yes |
| Empirical C(P4) IPIP‑4 reproduces R6 | 0.0902 | 0.0902 | yes |
| Size under N0 | ≤ 7.5 % | 1.0 % (2/200) | yes |
| S1(P4) centered at 0 under null | ≈ 0 | −0.077 (N0), −0.029 (N1) | **no**: S1(P4) shifted downward |

Deviations: S1 — 2,000 bootstrap samples instead of 10,000; added auxiliary (unregistered) condition N0 + nuance λ = 1 and descriptive power versus null N1.
