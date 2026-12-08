---
title: "Can a VLM predict a person's responses from an abstract image constructed from their own responses, and does it rely on crossmodal meanings of shapes and colors?"
type: design
created: 2026-12-04
updated: 2026-12-04 (v0.4: what the VLM sees, encoding ladder, generation via a fine-tuned model, place in the article; v0.3: rich shapes; v0.2: verification between images)
tags: [vlm, crossmodal-correspondence, data-glyphs, psychometrics, personality]
status: draft
author: mixed
parent: "[[text-vs-cohort-design]]"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# "Psychotype" Images: Construction, Use, and Verification of the VLM Channel

This is a sub-design of [[text-vs-cohort-design]]. It clarifies tasks 9–11 and hypotheses H5–H6 of the plan [[text-vs-cohort-plan]]. A generator prototype operating only on synthetic profiles: `prototypes/psychotype_render.py`, example — `prototypes/psychotype-examples.png`.

## Research Question

We take 20 responses from a person's history and convert them into an abstract image. The VLM views the image and predicts their responses to 10 items of C. We are interested in two questions.

1. **Semantics.** If the mapping is constructed according to psychological norms ("friendliness — rounded", "anxiety — jagged and dark"), does the VLM predict better than with an arbitrary mapping containing the same amount of information? Is arbitrary better than inverted ("friendliness — sharp")? If yes, the VLM transfers human crossmodal correspondences to personality reading.
2. **Channel.** How much information about the person does the VLM extract from the image compared to ridge regression on the same numbers that generated the image? Where in this chain is information lost: during drawing, during reading, or during inference?

The question is falsifiable. It may turn out that consistent, arbitrary, and inverted mappings yield identical accuracy. In that case, there is no semantics in the reading, and the image functions simply as a cipher.

## Position in the Field

- **No ready-made formulation found.** The search on 2026-12-04 (details in task 1 of the plan) did not find works where questionnaire responses are drawn as an image for a VLM to predict missing responses. The search was incomplete.
- **Direct ancestors:**
  - **Data glyphs.** Chernoff faces (Chernoff 1973) and a review of experiments with glyphs (Fuchs et al. 2017): metaphorical glyphs are not always better than simple ones.
  - **Data as image for models.** Time series as graphs for ViT (ViTST, Li et al. 2023), graphs versus numbers in multimodal LLMs (Daswani et al. 2024), tables as text or image (Deng et al. 2024).
- **Cross-modal norms in people:**
  - the bouba/kiki effect is stable across 25 languages (Ćwiek et al. 2022);
  - rounded shapes are preferred, angular ones are perceived as threatening (Bar & Neta 2006; Larson et al. 2007);
  - the emotional coloring of color is determined mainly by lightness and saturation (Valdez & Mehrabian 1994);
  - associations between color and emotion generally coincide across countries (Jonauskaite et al. 2020).
- **Cross-modal effects in VLMs are controversial.** Alper & Averbuch-Elor 2023 find the bouba/kiki effect in CLIP, while Kouwenhoven et al. 2025 do not reproduce it. Rahmanzadehgervi et al. 2024 show that VLMs poorly perceive fine geometry.
- **Cautions:**
  - favorite color does not predict traits (Jonauskaite et al. 2021);
  - the stereotype "name sound — personality" does not match actual traits (Sidhu et al. 2019);
  - projective drawing tests have weak validity (Lilienfeld et al. 2000).
- **Reverse direction.** Image generators do not retain a character's personality traits: "trait collapse" (Tong et al. 2026).

## How to construct the image: three families

### A. Holistic procedural image ("portrait")

A small vector of human features sets scene parameters. The scene is generated algorithmically and deterministically.

**Features.** Scores of two history domains (taking keys into account) and two response style indices:
- *extremity* — proportion of responses 1 and 5;
- *agreement* — mean response without taking the key into account.

Domains absent from the history are drawn neutrally. For example, for history E+A, ES and O are neutral.

**The shape space is not limited.** Each figure is defined by Gielis's superformula: r(φ) = (|cos(mφ/4)/a|^n2 + |sin(mφ/4)/b|^n3)^(−1/n1). With continuous parameters, it yields:
- circle, ellipse, polygon, star;
- rounded and sharp, convex and concave.

To this are added:
- elongation (different scales along axes);
- contour jaggedness (noise);
- number of figures (from 2 to 14);
- pseudo-3D: layers with offset and shading. In the full version — superellipsoids with lighting; this is the 3D analog of the superformula, rendered on CPU.
- color in HLS: hue, lightness, saturation, hue spread;
- background and contrast.

