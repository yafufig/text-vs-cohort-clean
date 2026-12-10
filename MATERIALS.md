# Article materials index

All paths below are relative to the repository root. For brevity, `A` denotes `outputs/topic-search/fresh-fields-and-personality/article-study` in commands; links point to the actual files.

## Start here

- [Complete visual gallery — all 17 images](GALLERY.md)
- [Preprint PDF, full version v1.9 (release asset)](https://github.com/yafufig/text-vs-cohort-clean/releases/download/v1.9/text-vs-cohort-full-v1.9.pdf)
- [Preprint PDF, short version v1.9 (release asset)](https://github.com/yafufig/text-vs-cohort-clean/releases/download/v1.9/text-vs-cohort-short-v1.9.pdf)
- [Abstract](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/preprint-v3-abstract.md)
- [Complete bibliography](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/references-preprint-v3.bib)
- [Final rigor review, v1.2](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/reviews/2026-12-06-final-rigor-v12.md)
- [Project file map](outputs/topic-search/fresh-fields-and-personality/article-study/README.md)

## Section → evidence

| Article part | Protocol / registration | Code | Saved results and figures |
|---|---|---|---|
| §3 Design and registration | [Base plan](outputs/topic-search/fresh-fields-and-personality/article-study/input/ideas/text-vs-cohort-plan-v3.md), amendments in `A/input/ideas/`; [registration disclosures](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/preprint-v3-S3-design.md) | `A/adapter_identity_predict5.py`, `A/adapter_identity_confirm5.py` | [Design section](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/preprint-v3-S3-design.md) |
| §4.1 Cohort rivals and text methods | R7 protocol in `A/adapter-identity-r7-protocol.md` | `A/adapter_identity_r7.py`, `A/adapter_identity_vm1.py` | [IPIP-4 ladder](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-r7-ipip4.json), [IPIP-1 reference](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-r7-ipip1.json) |
| §4.2 Fine-tuned readers and relabelling | T5 protocols and v3.19 | `A/adapter_identity_t5.py`, `A/adapter_identity_t5_analyze.py`, `A/t5_relabel.py` | [T5 results](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-t5-ipip4.json), [relabelling](outputs/topic-search/fresh-fields-and-personality/article-study/t5-relabel-control.json), [Figure 1](outputs/topic-search/fresh-fields-and-personality/article-study/figures/t5-size-ladder-ipip4.png) |
| §4.4 Personal LoRA and earlier corpora | [Confirmation protocol](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-confirmation.md), corpus-specific protocols | `A/adapter_identity_lora.py`, `A/adapter_identity_confirm.py`, `A/adapter_identity_ipip.py`, `A/adapter_identity_hexaco.py`, `A/adapter_identity_100np.py` | [Earlier evidence report](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-evidence.md), `A/adapter-identity-*.json` |
| §4.5 Item kernels and H17 | v3.8–v3.19 | `A/e11_platonic_kernel.py`, `A/h17_prh_vs_lecun.py`, `A/figures/make_fig2_fig3.py` | [Kernel results](outputs/topic-search/fresh-fields-and-personality/article-study/e11-platonic-kernel.json), [H17](outputs/topic-search/fresh-fields-and-personality/article-study/h17-prh-vs-lecun.json), [Figure 2](outputs/topic-search/fresh-fields-and-personality/article-study/figures/e11-alignment.png), [Figure 3](outputs/topic-search/fresh-fields-and-personality/article-study/figures/h17-structure-vs-level.png) |
| §4.6 and Appendix B: images / Plato’s key | v3.9, v3.13, v3.15, v3.18 | `A/e11e_crossmodal_gpu.py`, `A/e11f_platos_key.py`, `A/v39_images.py` | [Cross-modal results](outputs/topic-search/fresh-fields-and-personality/article-study/e11e-crossmodal.json), [Plato’s key](outputs/topic-search/fresh-fields-and-personality/article-study/e11f-platos-key.json), [Appendix B](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/preprint-v3-appendix-B-images.md) |
| §5.1–5.8 Sealed IPIP-5 confirmation | v3–v3.20; `A/ipip5-predictions-manifest.json` | `A/adapter_identity_confirm5.py`, `A/manuscript/make_s5.py` | [Complete results](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-confirm5-ipip5.json), [report](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-confirm5-ipip5.md) |
| §5.9 Independent IPIP-5 reserve test | [v3.21](outputs/topic-search/fresh-fields-and-personality/article-study/input/ideas/text-vs-cohort-plan-v3.21.md), reserve manifests | `A/h16g_reserve.py` | [Reserve results](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-reserve.json), [report](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-reserve.md), [post-hoc duplicate audit](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-reserve-duplicates-posthoc.json) |
| §5.10 External 100NP test and S-wide | [v3.22](outputs/topic-search/fresh-fields-and-personality/article-study/input/ideas/text-vs-cohort-plan-v3.22.md), [prediction manifest](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np-predictions-manifest.json) | `A/h16g_100np.py`, `A/r5_scheduler.py`, `A/adapter_identity_r5.py` | [External results](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np.json), [report](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np.md), [source audit](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np-data-audit.json), [synthetic checks](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np-selftest.json) |
| Scientific reviews | Independent quantitative and bibliographic assessment | Not applicable | [v1.1 rigor review](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/reviews/2026-12-06-final-rigor-v11.md), [v1.2 rigor review](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/reviews/2026-12-06-final-rigor-v12.md), [100NP premortem](outputs/topic-search/fresh-fields-and-personality/article-study/manuscript/reviews/2026-12-06-100np-premortem.md) |

## Article source and build

- Markdown sections: `A/manuscript/preprint-v3-*.md`.
- Builder: `A/manuscript/build_preprint.py`.
- Built HTML/PDF: `A/manuscript/build/`.
- Figure generators: `A/figures/` and the analysis scripts named above.
- Bibliography audit: `A/manuscript/references-preprint-v3-audit.md` and `A/manuscript/references-check-v1.md`.

## Data integrity

`A/adapter-identity-confirmation-manifest.json` freezes the original personal-LoRA code and primary inputs. `A/ipip5-*.json`, `A/h16g-100np-predictions-manifest.json` and the result JSON files record the later prediction/code commitments. `tools/verify_package.py` checks the original frozen files and primary aggregate estimates without opening individual-level data.
