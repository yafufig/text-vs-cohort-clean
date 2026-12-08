---
title: "L4 v2 (shape, bouba-kiki) — Stage 2 audit and assumption check"
status: draft
author: llm
created: 2026-12-05
plan: "[[text-vs-cohort-plan-v3]] §7 item 4; [[text-vs-cohort-experiments]] E9 «Accompanying»"
code: "[[ladder_render.py]] (l4_shape_v2), [[l4v2_audit.py]]"
result: "prototypes/mapping-audit-l4v2.json, prototypes/l4v2-examples.png"
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

## Defect v1 (`ladder_render.l4_shape`, unchanged)
Source: `hypothesis-pretests.md` (H5, item 4) and `knowledge/_meta/log.md`. The "pleasant" image (A = +1) appeared as a triangle, the "unpleasant" one (A = −1) as a star-flower. Both VLMs read A with the opposite sign: gemma r = −0.75, qwen r = −0.82 in the consistent mapping.

Causes in the code:
1. base `1 + 0.18 cos 3θ` yields a trefoil (share of the 3rd harmonic of radius 0.86 at A = +1);
2. "spikes" are a triangular wave in polar coordinates, therefore the lateral sides are spiral arcs (petals), not straight lines;
3. ES jaggedness is a regular sine wave (40 teeth) added to the radius;
4. area is not controlled.

## Fix v2 (`ladder_render.l4_shape_v2`, new version of the method)
- A = +1 yields an exact circle, A = −1 yields a regular 7-pointed star with straight sides (inner radius 0.38). Between them is a linear mixture of radii.
- ES sets non-periodic multiplicative jaggedness: 6 fixed frequencies from 29 to 71, amplitude 0.09·(1 − ES)/2.
- Area is constant (π).
- Channels and directions are the same as in v1: A and ES, other dimensions are not encoded.
- Constants are fixed before the first audit run. The source hash is stored in JSON (`renderer_v2_sha256`).

## Table of checks (synthetic: 160 profiles, 4 types, SD 0.25, rng 3; 96 px; pixel features)
| Check | Threshold (Appendix V) | v1 (reproduction) | v2 | v2 outcome |
|---|---|---|---|---|
| C1 determinism | does not matter | 1.00 | 1.00 | passed |
| C2 collisions | 0 | 0 | 0 | passed |
| C3 top‑1 | ≥ 0.5 | 1.00 | 1.00 | passed (without noise = C2) |
| C4 R² (A, ES) | ≥ 0.5 | 1.000 / 0.994 | 1.000 / 0.925 | passed |
| C5 ρ_S | ≥ 0.5 | 0.582 | 0.535 | passed |
| C6 T / C | ≥ 0.8 / ≥ 0.8 | 0.833 / 0.847 | **0.797** / 0.823 | **not passed** |
| C7 ICC | report | 1.00 | 1.00 | — |
| C8 D / C | report | 0.23 / 0.36 | 0.14 / 0.35 | — |
| K1 ARI, p | p < 0.05 | 0.405, 0.001 | 0.389, 0.001 | passed |
| K2 Jaccard | > 0.75 | 0.81 | 0.84 | passed |
| K4 tree accuracy | ≥ 0.8 | 0.89 | 0.85 | passed |
| K5 (a) fixed profile | ARI < q95 of zero | 0 (degenerate, 1 image) | 0 (degenerate) | passed |
| K5 (b) shuffled assignment | ARI < q95 of zero | 0.0001 | 0.0004 | passed |
| Reproduction v1 vs `mapping-audit.json` | match | all scalars and C4 match; bits differ by 7·10⁻¹⁴ | — | passed |
| Geometry: A = +1 — circle | fraction of 3rd harmonic ≈ 0 | 0.86 (triangle) | 0.000 | fixed |
| Geometry: roundness grows with A and with ES | ρ = 1 on 9×9 grid | 1 / 1 | 1 / 1 | passed (v1 too; v1 defect is perceptual) |
| Area | constant | CV 0.029 | CV 0.0004 | fixed |
| Signed readability tolerance (VLM, training people 100–219) | agree r ≥ +0.5, translate ≤ −0.5 | failed (pilot) | **not run** (API prohibited in task) | not tested |

## Sensitivity (exploration, after viewing the verdict; verdict does not change)
C6 T on six synthetic samples (profile seeds 3–8):

| Variant | Mean T | Min–max | Fraction of samples with T ≥ 0.8 |
|---|---|---|---|
| v1 | 0.816 | 0.803–0.833 | 6 of 6 |
| v2 | 0.779 | 0.757–0.803 | 1 of 6 |
| Ablation "v2 without area normalization" (not a method) | 0.810 | 0.795–0.832 | 4 of 6 |

The failure of C6 is systematic, not random. The main reason is constant area: the foreground fraction feature no longer carries A.

## What was not completed and what follows
1. **Conclusion.** L4 v2 does not pass Stage 2 on C6. Per Appendix V, the method is fixed and does not proceed to Stage 3. Therefore, it was not added to E11e (item 3 of the task was not performed).
2. **Next version.** If needed, this is v3, for example without area normalization. The choice was made after this diagnostics on grains 3–8. Therefore, the audit of v3 must additionally be conducted on fresh synthetic grains (for example, 9–14) and recorded as a new version.
3. **C6 constraint for the two-dimensional method.** C6 is measured in the 6‑dimensional space of the profile, although L4 encodes 2 dimensions. If T is calculated only by (A, ES), the result is 0.86–0.88 for v2 and 0.94–0.95 for v1. The threshold does not change in this case.
4. **Readability tolerance.** It requires VLM calls and makes no sense for v2 until the method has passed Stage 2.

