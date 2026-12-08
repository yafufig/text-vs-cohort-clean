---
title: "Text vs. Cohort — Amendment v3.9 (images: E11e cross-modal kernel and V-M2-lite "image vs. text")"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.9
amends: "[[text-vs-cohort-plan-v3.2]] §5 (V‑M2), [[text-vs-cohort-plan-v3.8]] (E11)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.9 (exploration, open IPIP‑4; IPIP‑5 not used; no verdicts)

**Rationale.** User decision to retain the image channel; Huh et al. 2024 (PRH, ICML) — convergence of visual and linguistic representations. V‑M2 from v3.2 is simplified: V‑M1 yielded a refusal (K = 1), therefore "type" is not used — the person's history profile itself is supplied as the image. Recorded prior to calculations.

## E11e — cross-modal kernel of people (GPU, local multimodal models)
- People: first 400 test IPIP‑4. For each — 2 histories (E+A, ES+O).
- Representations: (i) history text (same R3 template); (ii) history image — L1a "bars" render (20 columns, codebook order, no noise) and L6 "rich 3D" (audited variant, ν = 0) from `prototypes/`; models Qwen3.5‑9B and gemma‑3‑4b‑pt (multimodal), hidden states (mean across tokens, last and middle layer).
- People kernels (400×400): cosine of representations; "reality" — correlation of history response vectors and, separately, target responses C (what the forecast must capture).
- Metrics: mutual‑kNN (k = 10), RSA, CKA; null — permutation of people (1,000); bootstrap of people (1,000, seed 4343).
- Questions (descriptive): image↔text similarity; image/text↔history responses; ↔C responses; L6 vs. L1a.

## V‑M2‑lite — forecast by image vs. text (hosted VLMs via Adaption)
- Models: qwen3.5‑397b, gemma‑4‑31b‑it (multimodal); decoding R5 (reasoning none, temperature 0, JSON probabilities).
- People: test IPIP‑4 0–199; conditions: real + 4 permutations within key (seed 1974); channels: image L1a (with item captions) and text (R5 base, already in queue v3.7 block 5).
- Metrics: MSE, Δ to P4 and P1, L/D, C̃ (k by training people 0–49 — 50 people × 2 channels); option selection accuracy.
- Queue: after block 5 v3.7 (before cutoff IPIP‑5 does not intervene; if time is insufficient — "not tested (deadline)").
- Author's forecast (recorded in advance): image is not more accurate than text and not more accurate than P4; C̃(image) ≤ C̃(text).
