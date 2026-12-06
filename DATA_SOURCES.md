# Primary data and model sources

The repository includes all **aggregate article data and result artifacts**. Raw respondent-level archives and model weights are downloaded from their original providers by `tools/fetch_inputs.py`; they are not redistributed as new GitHub files. Every restored file must match the SHA-256 recorded here and in `tools/inputs.json`.

## Restore

```bash
# Raw public data only (~168 MB)
.venv/bin/python tools/fetch_inputs.py data

# Small pinned model weights and configs (large download)
.venv/bin/python tools/fetch_inputs.py models

# Verify everything after restoration
.venv/bin/python tools/verify_package.py --with-inputs
```

The local `work/` directory is ignored. API caches, individual forecasts and credentials are never required by the downloader.

## Raw public data

| Input | Original source and exact revision | SHA-256 | Terms / citation | Restored path |
|---|---|---|---|---|
| Twin-2K-500 BFI wave 1–3 | [Hugging Face, revision a2b5e4e](https://huggingface.co/datasets/LLM-Digital-Twin/Twin-2K-500/resolve/a2b5e4e/question_catalog_and_human_response_csv/wave1_3_response.csv) | `fc227b1682e2654fd4b2a8152294b68118c0e3be4d83f4a9af5f3e96df56d3f0` | CC BY 4.0; cite Twin-2K-500 | `work/twin-bfi-wave1_3.csv` |
| BFI item companion archive | [Brockbank repository, pinned commit](https://codeload.github.com/erik-brockbank/deep_conversations_cogsci2025/zip/83436710c509e9d226cbafc9b9a7a50461b18e6c) | `4a1eb7f8a08c76ed00d3c70d0dc7286cffb7ba426f6ef4144afe7581c28ec700` | Consult the source repository before redistribution | `work/adapter-evidence/brockbank-pinned.zip` |
| HEXACO-100 retest | [PLOS ONE supplement](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0262465.s002&type=supplementary) | `8ecf2fffcb92e9a6e61263ce7694557cc9036590af416e37fcd814184712e204` | CC BY 4.0; cite Henry et al. | `work/adapter-evidence/hexaco100-retest.xlsx` |
| HEXACO item properties | [OSF](https://osf.io/download/m4afj/) | `e27f49155d8cedc35b7038d7b07a3e2eb3c59b43b75b4106c184fe85a6c2d695` | Cite the original OSF release | `work/adapter-evidence/hexaco100-properties.csv` |
| IPIP-FFM, 8 Nov 2018 | [Open-Source Psychometrics Project](https://openpsychometrics.org/_rawdata/IPIP-FFM-data-8Nov2018.zip) | `d19ca933d974c371a48896c7dce61c005780953c21fe88bb9a95382d8ef22904` | Follow the supplied codebook and source conditions | `work/adapter-evidence/ipip50.zip` |
| 100 Nuances of Personality | [OSF release](https://osf.io/download/5jt3n/) | `c52a8b3e8c190dd1aafb79b32e919e348315f60aeba790d16e0d1b42da22786e` | Cite Henry & Mõttus and the OSF release; respect original terms | `work/adapter-evidence/100np.RData` |

If a provider is temporarily unavailable, the downloader tries the mirrors recorded in `tools/inputs.json`. A failed hash is never accepted as a substitute input.

## Model sources

Weights and tokenizer/config files are pinned by revision and digest in `tools/inputs.json`:

- [Qwen3-0.6B](https://huggingface.co/Qwen/Qwen3-0.6B) — revision `c1899de289a04d12100db370d81485cdf75e47ca`.
- [SmolLM2-135M-Instruct](https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct) — revision `12fd25f77366fa6b3b4b768ec3050bf629380bac`.
- [Qwen2.5-1.5B-Instruct](https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct) — revision `989aa7980e4cf806f80c7fef2b1adb7bc71aa306`.

Additional local/GPU model recipes and revisions are documented in the relevant protocols and model manifests under `article-study/`. Hosted proprietary models are identified by the names used at collection time; later provider versions may differ.

## Aggregate data included directly in git

The `outputs/topic-search/fresh-fields-and-personality/article-study/` directory contains:

- respondent-level **aggregate** MSE/contrast summaries and confidence intervals, without respondent rows;
- cohort-curve and kernel summaries;
- synthetic calibration outputs;
- source-data audits and duplicate counts;
- sealed and reserve prediction manifests, code hashes and array digests;
- complete confirmatory, reserve and external 100NP result JSON/Markdown files;
- generated figures and the final article.

See [MATERIALS.md](MATERIALS.md) for the section-by-section index. No API key, WhatsApp export, private conversation, local response cache or model-weight file is part of this public package.