**Confounding parameters.** Positions, rotations, and phases of figures are taken from a separate seed. They carry no information about the person. Robustness to them is tested (V6).

**Consistent mapping** — each according to published norms:

| Trait | Visual parameter | Basis |
|---|---|---|
| A | roundness (n1 ↑, fewer rays) | bouba/kiki; angularity as threat |
| E | number of figures, lightness, saturation, warm hue | Valdez & Mehrabian 1994: lightness and saturation → pleasure and arousal |
| ES | contour smoothness, light background | anxiety → irregularity and darkness (per emotional coloring norms) |
| O | depth (3D), hue diversity and complexity | "complexity" as a metaphor for openness; this is the least substantiated row, which we state directly |
| Extremity | contrast | — |
| Agreeableness | figure size | — |

We do not use composition order and symmetry: this is a metaphor for C, and C is the target.

**Arbitrary mapping.** The same set of visual parameters, but traits are redistributed. The permutation is fixed before launch (seed 9191), and signs within it are also random. Mandatory check: on the training cohort, the correlation of visual parameter vectors between consistent and arbitrary mappings is close to zero (|r| < 0.1).

The prototype shows why this check is needed. For synthetic profiles where all traits are high or all are low, the consistent and arbitrary images look similar. Traits in real people are correlated, so permutation without changing signs barely changes the image.

**Inverted mapping.** Consistent, but with all signs reversed: friendly becomes sharp and dark.

**What this provides.** Three images carry identical information and differ only in semantics. The MSE order "consistent < arbitrary < inverted" is a strong test that the model reads meaning. Simple "consistent < arbitrary" is weaker.

### B. Item-by-item glyphs

A grid of 20 cells, one per history item. Cell position and number denote the item. The glyph encodes the response 1–5: sharpness or roundness, size, and color.

Three options:
1. **With a legend** (item texts in the prompt) — the VLM knows which statement corresponds to which cell.
2. **Without a legend** — the VLM sees only numbers.
3. **"Constellation"** — without a grid. Each item is drawn with its own shape, position is random. The model must recognize the item by shape, not by location.

Glyphs carry information at the item level. Therefore, the main control of the article applies to them: permutation of answers within a domain and key.

### B. Generative image

Here the model draws the image, not our algorithm.

- **B1. LLM writes SVG.** The host LLM receives 20 answers and the instruction "draw an abstract composition expressing this person; SVG only". The SVG is rendered locally, and then another VLM reads the image. This creates a bypass "text → image → text", i.e., a visual bottleneck. We measure how much information passes through the bottleneck and what stereotypes the model adds: for example, whether it draws "ordered" for conscientious people, although C is not in the history.
- **B2. Image generator from prompt.** The prompt is built from scores: "soft rounded warm shapes...". Disadvantages:
  - non-determinism;
  - "trait collapse" per Tong et al. 2026;
  - no generator adaptation available, an external service is required.

  Therefore, B2 is only for exploration: on synthetic profiles or anonymous scores, at the user's request.

### C. Optimized encoding — boundary

We will not train image parameters so that the VLM decodes them best. This is an estimate of the channel's upper bound, and it requires a GPU. We list it as future work.

**Recommendation.** The basis is A and B: they are deterministic, information in them is accounted for, controls are clean. B1 is an exploration branch, interesting as a direct test of stereotypes. B2 and C are outside the main volume.

## How to use the image

| Mode | What the VLM receives | What is tested |
|---|---|---|
| U1. No legend, zero-shot | Image and "predict answers to these 10 statements" | Whether the model uses visual semantics itself (main test H5) |
| U2. With legend | Image and mapping description | Whether the model can decode features and reason from them; this error should approach the P2 error on the same numbers |
| U3. Few-shot from cohort | k = 8 images of training people with their C answers, then an image of a new person | Whether the model learns the mapping in context; the gap between mappings should decrease with increasing k (1, 4, 8, 16) |
| U4. Fine-tuned VLM | SFT "image → answer" on 2,000 training people (Adaption, Qwen3.5‑4B or gemma‑3‑4b‑it) | H6: after training, mappings are compared |
| U5. Image together with text | Story text and image | Whether the image adds anything to the text (expected: no) |

In each mode, the output is a JSON distribution over ratings 1–5 for each of the 10 items. The prediction is the expectation of this distribution, as in R5. Parameters: `temperature=0`, `seed=0`, `store=false`.

