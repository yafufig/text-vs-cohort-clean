---
title: "v3.9 / v3.13 — images: V‑M2‑lite (image-based forecast) and E11e/H18 (cross-modal people kernel)"
type: run-note
created: 2026-12-05
status: draft
author: llm
plan: "[[text-vs-cohort-plan-v3.9]], [[text-vs-cohort-plan-v3.13]]"
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# What was done (2026‑12‑05)

Code: `v39_images.py` (rendering, checks, task generator, V‑M2‑lite analysis, packaging and E11e/H18 analysis), `e11e_crossmodal_gpu.py` (hidden states on vast), minimal amendment to `r5_scheduler.py` (`img` variant). All assumptions are listed in the header of `v39_images.py` (V1–V6, E1–E3). IPIP‑5 is not loaded anywhere: `scheduler_jobs` rejects the `ipip5` split.

## Images (work/v39/img, not in git; 3,300 PNG, 154 MB)
- **L1a «bars»**: 20 horizontal columns in codebook order (= load_ipip history columns: EXT1–10, AGR1–10 / EST1–10, OPN1–10), caption "j. statement text" (same texts as in R5 prompts), axis 1 (disagree)…5 (agree). Columns start at 0.5, so response 1 is also visible. 768×768 px, RGB.
- **L6 rich 3D**: `rich_render.render(z, seed=0, mode="3d", nuisance=0.0, size=256)` based on six history numbers (`pretest_vlm.profile`). Placement seed is identical for all people. Therefore, the image is a function of the profile only.
- Volume: test 0–399 — L1a real and L6 for E11e; test 0–199 — L1a perm0–3 for V‑M2‑lite; training 0–49 — L1a real for k and m_j.

## Checks (v39-images.json → `checks`), all passed
| Check | Expected | Obtained |
|---|---|---|
| V1: permutations on images = permutations in R5 text prompts (test block 0–200, rng 1974, history by history) | 0 mismatches | 0 out of 1,600 lines |
| V2: columns read from pixels = original responses | 20/20 in each PNG | 2,500/2,500 PNG |
| L6 bit-deterministic | 3/3 | 3/3 |
| L6 in place | 800 | 800 |
| Mock scheduler run (dummy client): `img` variant builds multimodal content, R5 parser accepts response, text variants still receive string | — | ok |
| Smoke test of GPU script on CPU (tiny random Gemma3, Qwen3.5, I‑JEPA from HF) | npz files, number of image tokens > 0 | ok: gemma 256 tokens per image, qwen 576 (L1a) / 64 (L6), I‑JEPA 225 patches (tiny) |

## Trial calls (tasks 1 and 3): NOT completed
`tools/adaption_env.py --check` from this session shows "missing" for all 4 slots, including outside the sandbox: Keychain unavailable. Keys from the environment of running schedulers were not extracted. The "data‑URI PNG in `image_url`" format was already accepted by both models in Stage 1 (520 calls, `prototypes/perception-pilot.json`). Parsing of JSON probabilities with an image and the precision of rewriting 20 values have not been tested. Run (exactly 4 calls, training people 100000; caches in work/v39, not in work/r5):

```bash
python3 tools/adaption_env.py --slot 1 -- .venv/bin/python \
  outputs/topic-search/fresh-fields-and-personality/article-study/v39_images.py probe
```
The following will be written to `v39-images.json → probes`: JSON validity, row sums, tokens; for reading—the proportion of exact matches and the mean absolute error across 20 values. The answers themselves are not written there.

## V‑M2‑lite: awaiting queue
Lines for `work/r5/queue.jsonl`. Insert after block 5 v3.7, i.e., after the line `deepseek-v4-flash … "split": "test", "start": 0, "end": 200`, then restart the scheduler (caches continue):
```
{"model": "gemma-4-31b-it", "variant": "img", "split": "train", "start": 0, "end": 50}
{"model": "qwen3.5-397b", "variant": "img", "split": "train", "start": 0, "end": 50}
{"model": "gemma-4-31b-it", "variant": "img", "split": "test", "start": 0, "end": 200}
{"model": "qwen3.5-397b", "variant": "img", "split": "test", "start": 0, "end": 200}
```
- Calls: 2 × 100 (train) + 2 × 2,000 (test) = 4,200, approximately 3 h at 22 rpm.
- Caches: `work/r5/img-train-<model>.jsonl` and `work/r5/img-test-<model>.jsonl`, keys `pid|h<h>|<cond>|img`.
- Prompt: R5 base instruction, in which only the first sentence is changed ("The chart shows one person's ratings… the length of each bar is the rating"), followed by the texts of 10 target items. The image is the first part of content.
- R5 decoding: reasoning none, temperature 0, seed 0/1/2 for invalid JSON, max_tokens 1500.