## L4 v3 (the rule in `knowledge/_meta/log.md` was recorded before the run; `prototypes/l4v3_audit.py` → `mapping-audit-l4v3.json`)
v3 = v2 without area normalization (`l4_shape_v3`; axis scale 1.0, as in the diagnosed ablation; coincidence with ablation 40/40 by pixels). The area of the star in this case constitutes 0.37 of the circle area.

| Admission criterion | Threshold | Obtained | Result |
|---|---|---|---|
| (a) Stage 2 on canonical inputs, all rules of Appendix V | all | C4 A 1.000 / ES 0.961; C5 0.576; C6 T/C 0.832/0.837; K1 0.387 (p 0.001); K2 0.87; K4 0.99; K5 ARI 0.0142 < q95 0.0149 | passed |
| (b) C6 T ≥ 0.8 on fresh grains 9–14 | ≥ 5 out of 6 | 0.804; 0.806; **0.769**; **0.786**; 0.801; 0.828 → 4 out of 6 | **not passed** |
| (c) share of 3rd harmonic at A = +1 | < 0.05 | max 0.003 | passed |

**Conclusion:** v3 is not admitted. Per the pre-recorded rule, L4 is not used and is not added to E11e. At the same time, v1 was reproduced (scalars with precision up to 7·10⁻¹⁴, C4 matches).

## L4 v4 — "shape for 6 dimensions" (the rule in `log.md` was recorded before the run; `prototypes/l4v4_audit.py` → `mapping-audit-l4v4.json`)
Channels: A — circle↔star; O — lobes (O > 0: 5 lobes, O < 0: 2, i.e., oval, amplitude 0.25·|O|, at O = 0 there are no lobes); ES — jaggedness as in v2; E — size (0.38–0.58); extremeness — thickness (0.3–3.5 pt) and stroke contrast (gray 0.5 → black); agreement — slope (shift x + 0.30·acq·y). The contour area (A, O) is normalized, therefore size is determined only by E. Constants and sha256 were fixed in `prototypes/l4v4-constants.json` before the first audit (`source_sha256 c889fc283757…`). Before freezing, only whether the figure fits in the canvas and the general appearance by eye were checked.

| Criterion | Threshold | Obtained | Result |
|---|---|---|---|
| (a) C4 R² for all six | ≥ 0.5 | E 0.996; A 0.883; **ES 0.378**; O 0.978; extremity 0.861; acq 0.985 | **not passed** |
| (a) K2 Jaccard | > 0.75 | **0.691** | **not passed** |
| (a) other: C1, C2, C3, C5 0.684, C6 T/C 0.954/0.937, K1 (p 0.001), K4 0.95 | Appendix V | all within thresholds | passed |
| (b) T ≥ 0.8 on grains 15–20 | ≥ 5 out of 6 | 6 out of 6 (0.945–0.955) | passed |
| (c) 3rd harmonic at A = +1, O = 0 | < 0.05 | max 0.0016 (135 configurations) | passed |
| (d) K5 | ARI < q95 of zero | passed | passed |

**Conclusion:** v4 is not admitted because criterion (a) is not met. The failure of C4 on ES excludes the method itself. Another remark: in the manuscript table §4.8.2, K2 values below 0.75 are not highlighted as a failure, so K2 was possibly not intended as a threshold. But this does not change the conclusion: C4 excludes the method, and L4 is not used.
Hypothesis about the cause (not tested): the fine jaggedness of ES is lost against the background of thick outlines with rounded joins and the small figure size at 96 px.

## L4 v5 — final iteration (rule recorded in `log.md` before the run; `prototypes/l4v5_audit.py` → `mapping-audit-l4v5.json`)
v5 differs from v4 only in the ES channel. Jaggedness amplitude 0.22 instead of 0.09. Frequencies 11, 13, 17, 19, 23, 29 (prime numbers from the range 11–31) instead of 29–71. Outline 0.3–2.0 pt instead of 0.3–3.5. Constants and sha256 frozen before audit in `prototypes/l4v5-constants.json`. Before freezing, only checked that the figure fits within the canvas: maximum 1.178 against a limit of 1.3.

| Criterion | Threshold | Obtained | Result |
|---|---|---|---|
| (a) C1, C2 | irrelevant, 0 | 1.0; 0 | passed |
| (a) C4 R² across all 6 | ≥ 0.5 | E 0.984; A 0.939; **ES 0.359**; O 0.978; extremity 0.928; acq 0.981 | **not passed** |
| (a) C6 T / C | ≥ 0.8 | 0.957 / 0.934 | passed |
| (a) K1 | p < 0.05 | ARI 0.488, p 0.001 | passed |
| K2 (descriptive) | — | 0.664 | reported |
| (b) T on grains 21–26 | ≥ 5 out of 6 | 0.952, 0.955, 0.950, 0.954, 0.959, 0.958 → 6 out of 6 | passed |
| (c) 3rd harmonic at A = +1, O = 0 | < 0.05 | 0.0016 | passed |
| (d) K5 | passed | passed | passed |

**Conclusion:** v5 is not admitted. By rule L4 it is definitively not used; there are no new iterations. On cheap pixel features, ES is not decoded in either v4 (0.378) or v5 (0.359). Features F are the lower bound of what any reader can read (§4.8.2), so this does not prove that jaggedness is invisible to VLMs. But according to Appendix V rule, this is sufficient for exclusion.