Outside the paper, the image could become a compact visual "person token" for simulations or visual feedback to a person. Both possibilities remain beyond the scope of this work.

## How to verify: verification ladder

Verifications V0–V3 and V6 are performed on synthetic profiles; real people are not needed. V4, V5, V7 and V8 use open responses: tuning on training IPIP‑4, confirmation on IPIP‑5.

- **V0. Determinism.** One input with one seed yields the same PNG (hash matches). The generator and mappings are committed before the first VLM call.
- **V1. Information in pixels, without VLM.** A simple decoder recovers traits from the image, for example ridge on reduced pixels or on features of a small local network. If the decoder does not recover traits, drawing loses information, and VLM is not involved. Criterion: r ≥ 0.8 for each trait.
- **V2. Readability for VLM (U2).** 200 synthetic profiles, VLM recovers traits from the legend. For each mapping, we report r. Condition for testing H5: r ≥ 0.5.
- **V3. Semantic check (without legend).** VLM rates the image on scales "friendly", "anxious", "energetic", "complex" (1–7). For a consistent mapping, ratings must monotonically follow the intended traits; for an inverted mapping, in the opposite direction. This checks that the model sees what is intended. It makes no claims about people.
- **V4. Competitor with the same information.** A whole image carries 4–6 numbers. Its honest competitor is ridge on these same numbers, not P4 on 20 items. Glyphs carry 20 responses; their competitor is P4. Both pairs are reported; error is decomposed into "drawing losses" (V1), "reading losses" (V2), and "inference losses".
- **V5. Permutation control (glyphs).** Contrast "real minus permuted history", as in the entire article. For a whole image, permutation within domain and key changes almost nothing: the domain score is invariant, and extremity and agreement are exactly invariant. This serves as a code check, as for P2 in R6.
- **V6. Robustness to nuisance parameters.** Redrawing with a different position seed, shifting hue by ±10°, JPEG compression. The VLM prediction must not change more than between two repeats of the same image.
- **V7. Order of mappings (H5).** On IPIP-5, we compare MSE of consistent, random, and inverted mappings in mode U1. Comparisons are pairwise (bootstrap over people). Prediction: consistent < random < inverted.
- **V8. Stereotype.** We substitute synthetic profiles where only one trait changes. We observe how VLM in mode U1 shifts the prediction of C. We compare this shift with the empirical slope of C on this trait in training people. Agreement in sign means the model knows the trait relationship. Disagreement means stereotype.

## v0.2. Different psychotypes — different images? Cross-image check

So far, all checks have looked at a single image: whether a person can be reconstructed from it. Here the question is different and is posed across a set of images. Similar people should receive similar images, while people of different psychotypes should receive noticeably different ones. Moreover, this should be visible both to simple features and to the VLM itself.

### Where psychotypes come from in open data

- **Types from responses.** Latent profile analysis (Gaussian mixture on five domain scores) on the training 2,000 people from IPIP‑4. The number of types is selected by BIC before viewing the images.
- **Benchmarks from literature:**
  - four types in large samples, including on IPIP data: "average", "reserved", "egocentric", "role model" (Gerlach et al. 2018, *Nature Human Behaviour*);
  - classical types resilient / overcontrolled / undercontrolled (Robins et al. 1996; Asendorpf et al. 2001).
  - Before citing, all three references must be verified.
- **Caveat.** Types are regions of a continuous trait space, not separate classes. Therefore, in addition to checking by types (B2), we always compute a continuous measure (B1).

### "Between-images" metrics

Each metric is computed in several spaces:
- **Pixel features:** color, brightness, edges, proportion of shapes, coarse layout. Without semantics.
- **Embeddings from a local visual encoder** (a small CLIP or SigLIP on CPU).
- **Judgments by the VLM itself.**

The ceiling for each metric is the same metric applied to the original profile numbers.

| ID | Metric | Question |
|---|---|---|
| B1 | RSA: Spearman correlation between distances among people in profile space and distances among their images | Does the image preserve the geometry of "who resembles whom" |
| B2 | Type separability: silhouette, kNN accuracy by type, ARI of k-means on images versus types | Do images of different psychotypes differ |
| B3 | Recognition upon redrawing: an image of the same person with a different random seed for shape placement should be closer to their own image than to images of other people (top‑1) | What predominates in the image: the person or the random arrangement of shapes |
| B4 | VLM, "odd one out of three": two images of one type and one of another | Does the VLM see the difference between types |
| B5 | VLM sorting: arrange 12 images into 4 groups, ARI with types | Does the VLM cluster in the same way as responses are clustered |
| B6 | VLM, "same person?": two redrawings of one person versus two people of the same type | Discrimination within a type |
| B7 | VLM description: describe the "character" of the image; the description is matched against type descriptions (via text embeddings) | Does the semantics seen by the VLM match the intended one |

