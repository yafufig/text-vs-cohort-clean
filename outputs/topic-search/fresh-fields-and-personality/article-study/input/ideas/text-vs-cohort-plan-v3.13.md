---
title: "Text vs. Cohort — Amendment v3.13 (Image of a Person as a PRH Fork / LeCun: Third Reader I‑JEPA in E11e)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.13
amends: "[[text-vs-cohort-plan-v3.9]] (E11e), [[text-vs-cohort-plan-v3.12]] (H17)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.13 (exploration, open IPIP‑4; recorded before E11e calculations)

- In E11e, a third reader of the image of a person's story is added — **I‑JEPA** (Assran et al. 2023, CVPR; visual model without language, LeCun path: prediction in representation space; Dawid & LeCun 2024). Weights — open checkpoint on HF (facebook/ijepa_vith14_1k or nearest available; fixed in the log before calculation), feature — mean of patch tokens of the last layer.
- Three representations of one image/profile of one person: (1) text → LLM; (2) image → multimodal LLM (Qwen3.5‑9B, gemma‑3‑4b; PRH: vision merged with language); (3) image → I‑JEPA (vision without language).
- **H18 (descriptive).** Which core of people (400×400) is closer to the core of real responses (story; goal C): comparison of mutual‑kNN/RSA/CKA with people bootstrapping. Reading: (3) ≥ (2) > (1) — image carries what text loses (argument in favor of LeCun's position); (1) ≈ (2) ≈ (3) with high mutual similarity — convergence (PRH); all low — channel does not carry structure of people.
- Author's forecast: (1) ≈ (2) > (3) by similarity to responses C; image without language (I‑JEPA) is worse because item captions carry meaning.
