---
title: "v3.18 glyphs (L2a face, L2b Andrews, L3 color, L1a‑agg) — assumption check"
status: draft
author: llm
created: 2026-12-05
plan: "[[text-vs-cohort-plan-v3.18]]"
code: "[[v39_images.py]], [[e11e_crossmodal_gpu.py]], [[r5_scheduler.py]]"
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

Source of numbers: `v39-images.json → checks` (keys `V318_*`), command `v39_images.py check --set v318`.

## Definitions (fixed before calculations)
- **Six history aggregates** = `prototypes/pretest_vlm.profile` on 20 history responses (the same profile as L6 in E11e):
  - E, A, ES, O: keyed domain score, (mean of keyed responses − 3)/2, for two history domains; two missing domains = 0 (neutral);
  - extremity = 2·proportion of responses 1 or 5 − 1;
  - acquiescence = (mean of unkeyed responses − 3)/2.

  All six lie in [−1, 1]. "4 history domains" in v3.18 is read as four slots E/A/ES/O, of which two are filled in the history.
- **Render**: functions `ladder_render` (`l2_face`, `l2_andrews`, `l3_colour`, `l1_bars`). Geometry `mapping_audit.ax_method`: 1.5-inch square, axes across the entire canvas, Agg, RGB. Difference from audit: dpi = 256/1.5, i.e., 256 px instead of 96. This is the same image at L6 and Stage‑1 resolution. ν = 0: these renderers have no noise.
- What each render encodes:
  - face — E, A, ES, O;
  - Andrews — all six;
  - color — E, sign of A, ES, O, extremity;
  - L1a‑agg — all six; value −1 yields a column of zero length. Axis labels extend beyond the canvas, as in the audit.

## Verification Table
| Check | Expected | Obtained | Result |
|---|---|---|---|
| PNG in place (test 0–399 ×2 × 4 renders; L2a perm 0–199 ×2 ×4; L2a train 0–49 ×2) | 4,900 | 4,900 | passed |
| Determinism: re-render in a new process = file | 4,900/4,900 | 4,900 by pixels, 4,900 by PNG bytes | passed |
| L1a‑agg: aggregates from pixels (column length) | error ≤ 1 px = 0.0078 | max 0.0078, mean 0.0013; after rounding to grid 0.025 exactly 800/800 | passed |
| C4‑analog: ridge on cheap pixel features (5 folds, 400 people, by history), min R² on encoded non-constant measurements | audit benchmark: L1a 0.999, L2b 0.854, L3 0.574, L2a 0.719 | L1a‑agg 0.984; L2b 0.652 (acq., h0); L3 0.664 (A — sign only); L2a 0.865 | descriptive; all ≥ 0.65 |
| Do permutations within the key change the L2a face? | — | 1,600 out of 1,600 perm‑PNG are **byte-wise equal** to real | see below |
| `img` tasks (L1a) after amendment | identical to v3.9 | keys and content identical (train 100, test 2,000; system Python scheduler) | passed |
| V‑M2‑lite img/text analysis after amendment | identical | synthetic caches: img, text, img−text channels match previous code bit-for-bit | passed |
| GPU script: base part | as previous script | tiny Qwen3.5 / Gemma3 / I‑JEPA on CPU: base‑npz arrays equal to previous script; old script works with new items.json | passed |
| GPU script: part v318 | two-pass run = one-pass run | equal; base is skipped if npz exists | passed |
| Null mutual‑kNN, k ∈ {3, 5, 10, 20} | k/399 | 0.0081 / 0.0129 / 0.0253 / 0.0500 (synthetic, 30 permutations) | passed |

## What is not fulfilled and what follows from it
1. **Permutation does not change six aggregates.** It rearranges responses within "domain × key direction" groups. Means of keyed responses, the 1/5 fraction, and the overall mean do not change from this. Therefore, all profile renders (L1a‑agg, L2a, L2b, L3, L6) are invariant to permutation. Hence:
   - for the face channel in V‑M2‑lite C and C̃ are 0 by construction, if the API is deterministic;
   - 1,600 permutation calls repeat real requests.

This does not cancel pre-registration, but is only recorded. The decision on the queue line without perm remains with the user.
2. **C4 on real data: unmarked measurements are partially decoded** (acquiescence per person up to 0.57, extremity up to 0.58). The reason is correlation with encoded domains in real responses, not a renderer leak. In the audit on synthetic data, this was ≈ 0.
3. **L3 encodes A only by sign** (shade 0.08 when A > 0, otherwise 0.6). When A = 0 (ES+O history), all images are blue.
4. Independence of people (bootstrap by people) remains a design assumption; it is not checked by code.