### Demonstration on synthetic data (without people)

Script `prototypes/between_images_demo.py`, result `prototypes/between-images-demo.json` and `.png`. We took 240 synthetic people around 4 illustrative types and computed only pixel features, without VLM.

| Mapping | RSA | kNN accuracy by type | ARI k-means | Recognition upon redrawing (top‑1 out of 60) |
|---|---|---|---|---|
| Consistent | 0.42 | 0.67 | 0.39 | 0.12 |
| Arbitrary | 0.31 | 0.57 | 0.18 | 0.13 |
| Inverted | 0.27 | 0.58 | 0.32 | 0.18 |
| Profiles themselves (ceiling) | — | 0.95 | 0.90 | — |

Chance level for accuracy by type is 0.25. The demonstration only shows that the metrics work. It is not evidence about VLM or about people. Three conclusions for design follow from it:

1. **Types in images are distinguishable, but with large losses.** Approximately 0.67 out of 0.95 is retained by kNN and 0.39 out of 0.90 by ARI. "Between-images" metrics are sensitive; they can be used to compare construction methods.
2. **Random arrangement of figures dominates.** Redrawing of the same person is recognized in 12–18% of cases at a chance level of 1.7%. It is necessary either to reduce interfering variability (fixed layout, less randomness) or to test in invariant spaces (embeddings, VLM). B3 becomes a mandatory report for each method.
3. **Important design amendment.** Even pixel features distinguish mappings: ARI 0.39 for consistent versus 0.18 for arbitrary. Thus, arbitrary mapping changes not only meaning but also *channel salience*: one trait falls on a highly visible number of figures, another on a weakly visible contrast. Therefore, the comparison "consistent versus arbitrary" conflates semantics with salience.
   - Pure semantic contrast is **"consistent versus inverted"**: channels are the same, only direction changes.
   - H5 is redefined: primary contrast is consistent versus inverted, arbitrary is secondary.
   - Pixel metrics B1–B3 for each scheme are reported as a covariate of "machine salience without semantics".

### More ways to construct the image

| ID | Method | Why |
|---|---|---|
| A1 | Integral procedural scene from superformulas (available) | Main variant |
| A2 | Prototype type plus deviations: picture of the nearest type, smoothly shifted toward the person's profile | Explicit structure "type + individuality"; testing B2 against B6 |
| A3 | Landscape: elevation map where hills are domains, and "weather" (fog, ripples) is anxiety | Another metaphor with the same information; tests whether the result depends on the choice of metaphor |
| A4 | Organism or plant from an L-system: branchiness is E, spines are low A, symmetry, foliage | Infinite variety of forms with deterministic generation |
| A5 | Conventional chart: radar chart or score bars | Non-metaphorical rival: VLMs read charts well (Daswani et al. 2024) |
| A6 | Ablations by channels: only color, only shape (in grayscale), only number and layout | Which visual channel the VLM actually reads |
| A7 | 3D scene: superellipsoids with lighting and CPU rendering | "At least 3D" variant |
| A8 | Answers printed as text in the picture | Separates the cost of the visual channel from the form of presentation (OCR rival) |
| A9 | "Cohort map": 2D map of training people (UMAP) with types, the person marked with a dot | The picture carries the person's position relative to the cohort; bridge to cohort rivals |
| B1–B3 | Glyphs by items: grid, no legend, "constellation" (available) | Item level, control by permutation |
| C1 | LLM writes SVG (available) | Bypassing "text → picture → text" and artist stereotypes |
| C2 | LLM writes p5.js or three.js code, which is rendered locally | Richer than SVG, while deterministic |
| C3 | Image generator by prompt (exploration, synthetic only) | Comparison with "trait collapse" Tong et al. 2026 |
| D1 | Learned encoder (future work) | Upper bound of the channel |

All methods go through the same set of checks: V0–V8 and B1–B7. This allows comparing methods with each other, and not only with text.

### More methods using the picture for prediction

