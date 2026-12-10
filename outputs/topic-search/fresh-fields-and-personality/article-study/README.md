# Article "Text vs. Cohort": catalog map

## Article Documents

| What | Where |
|---|---|
| Current preprint v1.9 (PDF in GitHub Releases; HTML here) | [full PDF](https://github.com/yafufig/text-vs-cohort-clean/releases/download/v1.9/text-vs-cohort-full-v1.9.pdf), [short PDF](https://github.com/yafufig/text-vs-cohort-clean/releases/download/v1.9/text-vs-cohort-short-v1.9.pdf); HTML `manuscript/build/preprint-v1.9.html`, `manuscript/build/short-paper.html`; rebuild with `manuscript/build_preprint.py` and `manuscript/build_short.py` |
| Preprint sections | `manuscript/preprint-v3-{abstract,S1-S2,S3-design,S4-exploratory,S5-confirmatory,S6-discussion,appendix-B-images,appendix-C-direct-english}.md` |
| Direct English Adaptive Data (v1.4) | `manuscript/preprint-v3-appendix-C-direct-english.md`, `figures/direct-english-four-runs.png`, `direct-english-scores.json` |
| Preprint builder | `manuscript/build_preprint.py` |
| Final architecture | `manuscript/outline/preprint-v3.md` |
| Active main plan before IPIP‑5 | `input/ideas/text-vs-cohort-plan-v3.md` + separate amendments via v3.20 |
| Independent reserve IPIP‑5 / H16‑G | `input/ideas/text-vs-cohort-plan-v3.21.md`, `h16g_reserve.py`, `h16g-reserve.{json,md}` |
| Means prompt and extra predictors, reserve rows 800–1599 (v3.25) | `input/ideas/text-vs-cohort-plan-v3.25.md`, `reserve2.py`, `ipip5-reserve2-predictions-manifest.json`, `reserve2-results.json`; descriptive level split `reserve2_level.py`, `reserve2-level.json` |
| Proper scoring rules for v3.25 (post hoc) | `reserve2_proper.py`, `reserve2-proper-scores.json` |
| Anchored means prompt with/without reasoning, reserve rows 1600–2399 (v3.26) | `input/ideas/text-vs-cohort-plan-v3.26.md`, `reserve3.py`, `ipip5-reserve3-predictions-manifest.json`, `reserve3-results.json` |
| Other target traits, reserve rows 2400–3199 (v3.28) | `input/ideas/text-vs-cohort-plan-v3.28.md`, `reserve4.py`, `ipip5-reserve4-predictions-manifest.json`, `reserve4-results.json` |
| Table-to-picture encodings, independent vision readers, JEPA (v3.27, exploratory) | `input/ideas/text-vs-cohort-plan-v3.27.md`, `v327_pictures.py`, `v327_controls.py`, `v327-pictures.json`, `v327-controls.json` |
| Trained CNNs, hosted readers on new encodings, PRH by layer and scale (v3.29, exploratory) | `input/ideas/text-vs-cohort-plan-v3.29.md`, `v329.py`, `v329-cnn.json`, `v329-hosted.json`, `v329-layers.json` |
| Re-analysis of the Twin-2K-500 digital twins (v3.30) | `input/ideas/text-vs-cohort-plan-v3.30.md`, `twin2k_audit.py`, `twin2k-audit.json`; robustness `twin2k_robust.py`, `twin2k-robust.json`; data: Hugging Face `LLM-Digital-Twin/Twin-2K-500` (CC BY 4.0), not redistributed |
| External test 100NP | `input/ideas/text-vs-cohort-plan-v3.22.md`, `h16g_100np.py`, `h16g-100np-selftest.json` |
| Specification of experiments, data, metrics, benchmarks | `input/ideas/text-vs-cohort-experiments.md` |
| Preregistered plan v2 and early manuscript (history) | `input/ideas/text-vs-cohort-plan.md`, `manuscript/manuscript.md` |
| Design / image design | `input/ideas/text-vs-cohort-design.md`, `input/ideas/psychotype-images-design.md` |
| Hypothesis pre-tests | `hypothesis-pretests.md`, `hypothesis-pretests.json`, `pretests/` |
| Independent and final reviews | `manuscript/reviews/` |
| References and literature audit | `manuscript/references-preprint-v3.bib`, `manuscript/references-preprint-v3-audit.md`, `manuscript/literature-map.md` |
| Project log | `knowledge/_meta/log.md` |

## Experiments

| Experiment | Protocol | Code | Aggregates |
|---|---|---|---|
| Personal LoRA: pairing, transfer, precision | `adapter-identity-protocol.md`, `adapter-identity-confirmation.md` | `adapter_identity_lora.py`, `adapter_identity_confirm.py`, `adapter_identity_audit.py` | `adapter-identity-*.json` |
| Corpora | — | `adapter_identity_ipip.py`, `_hexaco.py`, `_100np.py`; Twin via `brockbank2025_audit.py` and `view_pilot.py` (their hashes are fixed in the confirmation manifest) | `data-audit/twin-wave4-audit.json` |
| R1 — ridge reference | `adapter-identity-ridge-reference.md` | `adapter_identity_ridge_reference.py` | `adapter-identity-ridge-reference.json` |
| R2 — stacking | `adapter-identity-r2-protocol.md` | `adapter_identity_r2.py` | `adapter-identity-r2-*.json` |
| R3 — fine-tuned reader | `adapter-identity-r3-protocol.md` | `adapter_identity_r3.py` | — |
| R4 — S1 | `adapter-identity-r4-protocol.md` | `adapter_identity_r4.py` | `adapter-identity-r4-*.json` |
| R5 — prompt | `adapter-identity-r5-protocol.md` | `adapter_identity_r5.py`, `pretest_r5.py` | `pretests/r5-summary.json` |
| R6 — ladder and cohort curve | `adapter-identity-r6-protocol.md` | `adapter_identity_r6.py` | `adapter-identity-r6-*.json` |
| Confirmation IPIP‑5, H1–H17 | amendments v3–v3.20 | `adapter_identity_confirm5.py`, `manuscript/make_s5.py` | `adapter-identity-confirm5-ipip5.{json,md}` |
| H16‑G on IPIP‑5 reserve | `input/ideas/text-vs-cohort-plan-v3.21.md` | `h16g_reserve.py` | `h16g-reserve.{json,md}` |
| External H16‑G on 100NP | `input/ideas/text-vs-cohort-plan-v3.22.md` | `h16g_100np.py`, `r5_scheduler.py` | `h16g-100np.{json,md}`, `h16g-100np-data-audit.json`, `h16g-100np-selftest.json` |
| Images | `input/ideas/psychotype-images-design.md` | `prototypes/` | `prototypes/*.json`, `pretests/vlm-summary.json` |
| Direct English Adaptive Data (four runs) | [Protocol v1.3](https://github.com/yafufig/adaption-psychometric-instruction-data/blob/main/protocol/submission-protocol-v1.3.md) | `figures/make_direct_english_figure.py` | `direct-english-scores.json` |

`data-expansion/prepare.py` at the level above is also fixed in the manifest and is not deleted.

## Verification

```bash
python3 tools/verify_package.py
.venv/bin/python outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/build_preprint.py
```

Individual responses, weights, and keys are stored only in `work/` and `.env` (outside git). Adaption: `adaption-lora-fit.md`, run via `tools/adaption_env.py`.

Materials from a separate experiment on selecting textual evidence by BFI groups were removed during cleaning. They remain in the git history up to and including commit `4f436ef`.
