# Visual gallery

All 17 image artifacts included in the repository. The main figures reproduce published aggregate analyses; the remaining images are deterministic synthetic renders and diagnostic sheets. No private respondent image is used.

## Main results and representation analyses

### 1. Personal LoRA: pairing, transfer and prediction error

![Personal LoRA pairing, transfer and prediction error](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-results.png)

Effect estimates and 95% intervals from the earlier personal-LoRA line. [Evidence report](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-evidence.md) · [Plotting code](outputs/topic-search/fresh-fields-and-personality/article-study/plot_adapter_identity.py)

### 2. Item kernels against the human reference

![Item kernels against the human reference](outputs/topic-search/fresh-fields-and-personality/article-study/figures/e11-alignment.png)

Mutual-kNN, RSA and CKA for cohort kernels, the scoring key, sentence embedders, hidden states and hosted-model judgments. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/e11-platonic-kernel.json) · [Figure code](outputs/topic-search/fresh-fields-and-personality/article-study/figures/make_fig2_fig3.py)

### 3. Plato's Key: rotation transfer between readers

![Rotation transfer between representation readers](outputs/topic-search/fresh-fields-and-personality/article-study/figures/e11f-transfer.png)

Transfer of linear readers between text, image and model representation spaces through a learned orthogonal rotation. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/e11f-platos-key.json) · [Analysis code](outputs/topic-search/fresh-fields-and-personality/article-study/e11f_platos_key.py)

### 4. Structure and level against model size

![Structure and level against model size](outputs/topic-search/fresh-fields-and-personality/article-study/figures/h17-structure-vs-level.png)

Descriptive comparison of behavioural pairing, item-kernel alignment and level error across model sizes. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/h17-prh-vs-lecun.json) · [Figure code](outputs/topic-search/fresh-fields-and-personality/article-study/figures/make_fig2_fig3.py)

### 5. Fine-tuned reader size ladder

![Fine-tuned reader size ladder](outputs/topic-search/fresh-fields-and-personality/article-study/figures/t5-size-ladder-ipip4.png)

MSE and normalized pairing for real, permuted and repeated fine-tuning runs from 2B to 27B on open IPIP-4. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/adapter-identity-t5-ipip4.json) · [Analysis code](outputs/topic-search/fresh-fields-and-personality/article-study/adapter_identity_t5_analyze.py)

### 6. Calibrated Gemma against cohort envelopes

![Calibrated Gemma against original and tuned/wide cohort envelopes](outputs/topic-search/fresh-fields-and-personality/article-study/figures/h16g-cohort-envelope.png)

Median ΔMSE and 95% intervals on the IPIP-5 reserve and external 100NP, with the pre-registered tuned/wide comparison at N = 100. [Reserve results](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-reserve.json) · [External results](outputs/topic-search/fresh-fields-and-personality/article-study/h16g-100np.json) · [Figure code](outputs/topic-search/fresh-fields-and-personality/article-study/figures/make_h16g_figure.py)

## Psychotype and renderer demonstrations

### 7. Between-image separability demonstration

![Synthetic psychotypes and between-image separability](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/between-images-demo.png)

Synthetic base types and their rendered variants used to inspect type separation and nuisance sensitivity. [Data](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/between-images-demo.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/between_images_demo.py)

### 8. Psychotype examples across generation methods

![Psychotype examples across generation methods](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/psychotype-examples.png)

The same synthetic profiles rendered through multiple visual encodings. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/psychotype_render.py)

### 9. Generation ladder

![Generation ladder from text and charts to procedural scenes](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/ladder-examples.png)

Examples from the method ladder: text in an image, charts, statistical glyphs, colour fields, shapes, compositions and procedural scenes. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/ladder_render.py)

### 10. Procedural scene examples

![Procedural three-dimensional scene examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich-examples.png)

Deterministic supershape scenes with smooth unions, gloss, fur and colour-palette variation. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich_render.py)

### 11. Procedural scenes under nuisance variation

![Procedural scenes under nuisance variation](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich-nuisance.png)

Re-renders varying placement, rotation, warp phase and per-object hue while retaining the underlying profile. [Renderer](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/rich_nuisance_demo.py)

## Shape-renderer iterations

### 12. L4 renderer, version 2

![L4 shape renderer version 2 examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v2-examples.png)

Shape-grid diagnostics for the second L4 renderer iteration. [Audit](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/mapping-audit-l4v2.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v2_audit.py)

### 13. L4 renderer, version 4

![L4 shape renderer version 4 examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v4-examples.png)

Shape-grid diagnostics for the fourth L4 renderer iteration. [Constants](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v4-constants.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v4_audit.py)

### 14. L4 renderer, version 5

![L4 shape renderer version 5 examples](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v5-examples.png)

Shape-grid diagnostics for the fifth L4 renderer iteration. [Constants](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v5-constants.json) · [Code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/l4v5_audit.py)

## Channel visibility and crosstalk

### 15. Perceptibility matrix

![Renderer-channel perceptibility and crosstalk matrix](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-matrix.png)

Spearman associations between manipulated renderer channels and VLM-rated visual properties; diagonal entries measure visibility and off-diagonal entries measure crosstalk. [Results](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-pilot.json) · [Analysis code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception_figure.py)

### 16. Three-dimensional channel-isolation sheet

![Three-dimensional renderer channel-isolation sheet](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-sheet-3d.png)

Channel-by-level diagnostic renders for the 3D renderer. [Pilot code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception_pilot.py)

### 17. 2.5D channel-isolation sheet

![2.5D renderer channel-isolation sheet](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception-sheet-25d.png)

Channel-by-level diagnostic renders for the 2.5D renderer. [Pilot code](outputs/topic-search/fresh-fields-and-personality/article-study/prototypes/perception_pilot.py)