| ID | Method | Analog among competitors |
|---|---|---|
| U1–U5 | No legend, with legend, few-shot, fine-tuned VLM, image + text (present) | — |
| U6 | Image-based neighbor search: image embedding, k nearest training people, prediction — mean of their C responses. Local and cheap | P5 (kNN on responses): whether the image preserves useful neighbors |
| U7 | Prototypes: VLM sees 4 prototype images of types with their mean C profiles and assigns the new image to the nearest one | "By type" prediction from responses (latent profiles) |
| U8 | Pairwise comparison: "which of two people has higher agreement with statement t?" based on two images. Bradley–Terry estimates yield ranks | Directly matches the assignment metric on pairs in the article |
| U9 | Contrastively fine-tuned small encoder (CPU, 96 px): image distances are fitted to target response distances | Learned metric, channel ceiling |
| U10 | Image plus 2–3 text responses | Whether the image complements partial text |

U6 and U9 are computed locally and cost zero. U7 and U8 are VLM calls; their number is set in the pilot.

### What this changes in the hypotheses

- **H5 (refinement before registration).** Primary contrast — MSE of aligned minus MSE of inverted in U1. Arbitrary mapping is secondary. Interpretation condition remains: readability V2 (r ≥ 0.5).
- **H7 (new, exploratory).** Images of different psychotypes are distinguishable for VLM. Criteria:
  - in B4 accuracy above chance (lower bound > 1/3);
  - in B5 ARI above zero;
  - retention by B2 is reported relative to pixel features and profile ceiling.
- **H8 (new, exploratory).** Image-based neighbor search (U6) is not better than kNN on responses (P5). Criterion: upper bound of the difference MSE(U6) − MSE(P5) > 0 or interval within ±0.02.

## v0.3. Rich procedural forms: gloss, fur, 2D and 3D

Prototype — `prototypes/rich_render.py`. Examples: `prototypes/rich-examples.png` (4 synthetic profiles × 3D/3D/2.5D/2D) and `prototypes/rich-nuisance.png` (one profile at three levels of nuisance noise; aligned and inverted mappings). Rendering runs on CPU via numpy, about 0.3 s per 192 px image. 100 thousand images will take approximately 8 hours.

### Layer-wise generation methods

| Layer | Method | What it provides |
|---|---|---|
| 2D Geometry | Closed Fourier contour: r(θ) = 1 + a·cos(kθ) + Σ_h c_h cos(hθ + φ_h), c_h ~ 1/h^p | k — number of symmetry axes, p — smoothness (fast harmonic decay = smooth, slow = jagged). Shape is unpredictable but always smooth and closed |
| 2D/3D Geometry | Superformula and 3D superformula of Gielis (spherical product of two superformulas) | Separate axes by azimuth (m1) and by latitude (m2); n1 — from star and spikes to sphere; n2 and n3 — convexity or concavity; different scales along axes give elongation |
| 3D Geometry | Distance field (SDF) + smooth space deformation: q ← q + A·sin(f·q.yzx + φ) | Smooth "unpredictability": A and f set roughness, phases φ — interfering noise |
| Overlap | Smooth union (log-sum-exp smin, like metaballs) with strength k | Small k — figures lie on top of each other with a clear boundary; large — merge into a single body |
| Composition | Number of figures, positions, depth, overlap order, scale | Scene density and figure size |
| Material: gloss | Blinn–Phong: glossiness exponent 8…250, highlight intensity, Fresnel edge | From matte plastic to varnish and wet stone |
| Material: fur | Strands along projected surface normal: length, density, curl, light tips; for fur, soft lighting with coverage | Woolly figures with a fluffy silhouette |
| Partial material | Mask from smooth sine noise on surface; its threshold sets the fur fraction | Figures partially glossy, partially woolly, boundary is smooth |
| Color | Quilez cosine palettes: a + b·cos(2π(c·t + d)); t depends on normal, relief height, and noise | Smooth multicolor. a — lightness, b — saturation and contrast, c — color variety, d — hue phase (warm or cold gamut) |
| 2.5D | Height as square root of distance transform inside 2D contour, normals from gradient, same lighting | Volumetric gloss on flat figures |
| Background | Gradient of the same palette, background lightness | Overall scene tone |

Further possible, without changing experiment statistics:
- physically correct lighting (GGX, Ward) and iridization (thin film);
- fur via layered shells (shell texturing);
- gyroid and other implicit surfaces, L-systems;
- rendering in Blender (`bpy`), if it appears in the environment.

### Separation of signal and interfering noise