Analysis after the queue: `.venv/bin/python A/v39_images.py analyze` → `v39-images.json → analysis`. What is computed:
- MSE, Δ to P4 and P1 (bootstrap of people 10,000, seed 42);
- real − perm;
- L/D: main variant—level correction using the same training people 0–49, sensitivity—literal R7 variant;
- k = SD(P4 cross-fit, 0–49)/SD(X, 0–49), C and C̃ with equivalence ±0.25·C(P4);
- variant precision (rounding of expectation and mode);
- comparison of image − text on the same people and pairs. Text is taken from R5 base `work/r5/test-<model>.jsonl` (block 5 v3.7), training texts 0–49 already exist.

Analysis works incrementally: it computes over the full prefix of people if it contains no fewer than 20 people, otherwise it writes `pending`. Validation on synthetic caches passed.

## E11e + H18 (GPU): what awaits the machine
- Archive: `work/v39/e11e-upload.tar` (**64.4 MB**; 1,600 PNG + items.json + manifest.json with sha256 + the script itself). Inside only histories: 400 people × 2 histories, text by template R3 without goal and images L1a/L6. No target answers.
- On the machine:
  ```bash
  cd /workspace/t5 && tar xf e11e-upload.tar        # -> /workspace/t5/e11e/
  python3 e11e/e11e_crossmodal_gpu.py --wait-for e11/E11_DONE
  ```
  The script processes `models/gemma-3-4b-pt`, then `models/Qwen3.5-9B` (AutoProcessor + AutoModelForImageTextToText, bf16), then I‑JEPA. Results are written to `/workspace/t5/e11/e11e-<name>.npz`:
  - `text_mean` — mean over non‑service tokens;
  - `l1a_mean` / `l6_mean` — mean over positions of image tokens in the LLM;
  - `*_all` and `*_vis` — descriptive;
  - layers L//4, L//2, 3L//4, L.
- torchvision is required: without it, the Qwen3.5 processor and AutoImageProcessor do not work. On a machine with vLLM it is usually already installed; the script warns if it is missing. If fla/causal_conv1d is missing, Qwen3.5 proceeds via the slow reference path; this is correct.
- Expected npz size: ~110 MB (Qwen3.5‑9B), ~70 MB (gemma‑3‑4b), ~4 MB (I‑JEPA).
- **I‑JEPA (v3.13)**: `facebook/ijepa_vith14_1k` was selected. It is available on HF (library transformers, IJepaModel, ViT‑H/14, 1280‑d, 224 px). The script downloads it on the machine (`snapshot_download`, fallback path — `hf download`) into `models/ijepa_vith14_1k`. The feature is the mean of patch tokens `last_hidden_state`; I‑JEPA has no CLS. Official 224 px preprocessing is used, therefore captions L1a are nearly unreadable after resizing. This is recorded as a property of "vision without language" and not corrected.
- Locally after downloading npz into `work/v39/e11e/`: `.venv/bin/python A/v39_images.py e11e-analyze` → `e11e-crossmodal.json`. Currently it contains `pending`. What is computed:
  - people kernels 400×400 for each history;
  - mutual‑kNN k = 10, RSA, CKA;
  - null — permutation of people (1,000, seed 1111);
  - people bootstrap (1,000, seed 4343);
  - pairs: image↔text, L6↔L1a, each ↔ history answers and ↔ answers C;
  - contrasts L6 − L1a and L1a − text;
  - **H18**: R1 text→LLM, R2 image→MLLM, R3 image→I‑JEPA versus history answers and C, mutual R1~R2, R1~R3, R2~R3, contrasts R3 − R2, R2 − R1, R3 − R1.

  Intervals are computed for the last layer; for the middle layer — only point estimates. Computation time ~50 min per model. Null on synthetic data is calibrated: mKNN ≈ 10/399.

## Deviations and decisions worth logging
1. Seed 1111 for zero E11e in v3.9 is not specified; the same as in E11 was taken.
2. For L6, 256 px (as in Stage 1) and a total placement seed of 0 were chosen.
3. L1a: columns start from 0.5, not from 1, so that answer 1 is visible. This is a departure from `ladder_render.l1_bars`.
4. Text E11e — history by template R3 without the target line and without "Predict…": the first phrase of the instruction and 20 lines.
5. Image representation in LLM — average over image tokens. Average over all positions and output of the visual tower — descriptive.
6. Trial calls were not made: no access to keys.
7. I‑JEPA: `facebook/ijepa_vith14_1k` was chosen (fixed before calculation), preprocessing 224 px.
