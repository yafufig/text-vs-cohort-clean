---
title: "v3.9/v3.13 images — assumption check"
status: draft
author: llm
created: 2026-12-05
code: "[[v39_images.py]], [[e11e_crossmodal_gpu.py]]"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

| Assumption | Check | Result |
|---|---|---|
| V1 image permutations = R5-text permutations (test 0–200, rng 1974) | parsing responses from text prompts jobs_for | 0/1,600 mismatches — passed |
| V2 L1a carries 20 responses without loss | decoding column lengths from pixels | 2,500/2,500 PNG — passed |
| V2' VLM reads L1a | 2 calls for rewriting | not executed (no keys in session) |
| L6 is deterministic at ν = 0 | re-render | 3/3 bit-for-bit — passed |
| V3–V6 (replacement of invalid responses, bootstrap, k, L/D) | synthetic caches | code computes; L + D = MSE − MSE(P1) by construction |
| E2 null mutual-kNN = k/(n−1) | synthetic features, 50 permutations | 0.025 ≈ 10/399 — passed |
| GPU script: image tokens found, output is finite | CPU smoke test on tiny Gemma3/Qwen3.5/I-JEPA | passed (after fix: image token id is taken from config; in transformers 5 Gemma3Processor.image_token = boi) |

People independence (bootstrap by people) — design assumption, not checked by code.