Each image is a deterministic function of two inputs: (profile, grain).

**Signal** — fixed mapping. One feature feeds several visual channels: redundancy improves readability, while ablations show which channel works.

| Feature | Channels in consistent mapping |
|---|---|
| A | roundness (n1 ↑), proportion of fur ↑, fusion strength ↑ |
| E | number of figures ↑, gloss ↑, lightness and saturation ↑, warm palette, figure size ↓ (there are more of them) |
| ES | smoothness (amplitude and frequency of deformation ↓), light background |
| O | number of symmetry axes m1 and m2 ↑, color variety (c) ↑ |
| Extremity | palette contrast |
| Agreement | size and scatter across the scene |

**Nuisance noise** — everything else:
- positions, rotations, deformation phases and material masks, hue of each figure;
- scatter of parameters of an individual figure around the signal mean, its amplitude is set by the noise level ν.

For the viewer, the picture is "unpredictable", but with the same seed it is reproduced bit for bit.

**Noise level ν ∈ {0.1; 0.5; 0.95} — experimental factor.** On `rich-nuisance.png` it is visible: at ν = 0.1 figures of the same profile are almost identical, at ν = 0.95 they differ strongly. Predictions:
- recognition upon redrawing (B3) and VLM accuracy decrease with increasing ν;
- if VLM relies on meaning, the contrast "consistent versus inverted" does not depend on ν. This is tested through the interaction of mapping and ν.

### Variant by items in a rich scene

20 figures — one per history item.
- **Who the figure is.** The item is recognized by the "look" of the figure: fixed symmetry axes m1 and basic hue are assigned to the item.
- **What the person answered.** The answer 1–5 is encoded by material (gloss or fur) and roundness.

Positions are random, so the model must recognize the item by look, not by location. The main control of the article — permutation within domain and key — is applicable to this variant.

### What is visible on the prototype and what to fix before registration

1. In 3D, the symmetry axes of the superformula at n2 = n3 = 1.7 are read poorly: figures look like rounded stones. In 2D, stars with k rays are clearly visible. It is necessary to increase the contrast of n2 and n3 in 3D or read the axes from the 2D variant.
2. At low ES, deformation breaks 3D figures into small fragments, and the area of figures decreases. Area becomes a confounding carrier of ES. Area normalization is needed: the scale is selected so that the proportion of figures in the frame does not depend on ES. Otherwise, the channels are mixed.
3. The number of figures and their size are both related to E. Let this remain an intentional redundancy, but the "quantity only" ablation is mandatory.
4. The salience of channels differs: fur and color are more visible than m2. Therefore, the primary contrast is consistent versus inverted (the channels are the same). Pixel metrics B1–B3 are reported for each scheme (see v0.2).

### Additional checks for rich pictures

- **R1. Empty and overcrowded frames.** The proportion of figure pixels across profiles and renderings lies in [0.08; 0.85]; its distributions for aligned and inverted cases coincide (Kolmogorov–Smirnov, p > 0.05 on 1,000 synthetic profiles).
- **R2. Channel ablations.** Geometry only (gray matte), material only (spheres of identical shape), color only (color fields), composition only (identical circles). For each ablation, V2, B1, and B2 are computed.
- **R3. Rendering stability.** Changing resolution (128 and 256 px) and JPEG compression do not alter metrics B1–B3 more than redrawing with new noise at ν = 0.1.

## v0.4. What VLMs actually see, encoding ladder, generation via a fine-tuned model, placement in the article

### 1. Which visual features VLMs actually see: perception pilot

**Why a pilot.** Not every rendering parameter is visible to the model. Rahmanzadehgervi et al. 2024 showed that VLMs err in counting overlapping figures and in fine geometry. Therefore, before selecting renderings, it is necessary to measure which channels are distinguishable. The pilot uses only synthetic images; no human data are involved.

**Design** (`prototypes/perception_pilot.py`):
- 13 visual channels: number of figures, roundness, number of rays, irregularity, gloss, fur, lightness, saturation, color diversity, warmth, size, merging, background;
- 5 levels per channel, 2 modes (3D, 2.5D), 2 arrangement seeds — totaling 260 images at 256 px;
- two host VLMs that accept images on Adaption: `qwen3.5-397b` (`reasoning_effort=none`) and `gemma-4-31b-it`. Models `glm-5.2` and `deepseek-v4-flash` reject images (400).

