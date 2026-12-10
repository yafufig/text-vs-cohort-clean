# Text vs Cohort

Companion repository for the preprint **“Poor respondents, useful priors: language models against a fair rival in sealed survey tests”** by Dmitrii Iarochkin. The full technical version is titled “How many people is a language model worth? Exchange rates between pretrained knowledge and survey data”.

**Version:** Preprint v1.9, 10 December 2026
**Article (v1.9, Dmitrii Iarochkin):** [short version, PDF](https://github.com/yafufig/text-vs-cohort-clean/releases/download/v1.9/text-vs-cohort-short-v1.9.pdf) · [full version, PDF](https://github.com/yafufig/text-vs-cohort-clean/releases/download/v1.9/text-vs-cohort-full-v1.9.pdf) · [all release files](https://github.com/yafufig/text-vs-cohort-clean/releases/tag/v1.9). PDFs are kept in GitHub Releases, not in the repository tree.
**Language:** documents, prompts and data are in English; see the [glossary for strings in frozen code](outputs/topic-search/fresh-fields-and-personality/article-study/GLOSSARY-ru-en.md)
**Materials guide:** [MATERIALS.md](MATERIALS.md)
**Primary data and model sources:** [DATA_SOURCES.md](DATA_SOURCES.md)
**Visual gallery:** [All 17 figures and renders](GALLERY.md)

## What the study asks

Given 20 answers from a person, how many surveyed people is a language model worth when predicting ten other answers? The study compares prompted and fine-tuned language models with cohort regressions on the same input, separates item-mean level from item–response pairing, and tests whether a calibrated language-model prior helps a small cohort.

## Main results

- On the sealed 1,600-person IPIP-5 sample, no tested language-model approach beat ridge regression fitted on the same input and 2,000-person cohort.
- Prompted hosted models without a cohort were worth approximately 10–20 surveyed people on this task.
- A post-unsealing finding was independently checked on 800 reserve people: Gemma-4-31B recalibrated on 100 people beat the original item-mean/ridge envelope at the same cohort size, ΔMSE = −0.0186 [−0.0319, −0.0039]. **This gain does not survive a tuned rival:** against a cohort envelope with a cross-validated ridge penalty the cohort wins on the same people, +0.0126 [+0.0032, +0.0226] (post hoc, v3.23).
- Printing the cohort's item averages in the prompt did not rescue prompted models: on 800 further sealed people, all four were less accurate than the averages they had been shown, by 0.08 to 0.15 MSE (registered, v3.25).
- A separately registered external test on 245 100NP retest respondents replicated that original-envelope result, Δ = −0.0338 [−0.0487, −0.0100]. However, the pre-registered tuned and wider envelope reversed the point estimate, +0.0147 [−0.0003, +0.0309]. **A general advantage over tuned classical models is not established.**

The paper reports negative and positive results, their exact evidence status, and all material protocol deviations. See the [final rigor review](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/reviews/2026-12-06-final-rigor-v12.md).

## Visual gallery

All 17 image artifacts included in the repository. The main figures reproduce published aggregate analyses; the remaining images are deterministic synthetic renders and diagnostic sheets. No private respondent image is used.

### Main results and representation analyses

#### 1. Personal LoRA: pairing, transfer and prediction error

![Personal LoRA pairing, transfer and prediction error](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-results.png)

Effect estimates and 95% intervals from the earlier personal-LoRA line. [Evidence report](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-evidence.md) · [Plotting code](outputs/topic-search/fresh-fields-and-personality/article-study/plot_adapter_identity.py)

#### 2. Item kernels against the human reference

![Item kernels against the human reference](outputs/topic-search/fresh-fields-and-personality/article-study/figures/e11-alignment.png)

Mutual-kNN, RSA and CKA for cohort kernels, the scoring key, sentence embedders, hidden states and hosted-model judgments. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/e11-platonic-kernel.json) · [Figure code](outputs/topic-search/fresh-fields-and-personality/article-study/figures/make_fig2_fig3.py)

#### 3. Plato's Key: rotation transfer between readers

![Rotation transfer between representation readers](outputs/topic-search/fresh-fields-and-personality/article-study/figures/e11f-transfer.png)

Transfer of linear readers between text, image and model representation spaces through a learned orthogonal rotation. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/e11f-platos-key.json) · [Analysis code](outputs/topic-search/fresh-fields-and-personality/article-study/e11f_platos_key.py)

#### 4. Structure and level against model size

![Structure and level against model size](outputs/topic-search/fresh-fields-and-personality/article-study/figures/h17-structure-vs-level.png)

Descriptive comparison of behavioural pairing, item-kernel alignment and level error across model sizes. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/h17-prh-vs-lecun.json) · [Figure code](outputs/topic-search/fresh-fields-and-personality/article-study/figures/make_fig2_fig3.py)

#### 5. Fine-tuned reader size ladder

![Fine-tuned reader size ladder](outputs/topic-search/fresh-fields-and-personality/article-study/figures/t5-size-ladder-ipip4.png)

MSE and normalized pairing for real, permuted and repeated fine-tuning runs from 2B to 27B on open IPIP-4. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-t5-ipip4.json) · [Analysis code](outputs/topic-search/fresh-fields-and-personality/article-study/adapter_identity_t5_analyze.py)

#### 6. Calibrated Gemma against cohort envelopes

![Calibrated Gemma against original and tuned/wide cohort envelopes](outputs/topic-search/fresh-fields-and-personality/article-study/figures/h16g-cohort-envelope.png)

