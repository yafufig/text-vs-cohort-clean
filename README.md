# Text vs Cohort

Companion repository for the preprint **“How many people is a language model worth? Exchange rates between pretrained knowledge and survey data, their scaling, and the crossover point.”**

**Version:** Preprint v1.2, 6 December 2026
**Article:** [Read the 55-page PDF](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/build/preprint-v3-draft.pdf)
**Materials guide:** [MATERIALS.md](MATERIALS.md)
**Primary data and model sources:** [DATA_SOURCES.md](DATA_SOURCES.md)

## What the study asks

Given 20 answers from a person, how many surveyed people is a language model worth when predicting ten other answers? The study compares prompted and fine-tuned language models with cohort regressions on the same input, separates item-mean level from item–response pairing, and tests whether a calibrated language-model prior helps a small cohort.

## Main results

- On the sealed 1,600-person IPIP-5 sample, no tested language-model approach beat ridge regression fitted on the same input and 2,000-person cohort.
- Prompted hosted models without a cohort were worth approximately 10–20 surveyed people on this task.
- A post-unsealing finding was independently checked on 800 reserve people: Gemma-4-31B recalibrated on 100 people beat the original item-mean/ridge envelope at the same cohort size, ΔMSE = −0.0186 [−0.0319, −0.0039].
- A separately registered external test on 245 100NP retest respondents replicated that original-envelope result, Δ = −0.0338 [−0.0487, −0.0100]. However, the pre-registered tuned and wider envelope reversed the point estimate, +0.0147 [−0.0003, +0.0309]. **A general advantage over tuned classical models is not established.**

The paper reports negative and positive results, their exact evidence status, and all material protocol deviations. See the [final rigor review](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/reviews/2026-12-06-final-rigor-v12.md).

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