**Metric.** The VLM evaluates all 13 properties of each image (JSON). A matrix "modified channel × evaluated property" is constructed; each cell contains the Spearman correlation with the level.
- Diagonal — channel visibility.
- Off-diagonal — bleed: the model confuses one channel with another.

Result is in `prototypes/perception-pilot.json`.

**Channel selection rule** (fixed prior to H5 registration). Only channels meeting the following criteria are included in the main article's renderings:
- diagonal ≥ 0.6 for both VLMs in at least one mode;
- absolute bleed < 0.4.

Currently, nothing is excluded. Exclusion is part of the article: a three-stage screening (perception → readability and discriminability → prediction) with a full table for all channels and methods, including those dropped (user decision 2026-12-04; manuscript §3.7).

**What is already visible on the contact sheets** (`perception-sheet-3d.png`, `perception-sheet-25d.png`). The 3D render itself hardly changes roundness and the number of rays: the superformula yields rounded stones. In 2.5D, stars are clearly visible, while irregularity is barely noticeable. Stimulus strength is part of the result, therefore V1 (decodability by pixels, without VLM) is reported separately.

### 2. Encoding ladder: from simple to complex, from different domains

Prototype — `prototypes/ladder_render.py`, example — `prototypes/ladder-examples.png`. All levels receive the same 6 profile numbers, therefore they can be compared with each other on identical information.

| Level | Encoding | Domain and ready-made method | Why VLM should see this | Semantics |
|---|---|---|---|---|
| L0 | Numbers as text on an image | Control: OCR | VLMs can read text | Explicit |
| L1a | Bar chart | Data visualization: Cleveland & McGill 1984 — position on a common scale is read most accurately | VLMs read charts (ChartQA, Masry et al. 2022; Daswani et al. 2024) | No |
| L1b | Radar (star) chart | Classic multidimensional glyph | Area and shape of the polygon | No |
| L2a | Chernoff face | Statistics: Chernoff 1973. Smile ← A, anxiety eyebrows ← ES, eye openness ← E, hairstyle complexity ← O | VLMs recognize facial expressions well | Emotional: facial expression |
| L2b | Andrews curve | Statistics: Andrews 1972, f(t) = x1/√2 + x2 sin t + x3 cos t + … | Shape of the curve; a permuted profile yields a different curve | No |
| L3 | Color field | Color psychology: Valdez & Mehrabian 1994 (PAD by lightness and saturation); Jonauskaite et al. 2020 | VLMs reliably distinguish colors | Emotional |
| L4 | Single shape on the bouba/kiki axis | Cross-modal correspondences: Köhler; Ćwiek et al. 2022; Bar & Neta 2006 | Sharp vs. round is a coarse distinction | Yes, but controversial for VLMs (Alper 2023 vs. Kouwenhoven 2025) |
| L5 | Composition: balance, density, complexity | Art psychology: Arnheim 1954 (unstable balance — tension); Berlyne 1971 (complexity and arousal) | Density and shift of the center of mass | Yes |
| L6 | Rich procedural scene (v0.3) | Computer graphics: Gielis superformula 2003, SDF, Blinn 1977 lighting, fur by Kajiya & Kay 1989 | Only channels that passed the pilot | Combined |
| L7 | Image defined by a fine-tuned model (below) | Machine learning | — | Learned |

Non-metaphorical levels L0, L1 and L2b are the ceiling of "reading". Semantic levels L2a, L3, L4 and L5 test whether meaning helps. L6 and L7 are combined. For each level, consistent and inverted mappings are constructed. For L0 and L1, inversion makes no sense; rearranged labels are used instead.

All links in this table that are not in `references-verified.md` are checked in task 1 of the plan before citation: Cleveland & McGill 1984, Masry et al. 2022, Andrews 1972, Arnheim 1954, Berlyne 1971, Gielis 2003, Blinn 1977, Kajiya & Kay 1989, Köhler.

### 3. Generation via a fine-tuned model: human text → image parameters → render

There is a limitation. The Adaption documentation warns that multimodal context makes the dataset unsuitable for fine-tuning (documentation check 2026-12-04, file `adaption-docs-check.md` in git history). Therefore, the generator is built as a **text** model that outputs a vector of visual parameters. The image is then drawn by a deterministic renderer. Fine-tuning on images is not required.

- **G1. Distillation of the "predicted human portrait"**. The LLM is fine-tuned on 2,000 training people: input is 20 history answers, output is JSON of render parameters computed from the **full** human profile (all 50 items, including C). This means the model must itself infer invisible traits and "draw" them. Training is textual, via Adaption (Qwen3-4B-Base, recipe R3). Comparison:
  - direct text prediction by the same model (R3);
  - VLM prediction from image G1.
  The difference between them is the cost of the visual bottleneck.