Median ΔMSE and 95% intervals on the IPIP-5 reserve and external 100NP, with the pre-registered tuned/wide comparison at N = 100. [Reserve results](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-reserve.json) · [External results](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np.json) · [Figure code](outputs/topic-search/fresh-fields-and-personality/article-study/figures/make_h16g_figure.py)

### Psychotype and renderer demonstrations

#### 7. Between-image separability demonstration

![Synthetic psychotypes and between-image separability](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/between-images-demo.png)

Synthetic base types and their rendered variants used to inspect type separation and nuisance sensitivity. [Data](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/between-images-demo.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/between_images_demo.py)

#### 8. Psychotype examples across generation methods

![Psychotype examples across generation methods](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/psychotype-examples.png)

The same synthetic profiles rendered through multiple visual encodings. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/psychotype_render.py)

#### 9. Generation ladder

![Generation ladder from text and charts to procedural scenes](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/ladder-examples.png)

Examples from the method ladder: text in an image, charts, statistical glyphs, colour fields, shapes, compositions and procedural scenes. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/ladder_render.py)

#### 10. Procedural scene examples

![Procedural three-dimensional scene examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich-examples.png)

Deterministic supershape scenes with smooth unions, gloss, fur and colour-palette variation. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich_render.py)

#### 11. Procedural scenes under nuisance variation

![Procedural scenes under nuisance variation](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich-nuisance.png)

Re-renders varying placement, rotation, warp phase and per-object hue while retaining the underlying profile. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich_nuisance_demo.py)

### Shape-renderer iterations

#### 12. L4 renderer, version 2

![L4 shape renderer version 2 examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v2-examples.png)

Shape-grid diagnostics for the second L4 renderer iteration. [Audit](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/mapping-audit-l4v2.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v2_audit.py)

#### 13. L4 renderer, version 4

![L4 shape renderer version 4 examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v4-examples.png)

Shape-grid diagnostics for the fourth L4 renderer iteration. [Constants](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v4-constants.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v4_audit.py)

#### 14. L4 renderer, version 5

![L4 shape renderer version 5 examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v5-examples.png)

Shape-grid diagnostics for the fifth L4 renderer iteration. [Constants](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v5-constants.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v5_audit.py)

### Channel visibility and crosstalk

#### 15. Perceptibility matrix

![Renderer-channel perceptibility and crosstalk matrix](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-matrix.png)

Spearman associations between manipulated renderer channels and VLM-rated visual properties; diagonal entries measure visibility and off-diagonal entries measure crosstalk. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-pilot.json) · [Analysis code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception_figure.py)

#### 16. Three-dimensional channel-isolation sheet

![Three-dimensional renderer channel-isolation sheet](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-sheet-3d.png)

Channel-by-level diagnostic renders for the 3D renderer. [Pilot code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception_pilot.py)

#### 17. 2.5D channel-isolation sheet

![2.5D renderer channel-isolation sheet](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-sheet-25d.png)

Channel-by-level diagnostic renders for the 2.5D renderer. [Pilot code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception_pilot.py)

## What is in the repository

- Final PDF and HTML, all Markdown sections, bibliography and figures.
- Analysis and figure-generation code.
- Base protocol and every amendment through v3.22.
- All reported aggregate results, confidence intervals, synthetic calibrations, technical checks, prediction manifests and SHA-256 commitments.
- Reviews and registration disclosures.
- Exact original data/model URLs and a downloader that verifies the pinned files byte for byte.

Individual respondent records, API response caches, credentials and model weights are **not republished in git**. Public raw inputs and weights are restored from their original providers with the commands below. This preserves source terms and avoids treating a public mirror as a new licence. The manifests connect every reported result to its exact input and prediction hashes.

## Quick verification

The quick check needs only Python and the committed aggregates; it does not train models or call paid APIs.

```bash
python3 tools/verify_package.py
```

For the complete environment and pinned public raw data:

```bash
bash tools/setup.sh
.venv/bin/python tools/fetch_inputs.py data
.venv/bin/python tools/verify_package.py
```

After **both** the raw data and model files have been restored, also run:

```bash
.venv/bin/python tools/verify_package.py --with-inputs
```

Optional small model weights:

```bash
bash tools/setup.sh --models
```

Python 3.13 is recommended for full replay. Model training, hosted-model calls and GPU scoring require separate accounts/resources and are not needed to inspect the article or verify its aggregates.

## Rebuild the article

```bash
A=outputs/topic-search/fresh-fields-and-personality/article-study
.venv/bin/python "$A/manuscript/build_preprint.py"
```

The builder uses Chrome headless. On macOS it finds the default Chrome installation; elsewhere set `CHROME` to the Chrome/Chromium executable. The supplied PDF is already built and needs no action to read.

## Repository layout

The original relative paths are retained so that the analysis imports and frozen manifests work without rewriting them.

- `outputs/topic-search/fresh-fields-and-personality/article-study/` — article, code, protocols, figures and aggregate results.
- `outputs/topic-search/fresh-fields-and-personality/data-expansion/` — frozen Twin split preparation.
- `tools/` — pinned input restoration and integrity verification.
- `work/` — created locally by the downloader; ignored by git.

## Evidence status

IPIP-4 was repeatedly analysed and is exploratory. Confirmatory claims rely on the sealed IPIP-5 prediction manifest and frozen analysis. Amendments v3.21 and v3.22 were written after IPIP-5 unsealing and are reported separately; 100NP was already open and is therefore an external pre-registered analysis, not a sealed prospective confirmation. Re-running an already opened test is not independent confirmation.

When using the materials, cite the manuscript and the original data/model providers. Third-party datasets, models and articles retain their original terms; see [DATA_SOURCES.md](DATA_SOURCES.md) and the [bibliography](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/references-preprint-v3.bib).