- **G2. Embedding and algorithmic transformation**. History text → embedding (Qwen3-Embedding-0.6B or hidden state of model R3) → linear mapping to 50 items: ridge or CCA, trained on the cohort → render parameters via a fixed mapping. This is exactly "text input → embedding → algorithmically to image". Everything is local and free.
- **G3. Machine-consistent mapping (exploratory)**. Matrix W "profile → visual parameters" is tuned by a black box (CMA-ES). The goal is for images of different people to be maximally distinguishable to a local visual encoder (SigLIP/CLIP; RSA from B1). Then we compare the found W with psychological norms: does "machine-convenient" coincide with "human-meaningful"? This is a separate interesting result.
- **G4. Fine-tuned VLM-reader (U4)**. Complete preflight multimodal SFT on Adaption up to the estimate. If the path is closed, use local LoRA of a small VLM (SmolVLM 256M/500M) on CPU with a time-based stopping rule. If this also fails, H6 is not tested.

### 4. How to embed into the article

Section "Visual Channel" (900–1,300 words) after the main results. Four elements:

1. **Figure V-1. Perception Matrix** (pilot): which channels VLMs see and which they confuse. This is an independent and easily verifiable result.
2. **Figure V-2. Ladder L0–L7** on three synthetic profiles.
3. **Table V-1.** For each ladder level: V1 (pixels), V2 (readability with legend), B1 and B2 (distinguishability of psychotypes), MSE in U1, contrast "consistent − inverted" with interval, N* relative to ridge.
4. **Rows on the overall cohort curve (main figure of the article):** L1 (best reading), L6 (best semantic scene), and G1 (generation).

The conclusion is formulated through levels. For example: "VLMs read graphs almost like text; semantics of shapes and colors does not / does provide advantage X; the image adds / does not add information to the text; generation via a text model loses Y". Technical rendering details are in the appendix.

## Data

- IPIP‑FFM: training 2,000 people IPIP‑4 (tuning, few-shot examples, SFT) and test IPIP‑5 (confirmation).
- Synthetic profiles sampled from the factor model of training people: V0–V3, V6, V8.
- No new participants and no human ratings of images.

## Target Publication

Section of the main article (user decision).

## Expected Results

- **Positive.** In U1, MSE is ordered "consistent < arbitrary < inverted", and gaps narrow in U3 and U4. This means VLMs rely on cross-modal correspondences as prior knowledge.
- **Null.** All three mappings in U1 are identical. The image works as a cipher, and semantics are not used. This is also a result: it is consistent with Kouwenhoven et al. 2025.
- **Expected by channel.** The image is no more accurate than text and no more accurate than ridge on the same numbers. Losses mainly occur in reading (V2), not in drawing (V1).
- **Generative branch B1.** The LLM artist adds a stereotype: in V8, shift C is greater than the empirical slope.

## Risks

- **Weak justification of mapping for O and for 3D.** We state it as an assumption and check via V3.
- **VLMs poorly perceive fine geometry.** Parameters are encoded coarsely; fine distinctions are not used. V2 will show this.
- **Correlated traits.** Arbitrary mapping must truly differ from consistent mapping, hence random signs and check |r| < 0.1.
- **Cost of calls with images.** On the order of 10–20 thousand calls with images. We first measure cost in the pilot; limit is 1,500 USD (plan).
- **Ethics.** The image does not diagnose a person; it is a cipher of their own responses. In the text, we do not use "personality portrait" without quotation marks and a caveat.

## Feasibility

The generator runs on CPU, seconds per image. Host VLMs on Adaption need to be checked: whether qwen3.5‑397b and gemma‑4‑31b‑it accept images. The fine-tuned VLM is evaluated locally; the stopping rule is in task 11 of the plan.

## Boundaries

- Real photos of people, drawings by people themselves, projective tests, and aesthetic preferences are not studied.
- There is no human validation of images.
- There is no encoding optimization (D).
- The image generator (C2) produces only synthetic data or anonymous scores and only upon user request.

## Next Step

After approval, update tasks 9–11 and H5–H6 in [[text-vs-cohort-plan]]:
- three mappings and the order of mappings as the main hypothesis;
- modes U1–U5;
- ladder V0–V8;
- branch C1 as exploratory.
