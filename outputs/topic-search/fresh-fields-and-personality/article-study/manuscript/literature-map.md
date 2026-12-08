---
title: "Preprint Literature Map: What We Cite and How We Use It"
type: reference-map
updated: 2026-12-06
bib: "manuscript/references-preprint-v3.bib (24 verified entries) + 2 new ones below; audit — references-preprint-v3-audit.md"
scope: "Matrix 'experiment × article' per plan v3–v3.13, protocols and reviews dated 2026-12-04; no claims about articles from memory"
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Literature Map

## 0. How to Read

**Verification Status** (bibliography): ✔ — verified (Crossref/OpenAlex/arXiv/publisher); ◐ — partially; ○ — entry exists only in review/protocol, bibliography not verified for .bib.

**Notes on Links.**
- "(interpretation)" — link proposed by this map, not explicitly present in sources.
- "(verify)" — fact about article taken from secondary summary, abstract, or contradicts another entry; check against PDF before citing.
- No note — link or fact directly recorded in one of the sources below.

**Link Types.** **motivation** — their result explains why the experiment; **benchmark** — we replicate their published result; **competitor** — we implement their method as a competitor; **method** — we take their procedure or code; **metric** — we take their indicator; **counterposition** — their claim that the experiment may refute; **data** — their corpus or instrument; **limitation** — their result narrows our conclusion or generalizability.

**Sources of Claims About Articles** (in parentheses in rows):
[NR] `manuscript/novelty-review.md` (including amendment after re-verification); [GAP] `manuscript/reviews/2026-12-04-gap.md`; [PM] `…-premortem.md`; [RG] `…-rigor.md`; [CL] `…-clustering-search.md`; [PA] `prior-art-audit.md` — **audit of another (removed) experiment on text selection; its conclusions do not transfer to the article, only work descriptions are taken from there**; [RV] `references-verified.md`; [v319] `manuscript/references-v319-additions.md`; [AU] `references-preprint-v3-audit.md` (metadata only, not content); [v3 §…], [v3.x] — plan and amendments `input/ideas/text-vs-cohort-plan-v3*.md`; [EX] `input/ideas/text-vs-cohort-experiments.md`; [PR‑pilot], [PR‑R3], [PR‑R7], [PR‑T5], [PR‑VM1] — protocols `adapter-identity-*-protocol.md`; [E11] `e11-platonic-kernel.md` (our exploration result).

**Two known forks in the facts about Ahn et al. (IMS)** — apply everywhere below:
1. Ridge according to the person record "15.35 % vs 5.28 % de‑centered R² on Twin (9.00 % vs 4.44 % on Megastudy)": [GAP] finds this in v2 (Results §2, SI 1.1.7); amendment [NR] after re‑verification did not find 15.35 % (only 5.28 % was found for LLM). **(verify)** before citing the number; the direction "ridge stronger than LLM" in [GAP] and [PM] is recorded as established.
2. "Fine‑tuning reduces the signal from 5.67 to 0.52" — **not found** in the text [NR, amendment], not used in the manuscript. Only the qualitative statement of the abstract remains: fine‑tuned models recover the "person × item" signal worse than the original ones.

---

## 1. Keys and verification statuses

### 1a. .bib records (basis — previous table; column "Where used" expanded with experiment codes, details — §2, by articles — §3)

| Work | Key | Role in the article | Where used |
|---|---|---|---|
| Huh, Cheung, Wang, Isola 2024, *Position: The Platonic Representation Hypothesis*, ICML (PMLR 235) ✔ | huh2024platonic | Theoretical framework: convergence of representations to a model of reality | E11a, E11b, E11c, E11d, E11e/H18, E10 (interpret.), H17, H14, H15, V‑M2‑lite (argument to preserve the image channel); §1, §4.5, §6 |
| Dawid & LeCun 2024, *Introduction to latent variable energy-based models: a path toward autonomous machine intelligence*, J. Stat. Mech. (doi 10.1088/1742-5468/ad292b) ✔ (OpenAlex) | dawid2024lecun | Counter‑position to PRH: text does not provide a full world model; JEPA | H17, H18/E11e, H14, H15, T5‑series (interpret.); §6 |
| Assran et al. 2023, I‑JEPA, CVPR (doi 10.1109/CVPR52729.2023.01499) ✔ (OpenAlex) | assran2023ijepa | Visual model without language — third reader of the image | E11e / H18 |
| Abdurahman, Vu, Zou, Ungar, Bhatia 2024 (online 2023), JPSP ✔ | abdurahman2024deep | Competitor without a cohort (item embeddings); positive control in their mode | H9‑b, E2/R7 (metric r, positive control), T0, S1p, negative control, E11a (same embeddings), T1 (adapter interpretation), IPIP‑5 (verify archive); §4.1 |
| Holtdirk et al. 2026, arXiv 2606.09351 ✔ | holtdirk2026imputation | LLM imputation with examples in context — our R5‑icl | R5‑icl/H12, R5, H1/H1+, S1p, N\*/H4, H16, E2 (missing competitors MICE/TabPFN); §1, §2 |
| Holtdirk et al. 2025, KONVENS (arXiv 2509.25063) ◐ | holtdirk2025convenience | Related work on LLM respondents | N\*/H4 (boundary), H16, T2/R3, T5; §2 |
| Suh et al. 2026, *Graph-Based Alternatives to LLMs for Human Simulation*, ACL (GEMS) ✔ | suh2026graph | Benchmark: fine-tuned 7–8B vs. matrix factorization | B4, T5/H11, T2/R3, H1, P6, option accuracy metric, H9 (Setting 3), H14, N*, S1p, IPIP‑5 (design); §2 |
| Li et al. 2026, Aplaud, arXiv 2609.04738 ✔ | li2026aplaud | Personalized PEFT better than general — testing | T1, B5, E6, T5, C (no control), P6 (CF "not applicable"), T2, H14 |
| Tan et al. 2024, OPPU, EMNLP ✔ | tan2024democratizing | Personalized PEFT (original method) | T1, E6, B5, T5 (why not OPPU); §2 |
| Ahn, Mao, Lee 2026, *Item-Mean Surrogates…*, arXiv 2608.29455 ✔ | ahn2026itemmean | Item means ≥ LLM surrogates; motivation for L/D decomposition | B1, P1, P4, L/D, H10, H15, H1/H1+, H2b, H4, C/C̃, S1p, negative control, E1, T1, T2, T5/H11c, R5, E8, H14, H16, H17, E11c, E11d, V‑M2‑lite (interpretation), IPIP‑5 (design); §1 |
| Toubia et al. 2025, Twin‑2K‑500, Marketing Science ✔ | toubia2025twin | Corpus of digital surrogates (transfer, not keeping up) | E8 (Twin), B1, B4, B8, T1, T5; §2, §6 limitations |
| Park et al. 2024, *Generative Agent Simulations of 1.000 People* (v1) ✔ | park2024generative | LLM simulation of people | R5, B8, L/D, H10, E10/E11a (verify version v4); §1, §2 |
| Mõttus et al. 2017, personality nuances, JPSP ✔ | mottus2017nuances | Item-level information (pairing) | C/C̄/C̃, E1 (N1/N2), P2, B3, T1, E8, H15 (interpretation); §1, C̄ |
| Goldberg 1992, Big Five markers ✔ | goldberg1992markers | IPIP‑50 instrument | all IPIP experiments, IPIP‑5, E1, E11a; §3.1 |
| Elleman et al. 2020 ✔ | elleman2020biscuit | Predictive value of items/nuances | P4, P5, P7, E2; §2 |
| Grimmond, Brown, Hawkins 2025, PNAS ✔ | grimmond2025response | Response style predicts latent domain | PS, PS+P4, B2, C/C̃, E1 (interpretation), target rotation (interpretation), V‑M1, T1, IPIP‑5 and leakage (same archive) |
| Austin et al. 2006 ✔ | austin2006response | Response style (extremity) | PS, V‑M1/H13, C, T1 |
| Gerlach et al. 2018, Nat Hum Behav ✔ | gerlach2018robust | Personality types (clusters) — motivation for V‑M1 | H13/V‑M1, V‑M2, B10 |
| Freudenstein et al. 2019; Gerlach et al. 2019 (reply) ✔ | freudenstein2019four; gerlach2019reply | Debate on types | H13, B10, §4.3 |
| Katahira 2020, Frontiers in Big Data ✔ | katahira2020commentary | Critique of types | H13, B10 |
| Henry et al. 2022, HEXACO‑100 retest ✔ | henry2022hexaco | External retest corpus (not keeping up) | E8/D′, T1 (retest), B3, B8, IPIP‑5 (D′), leakage; §6 limitations |
| Henry & Mõttus 2025, 100NP, PsyArXiv ✔; OSF data 2021 ✔ | henry2025nuances; henry2021nuancesdata | External replication corpus (not keeping up) | E8/D′, T1 (retest +0.055), E6, R5 (100NP), B3, B8, IPIP‑5 (D′); §6 |
| Mazumder, Hastie, Tibshirani 2010, JMLR ✔ | mazumder2010spectral | Soft‑impute (P6) | P6/R7, B4; §3.3 |
| Holm 1979, Scand J Stat ◐ | holm1979simple | Amendment for multiplicity | H1+, H2b, H3/S1p, H10, H12a, IPIP‑5 (family X); §3.7 |
| Cheng, Liu, Yau, Ré 2026, *Plato's Key*, Hazy Research blog (Stanford), 25.11.2026 ✔ (primary source — post; paper and official code not found) | cheng2026platoskey | Functional check of PRH: one rotation + scale between frozen LLMs transfers the fact "key" | E11f (basis and procedure), E11a, E11c, H17; §2.23a |
| Murphy & Brostow 2026, *The PRH in Jacobian‑Space…*, arXiv 2611.33304v1 ✔ | murphy2026jacobian | Convergence "how models act on representations" (J‑space), language ↔ vision by one rotation | E11f (text↔image), E11e/H18, E11d; §2.23a |
| Balestriero & LeCun 2026, *Proving and Improving the PRH with JEPAs*, arXiv 2610.39302v1 ✔ | balestriero2026jepaprh | Theorem: JEPA converge up to rotation under "good views"; next‑token — "bad views" | H17, H18/E11e, E11f (LLM↔I‑JEPA); §2.23a |
| Koepke, Zverev, Ginosar, Efros 2026, *Back into Plato's Cave*, arXiv 2604.18572v3 ✔ | koepke2026platocave | Critique of PRH: mutual‑kNN on 1,024 pairs captures only coarse structure | E11a, E11b, E11e/H18, E11d, H17; §2.23a |
| Doshi et al. 2026, *A theory of platonic representations in language models*, arXiv 2610.07168v1 ✔ | doshi2026platonictheory | Theory: similarity (neighborhood geometry) ≠ alignment (common coordinates) | E11f (meaning of "rotation"), E11a/E11b (layer selection), H17; §2.23a |
| LeCun 2022, *A Path Towards Autonomous Machine Intelligence*, v0.9.2 ✔ text (OpenReview copy in Wayback; §8.2.2 p. 45, §8.3.1 p. 46) [v319] | lecun2022path | JEPA position: common sense is not represented in text; separately, scaling is insufficient (other reasons) | H17; §1 (two separate phrases), §2, §4.5, §6.2 |
| Cronbach 1955, Psych. Bull. 52(3) ✔ meta, ◐ content [v319] | cronbach1955processes | Accuracy components: elevation, differential elevation, stereotype, differential accuracy | L/D, contrast C; §3 (L ≈ normative accuracy, C ≈ differential accuracy) |
| Cronbach 1953, Psych. Bull. 50(6) ✔ meta, ◐ content [v319] | cronbach1953profiles | Profile similarity (in .bib, not yet cited in text) | L/D (reserve) |
| Furr 2008, J. Pers. 76(5) ✔ meta, ✔ abstract [v319] | furr2008profile | Normativity and distinctiveness of profiles | L/D, C; §3 |
| Biesanz 2010, MBR 45(5) ✔ meta, ✔ abstract [v319] | biesanz2010social | SAM: normative and distinctive accuracy | L/D, C (distinctive accuracy); §3 |
| Argyle et al. 2023, Pol. Anal. 31(3) ✔ meta, ✔ abstract [v319] | argyle2023silicon | "Silicon samples", algorithmic fidelity (positive stance) | R5; §1 |
| Bisbee et al. 2024, Pol. Anal. 32(4) ✔ meta, ✔ abstract [v319] | bisbee2024synthetic | Critique: means are close, spread is lower, dependence on prompt | R5, L/D; §1, §2, §6.4 (Prompt sensitivity) |
| Santurkar et al. 2023, ICML (PMLR 202) ✔ meta, ✔ abstract [v319] | santurkar2023opinions | Critique: LM opinions diverge from 60 US groups | R5; §1, §2 |
| Dominguez-Olmedo et al. 2024, NeurIPS 37 ✔ meta, ✔ abstract [v319] | dominguezolmedo2024questioning | Critique: order and option label biases | R5; §1, §2, §6.4 |
| Wang, Morgenstern, Dickerson 2025, NMI 7(3) ✔ meta, ✔ abstract [v319] | wang2025misportray | Critique: LLMs distort and flatten groups | R5; §1, §2 |
| Boelaert et al. 2025, SMR 54(3) ✔ meta, ✔ abstract [v319] | boelaert2025machinebias | Critique: "machine bias", low variance | R5; §2, §6.4 |
| Cummins 2026, AMPPS 9(3) ✔ meta, ✔ abstract [v319] | cummins2026flexibility | Critique: analytical flexibility of silicon samples | R5; §2, §6.4 |
| Kim & Lee 2026, Sociological Methodology (online first; arXiv 2305.09620v4) ✔ meta, ✔ text [v319] | kim2026augmented | Question and respondent embeddings vs MF/MICE (imputation: AUC slightly higher than MF) | P6, H9, R5‑icl; §2 |
| Rosenbusch et al. 2020, Psych. Methods 25(3) ✔ meta, ✔ abstract [v319] | rosenbusch2020semantic | Semantic overlap of scales via LSA (weak precedent) | E11a; §2 |
| Wulff & Mata 2025, NHB 9(5) ✔ meta, ✔ text [v319] | wulff2025incommensurability | IPIP item embeddings predict correlations without sign (r ≈ .64/.63) | E11a; §2, §4.5, §6.2 |
| Hommel & Arslan 2025, SurveyBot3000, AMPPS 8(4) ✔ meta, ✔ abstract, ✔ preprint text [v319] | hommel2025surveybot | Direct precedent E11: item correlations from text (.59–.71; scales .84–.89; SBERT .19–.33); few negative cosines for SBERT | E11a, E11 (key), E11 (judgments); §2, §4.5, §6.2 |

**New entries for .bib** (added): dawid2024lecun, assran2023ijepa; 2026-12-05 — cheng2026platoskey, murphy2026jacobian, balestriero2026jepaprh, koepke2026platocave, doshi2026platonictheory, lecun2022path (◐, metadata only); 2026-12-06 [v319] — 16 entries above marked [v319] (source — `references-v319-additions.md`); lecun2022path verified against the text.

### 1b. Works outside .bib already used in experiments

Metadata — from [RV] (DOIs verified via Crossref/OpenAlex/arXiv on December 4) or from review/protocol only (○). "Content opened" — what exactly was unsealed.

| Work | Metadata status | Content opened | Where used |
|---|---|---|---|
| Mõttus et al. 2019, JPSP 117(4), doi 10.1037/pspp0000202 | ✔ [RV] | peer-reviewed version, Table 3 [NR] | C, B3, T1 (retest), E8, E1 |
| Seeboth & Mõttus 2018, EJP, doi 10.1002/per.2147 | ✔ [RV] | only the "what we take" line [RV] | P2 vs P4 (interpret.) |
| Stewart et al. 2022, J Personality, doi 10.1111/jopy.12660 | ✔ [RV] | only the line [RV] | P2 vs P4 (interpret.) |
| Baumgartner & Steenkamp 2001, JMR | ✔ [RV] | only the line [RV] | PS, C |
| Soto et al. 2008, JPSP (agreement in BFI) | ✔ [RV] | only the line [RV] | PS (interpret.), T1/Twin (interpret.) |
| Van Vaerenbergh & Thomas 2013, IJPOR | ✔ [RV] | only the line [RV] | PS, C |
| John & Srivastava 1999 (BFI‑44) | ◐ book details not verified [RV] | — | E8 (Twin), T1 |
| Lee & Ashton 2018, HEXACO‑100 | ✔ [RV] | — | E8 (HEXACO) |
| Schafer & Graham 2002, Psych Methods | ✔ [RV] | only the line [RV] | P4 (imputation framework), R5‑icl |
| Stekhoven & Bühlmann 2012, MissForest | ✔ [RV] | only the line [RV] | P7 (interpret.), gap |
| Argyle et al. 2023, Political Analysis | ✔ [RV] → in .bib as argyle2023silicon (§1a) | only the line [RV] | R5 |
| Bisbee et al. 2024, Political Analysis | ✔ [RV] → in .bib as bisbee2024synthetic (§1a) | only the line [RV] | R5 (robustness), L/D, R5‑cal, C̃, H15 (interpret.) |
| Binz et al. 2025 (Centaur), Nature | ✔ [RV] | only abstract, discarded as analog [NR] | T2/T5 (class of amortized models) |
| Serapio‑García et al. 2025, Nat Mach Intell | ✔ [RV] | only the line [RV] | R5 (domain boundary) |
| Abdurahman et al. 2024, PNAS Nexus (risks of LLM respondents) | ✔ [RV]; when cited together with JPSP — labels 2024a/b [AU] | only the line [RV] | R5 |
| Sui, Malla, Choi, Choi 2026 (LINEUP), arXiv 2610.02353v1 | ○ | HTML, §3.3, App. B [NR, GAP] | C, E1, T1, T5‑perm, negative control, E11c, B6 |
| Xu et al. 2026 (VISTA), arXiv 2610.23702v1 | ○ | HTML, Tables 4–5, RQ3 [NR, GAP] | C, T1, T5, H16, N\*, B7 |
| Kim & Lee, *AI‑Augmented Surveys*, arXiv 2305.09620v4 | ○ → in .bib as kim2026augmented (§1a) | [GAP] | P6, T0, H9, R5‑icl, T5, S1p, H16, E11a |
| Di Cursi et al., arXiv 2611.16586v1 (rejected) | ○ | [GAP] | P0, R5/H2b |
| Lehtonen & Buder‑Gröndahl, arXiv 2610.29645 (rejected) | ○ | [GAP] | H9‑a |
| Vu, Abdurahman, Bhatia, Ungar 2020, Findings EMNLP (rejected) | ○ | full text [NR] | T0, H9 (boundary) |
| Asendorpf 2003, EJP, doi 10.1002/per.492 | ○ | abstract [CL] | V‑M1/H13 |
| Kerber, Roth, Herzberg 2021, PLOS ONE | ○ | full text [CL] | V‑M1/H13 |
| Ghahramani & Jordan 1993, NIPS 6 | ○ | [CL] | V‑M1 (method (a)) |
| Vermunt et al. 2008; Si & Reiter 2013; Vidotto et al. 2015 | ○ | abstracts [CL] | V‑M1 (limitation) |
| Casella et al. 2024, Front Psychol | ○ | text, numbers in Figs. 4–5 [CL] | P5, P7, V‑M1 |
| Xu et al. 2020, BMC Med Res Methodol 20:42 | ○ | [CL] | V‑M1 (context) |
| Sarwar et al. 2002 | ○ | **primary text not open** [CL] | V‑M1 (verify) |
| Chernoff 1973, JASA | ○ | [CL] | V‑M2/V‑M2‑lite, E11e |
| Morris, Ebert, Rheingans 2000; Fuchs et al. 2017 | ○ | abstracts [CL] | V‑M2‑lite |
| SuperTML (arXiv 1903.06246); IGTD (Zhu et al. 2021); Medeiros Neto et al. 2023 | ○ | abstracts [CL] | V‑M2‑lite |
| Daswani et al. 2024, arXiv 2410.02637 | ○ | [CL] | V‑M2‑lite, E11e |
| Hegselmann et al. 2023 (TabLLM), AISTATS | ○ | abstract [CL] | V‑M2, R5‑icl, H16, N\* |
| Rahmanzadehgervi et al. 2024, arXiv 2407.06581 | ○ | [CL] | V‑M2‑lite, E11e |
| Cleveland & McGill; Valdez & Mehrabian; Ćwiek | ○ (named without bibliographic details) [EX §5, RG] | not opened | B11–B13 (only with V‑M2) |
| Meta‑LoRA (arXiv 2608.12389, App. E); WASP (arXiv 2611.30134, A.2) | ○ | section references [PR‑pilot] | C, T1 |
| Deng, Ye, Candogan, arXiv 2608.20344v2 | ○ | §§4–5 [PR‑pilot] | T1 (pilot, Twin W4), E8 |
| Stability of response style, PMC8850762 (authors not named in protocol) | ○ | [PR‑pilot] | PS, T1, C |
| Arterberry et al. 2014 (PMC4236721) | ○ | Table 2 [PA] — audit of another experiment | E8 (G‑decomposition), C, B3 (interpretation) |
| Brockbank, Gerstenberg, Fan, Hawkins, CogSci 2025 | ○ | Experiment 2 [PA]; archive pinned [PR‑pilot] | E8/Twin (data archive), T1 (pilot) |
| LeCun 2022, *A Path Towards Autonomous Machine Intelligence* | ◐ (moved to §1a as lecun2022path; Semantic Scholar metadata, not found in OpenAlex) | not opened | H17 (formulation of position in v3.12) |

---

## 2. "Experiment × Article" Matrix

One row — one pair. Format of "What connects": **their claim** → **what we do** → **which outcome will support / refute them**.

### 2.1. IPIP‑5: sealed sample, separate access, S‑dup, reserve (v3 §6, v3.1, v3.6 §4, v3.11)

| Article | Type | What connects |
|---|---|---|
| Goldberg 1992 | data | IPIP markers — the IPIP‑50 instrument for all blocks IPIP‑1…5 [RV]. All confirming verdicts refer to this instrument and to one online population (US 50 %, GB 7 %, CA 6 %) [PM §0]. |
| Grimmond 2025 | limitation | Their model is built on the same Open Psychometrics IPIP BF‑50 archive (1.000 + 2 × 1.000 people) [NR §2.4, GAP]. The archive is public and already used in literature → the "sealedness" of IPIP‑5 is procedural; host models could have seen the archive during pretraining (v3.1 §5). We do not test the overlap of their samples with IPIP‑5 (interpretation). |
| Abdurahman 2024 (JPSP) | limitation | Study 3 — IPIP, more than 3,000 people [GAP]. Whether this is the same IPIP‑FFM archive — (to verify). If it is the same, this is a second example of publications on our archive. |
| Ahn 2026 (IMS) | motivation (design) | IMS has four sets without repetitions of the same design [NR §3]. Our basis is a pre‑registered confirmation on a non‑overlapping block. This is stronger by design, but not by transferability: IPIP‑1…5 — one population [GAP §6]. |
| Suh 2026 (GEMS) | motivation (design) | GEMS: SD across 3 splits, without mixed histories [NR §2.2]. A manifest of predictions with hashes (v3.1 §3, v3.6 §4) — our difference lies in rigor, not in subject matter. |
| Holm 1979 | method | Refutations of "any X" — with the Holm amendment (v3 §5). A closed list of X in the manifest (v3.6 §4) fixes the family composition before unsealing. |
| Henry 2022 (HEXACO) | data | Scenario D′ (v3 §8): if an LLM is added to the cohort, the repeat is performed on an external retest corpus, because a block from the same public archive does not exclude leakage [PM F6]. |
| Henry & Mõttus 2025 (100NP) | data | The same for 100NP: a second external corpus D′ (v3 §8, v3.1 §5). |

### 2.2. E1 — calibration of C on synthetic data (v3 §4; operational characteristics S1p — v3.4 §2.4)

| Article | Type | What connects |
|---|---|---|
| Mõttus 2017 | method; limitation | Theirs: items have specific variance beyond facets and domains [RV]. Ours: condition N2 adds a Gaussian matrix "history item → target" (λ ∈ {0.5; 1; 2}), N1 — without it; empirical C(P4) decomposes into "from loadings" and "from nuances". Outcome: if C under N1 is close to empirical (premortem: ≈ 0.098), C measures loading heterogeneity, not nuances → therefore C is named "item pairing", not "nuances" (v3 §1 para. 1). |
| Mõttus 2019 | metric (benchmark) | Retest of item residuals: median .23 (USA, long interval) vs. .27–.34; about 99 % of residuals are stable [NR §2.5]. Benchmark for choosing λ = 1 in N2 as the "empirical" strength of nuance (interpretation). |
| Grimmond 2025 | counterposition | Theirs: response style itself yields a large gain on the hidden domain [NR §2.4]. Ours: in N0, loadings and thresholds are equal within "domain × key", meaning response style alone cannot yield C > 0. Outcome: the proportion of false C(P4) > 0 ≤ 7.5 % shows that permutation preserving the histogram does not mistake response style for pairing (interpretation). |
| Sui 2026 (LINEUP) | method (analog) | Their null — pseudo-users from random re-partitioning of the same examples preserving group sizes (App. B.1.2) [NR §2.6]. N0 — the same idea of "null preserving label distribution", but synthetically exact and for permutation within a person (interpretation). |
| Ahn 2026 (IMS) | method (analog) | Their null — 10,000 permutations of predictions between people, de-centered R² drops from 4.44 % to ≤ 0.036 % [NR §2.1]. E1 calibrates contrast within a person and adds power (N2 at λ = 1 ≥ 80 %), which they lack. |
| Goldberg 1992 | data | Generator — 5-factor model on 2,000 training IPIP-4; the synthetic world inherits the marker structure of IPIP-50 (interpretation). |

### 2.3. E2 / R7 — ladder of competitors on a single input (P0–P7, PS, P4-CV, T0, H9-a/b, target rotation)

| Article | Type | What connects |
|---|---|---|
| Di Cursi et al. 2611.16586 (rejected) | limitation | Theirs: competitors only "mean / median", no ridge [GAP]. P0 — bottom rung; published text-based works sometimes compare only against it (interpretation). |
| Ahn 2026 (IMS) → P1 | competitor; benchmark | Theirs: item mean exceeds LLM in all 4 sets by 1.1–2.9 points (Table 2A) [NR §2.1]. Ours: P1 — mean of 2,000 training people. Pre-test: all R5 (MSE 1.53–1.69) worse than P1 (1.378) [GAP §3]. Outcome: X worse than P1 on IPIP-5 repeats their direction; X better than P1 — contradicts them. |
| Ahn 2026 (IMS) → P4 | competitor | Theirs: ridge on person records is stronger than LLM, but "reference, not a competitor on the same information" [GAP §3] (number — verify, §0). Ours: P4 receives **exactly the same** input as X. This is the main amendment to IMS [GAP §4]. |
| Elleman 2020 → P4, P5, P7 | method | Statistical learning on personality items with missing values; justification for ridge [RV]. P4 — ridge α = 30 (benchmark), P5/P7 — ML competitors (interpretation: choice of competitor family). |
| Schafer & Graham 2002 → P4 | method (framework) | Item prediction as imputation [RV]. The entire ladder consists of imputation models of one block from another (interpretation). |
| Seeboth & Mõttus 2018 → P2 | benchmark (interpretation) | Theirs: models on all items are more accurate than domains and facets [RV]. Ours: P2 (domain scores → ridge) versus P4 (20 items → ridge). Outcome: P4 < P2 by MSE is consistent with them; their targets are external outcomes, ours are items of another domain. |
| Stewart et al. 2022 → P2 | benchmark (interpretation) | Nuances usually predict outcomes better than domains and facets [RV]. Same P2/P4 pair, same expected sign. |
| Grimmond 2025 → PS | competitor (substitute) | Their model of individual scale shift [RV] is not reproduced; it is replaced by PS — histograms 1–5 in "domain × key" groups → ridge [PR‑VM1]. Outcome: PS ≈ P1 or PS < P1 shows how much one manner contributes to target C. **Gap:** the Grimmond model itself is not implemented. |
| Austin 2006 → PS | motivation | Two classes of manner (extremes versus middle), consistent across domains [CL]; PS "motivated by Austin 2006" [PR‑VM1]. |
| Baumgartner & Steenkamp 2001 → PS | motivation | Response manner in surveys [RV]; PS histogram features are its operationalization (interpretation). |
| Van Vaerenbergh & Thomas 2013 → PS | motivation | Review of response manners [RV]; same argument (interpretation). |
| Soto et al. 2008 → PS | motivation (interpretation) | Acquiescence in BFI [RV]; PS grouping by item key captures acquiescence separately from level. |
| [CL] §2 → PS+P4 | method | Simple competitor for manner heterogeneity — "ridge with style features: extremity, acquiescence, spread" [CL]; implemented as PS+P4 [PR‑VM1]. |
| Casella et al. 2024 → P5 | competitor (reference) | PSS‑10: ReMasker and MissForest are best, kNN is close, mean/median/EM are worse [CL]. Ours: P5 kNN, k by CV. Pre-test: kNN worse than ridge by +0.011 and +0.033 [CL]. Their setup is different (scattered missing values). |
| Mazumder 2010 → P6 | method | Soft‑Impute [AU]; λ by CV, semantics allow `fancyimpute` [PR‑R7]. |
| Suh 2026 (GEMS) → P6 | opponent; counterposition | Theirs: on Twin MF 62.77 % versus 66.36 % for few-shot FT Mistral-7B (table 5) [NR §2.2]. P6 is our analog of MF on equal input. Outcome: if P4/P6 ≥ T5 on IPIP, their conclusion "classics lose to LLMs" does not transfer to ridge opponents [GAP]. |
| Kim & Lee 2305.09620 → P6 | counterposition | Theirs: a text model with respondent embeddings outperforms MF (imputation AUC .868 versus .856; retrodiction .862 versus .807 and MICE .727) [GAP]. P6 is the same class of opponent that they defeated. |
| Li 2026 (Aplaud) → P6 | motivation | CF is called "inapplicable" (appendix G), no experiment [NR §2.3]. We implement MF/CF as an opponent. |
| Stekhoven & Bühlmann 2012 → P7 | opponent (interpretation) | MissForest is a possible ML opponent for imputation [RV]. P7 (HistGradientBoosting per item) is a tree-based analog; MissForest as such is not implemented. |
| Holtdirk 2026 → P7 | limitation | Their statistical opponents: MICE PMM, MICE Forest, TabPFN-3, mode [GAP]. We lack MICE and TabPFN → **gap** in the ladder. |
| Suh 2026 (GEMS) → P7 | limitation | XGBoost on demographics 61.94 % [NR §2.2] is a different input; our P7 operates on responses. |
| Abdurahman 2024 → T0 | method (interpretation) | Item text embeddings (SBERT) as features [GAP]. T0 is item embeddings from Qwen3-Embedding → ridge per cohort; their model is personal. |
| Kim & Lee → T0 | method (interpretation) | LLM embeddings of questions plus respondent embeddings [GAP] — the closest analog to T0 with a cohort. |
| Vu et al. 2020 → T0 | limitation | Embeddings of question texts, but the input is posts, not response history [NR §1]; discarded as an analog. |
| Lehtonen & Buder-Gröndahl → H9-a | opponent (interpretation) | Car surveys, opponents are embedding similarity without a cohort; "close to H9, but weaker than Abdurahman" [GAP]. H9-a (midpoint + 0.5 × signed similarity) is a rule of the same kind. |
| Abdurahman 2024 → H9-b | opponent; method | Personal regression "item embedding → response", best is K-NN K = 5 on SBERT `nli-roberta-large`, responses are not recoded; variants in table A1 [PR-R7]. Outcome: H9-b is worse than H9-a/P0 on training people → the glm niche of H9 holds against the strongest published opponent; without H9-b, the "LLM niche" cannot be asserted [GAP §7]. |
| Abdurahman 2024 → positive control | benchmark | Their r = 0.45 (Study 1), 0.37 (Study 3) with 90 % known items [PR-R7]. We reproduce their mode on training people (10-fold CV across items). Outcome: r around their values confirms correct implementation; significantly lower indicates a defect in H9-b. |
| Abdurahman 2024 → metric | metric | "Native" metric: Pearson correlation within people across 10 target items, calculated for all competitors [PR‑R7]. |
| Kim & Lee → H9 | limitation | Unsolicited questions: AUC 0.701 [GAP]. Competitor not implemented → **gap**. |
| Suh 2026 (GEMS) → H9 | limitation | Setting 3 (new questions, Table 3) not replicated [RG]; does not pertain to the imputation mode [NR §7]. |
| Grimmond 2025 → target rotation | method (interpretation) | Their test: hide one domain, 200 people per domain [NR §2.4]. Target rotation R7 (each domain in turn) structurally replicates this design. |
| Ahn 2026 (IMS) → metric | metric | De-centered R² "as in Ahn et al." — secondary metric of the entire ladder [EX §2]. |
| Suh 2026 (GEMS) → metric | metric | Option selection accuracy is secondary; by this metric the mode is higher than P4, and the order of competitors changes, therefore comparison with GEMS is made explicitly in accuracy [RG §3]. |

### 2.4. L/D Decomposition (v3 §3; H10 uses it)

| Article | Type | What links |
|---|---|---|
| Ahn 2026 (IMS) | motivation | Their: mean per item higher than LLM [NR §2.1]; LLM recovers about 10 % of the "person × item" signal [GAP §3]. Ours: L = cost of incorrect item means, D = information from deviations beyond P1. Outcome: L dominates (pre-test: 75–100 % loss R5 [RG §2]) → "worse than average" for LLM is level calibration, not only absence of personal signal; D < 0 would contradict their "≈ 10 %" (interpretation). |
| Ahn 2026 (IMS) | metric | De-centered R² measures deviations from the item mean and is independent of amplitude [NR §5, T4]; D is its analog in MSE (interpretation). |
| Ahn 2026 (IMS) | counterposition | "A gain at one level does not show a gain at another"; for fine-tuned models, prediction spread increases (median 63 % → 93 %, Table S7) while signal drops [NR §2.1]. L/D tests the same separation on our input. |
| Bisbee et al. 2024 | limitation (interpretation) | Variance compression and prompt sensitivity in synthetic respondents [RV]. Compression will manifest in D and in coefficient k for C̃. |
| Park et al. 2024 | limitation | In current version: variance compression and inflated item correlation [RV] — (verify version v4). Same expectation for D (interpretation). |
| Suh 2026 (GEMS) | limitation | GEMS metric is option accuracy; L/D is defined on MSE, where P4 is the reference; in accuracy the mode is higher than P4 [RG §3]. Comparison with GEMS requires a separate metric. |

### 2.5. Pairing Contrast C / C̄ / C̃ (H2a, H2b; v3 §3, v3.4 §3)

| Article | Type | What links |
|---|---|---|
| Mõttus 2017 | motivation; limitation | The phenomenon "an item carries its own information" is already known [NR §8]. C is a tool, not a discovery [PM §1]; the name "item pairing" (v3 §1). |
| Mõttus 2019 | motivation | Stability of item residuals at retest (median .23–.34) [NR §2.5] — basis to expect C > 0 for a good X. |
| Ahn 2026 (IMS) | metric (analog) | Their control — permutation of predictions **between** people [GAP §4]; ours — permutation of history **within** a person × domain × key with histogram preservation. This is "our real distinction" [GAP §4]. |
| Ahn 2026 (IMS) | motivation | The "person × item" signal is ≈ 8.5 times larger than the person signal; previous responses recover 58 %, LLM ≈ 10 % (§2.2, Fig. 3) [NR §2.1]. Hence the H2b forecast for R5 — equivalence of C̃ to zero (±0.25·C̄(P4)). Outcome: equivalence supports their ≈ 10 %; the lower bound C̃ > 0 for R5 — against. |
| Ahn 2026 (IMS) | metric | Sensitivity of the assignment metric to amplitude is "essentially already shown" via de-centered R² [NR §5, T4] → normalized C̃. |
| Grimmond 2025 | counterposition | Alternative "response style", against which the permutation with histogram preservation is constructed [GAP §3]. C > 0 with preserved frequencies excludes "frequencies only" within the recipe; the threshold model does not exclude it [NR §3]. |
| Austin 2006 | counterposition | Classes of extreme/medium responses, consistent across domains [CL] — the same alternative. |
| Baumgartner & Steenkamp 2001; Van Vaerenbergh & Thomas 2013 | counterposition | Response styles [RV] — an alternative that histogram preservation removes (interpretation). |
| Stability of style, PMC8850762 | counterposition | Extreme, central, and acquiescent responses are relatively stable across scales; included as a specific alternative explanation [PR-pilot]. |
| Sui 2026 (LINEUP) | method (analog) | Label-matched history donors and pseudo-users; real users cover 14.3–21.0 p.p. more update energy (Table 4) [NR, GAP]. "Closest in idea to our control" [GAP]; their outcome — update diagnostics, not accuracy. How donors are selected — not defined [GAP]. |
| Xu 2026 (VISTA) | method (analog) | Control "latent other person": +8.7 p.p. on WVS (Table 4) [GAP]. No shuffling of the "response — item" pairing within a person [NR §2.6]. |
| WASP (2611.30134, A.2) | method (analog) | Matches correct history with shuffled other's history [PR-pilot]. We add another person similar on scales and corrupt the linkage within the same person. |
| Meta‑LoRA (2608.12389, app. E) | constraint | Two user histories are already used [PR‑pilot]; we do not claim novelty for the two histories (E+A, ES+O). |
| Li 2026 (Aplaud) | motivation | No controls with shuffled history exist; the gain of OPPU over general LoRA "may be explained by scale manner and frequencies" [NR §2.3]. C addresses exactly this. |
| Bisbee et al. 2024 | metric (interpretation) | Variance compression [RV] reduces C without loss of pairing → C̃ (scaling to SD ridge). |
| Arterberry et al. 2014 | motivation (interpretation) | BFI‑44, three presentations: "person × item" interaction — 23.2–30.0 % of variance [PA]. Sensitivity to items is expected for any model; shares do not transfer numerically [PA]. The audit referred to a different experiment. |
| Holm 1979 | method | Refutations of H2b for R5 — with Holm on X (v3 §5). |

### 2.6. S1 / S1p / S1c — "ridge subset" (H3; v3.4 §2)

| Article | Type | What connects |
|---|---|---|
| Ahn 2026; Holtdirk 2026; Suh 2026 | motivation | "Whether the LLM signal intersects with the cohort model has not been tested by anyone found" [GAP §4]. S1p (partial correlation of d_X and y controlling for ridge along path α ∈ {3, 30, 300, 3,000}) — a new link. |
| Kim & Lee | counterposition (interpretation) | Text model with cohort outperforms MF/MICE [GAP] — candidate for "own signal outside the ridge path". Outcome "refuted" for T5/R5‑icl will support their direction. |
| Suh 2026 (GEMS) | counterposition | Few‑shot FT 7–8B better than MF [NR §2.2]; if T5 yields S1p > 0, this is consistent with GEMS (interpretation). |
| Abdurahman 2024 | competitor | H9‑b belongs to the Holm S1p family; on IPIP‑4 S1p = +0.004 [−0.012; 0.020], "insufficient precision" (v3.4 §2.5). |
| Holm 1979 | method | p_X by Holm for all X for which H3 is tested (v3.4 §2.3). |

### 2.7. Negative control target (v3 §4; criterion v3.4 §4)

| Article | Type | What connects |
|---|---|---|
| Ahn 2026 (IMS) | method (analog) | 10,000 reassignments of predictions between people as null [NR §2.1]. We permute the **target** between test people (100 permutations) and check CI coverage and bias C̃ under null. |
| Sui 2026 (LINEUP) | method (analog) | Pseudo‑users preserving group sizes as null comparison [NR §2.6] (interpretation: same class of controls). |
| Abdurahman 2024 | competitor | Bias C̃ under null for H9‑b +0.0001 versus +0.0022 for P4 (v3.4 §4.3) — check that control is identical for all X. |

### 2.8. Control of leakage into training (v3.4 §5, v3.6 §3)

| Paper | Type | What links |
|---|---|---|
| Grimmond 2025 | limitation | The same public archive [NR §2.4]. Permutation of training targets catches leakage of test people into training (5 % — at z ≈ 9–11), but **not** memorization during pretraining (v3.4 §5) (interpretation: publications on the archive increase the risk of such memorization). |
| Henry 2022; Henry & Mõttus 2025 | data | Under scenario D′, pretraining leakage is checked by external corpora, not this control (v3.1 §5). |

### 2.9. V‑M1 — mixture of response styles (H13; v3.2 §5, PR‑VM1)

| Article | Type | What connects |
|---|---|---|
| Gerlach 2018 | motivation; limitation | Theirs: GMM on 5 factor scores, BIC → 13 clusters, 4 "meaningful" by density enrichment versus mixed zero; no predictive metrics; with 44 items only 2 types are recovered [CL §1]. Ours: on 20 items of two domains we expect weak types. Current outcome: CV selected K = 1 → rejection of H13 (v3.9). |
| Freudenstein 2019 | counterposition | According to Katahira's retelling: 42 % of respondents fall into 4 clusters, the model is non-exhaustive [CL] — (verify: text is closed). |
| Gerlach 2019 (response) | counterposition | Response to Freudenstein [AU]; content was not unsealed — (verify). |
| Katahira 2020 | limitation | GMM finds three "meaningful" components on unimodal skewed data without clusters [CL]. If V‑M1 had selected K > 1, this could reflect skewness and scale boundaries 1–5, rather than types. |
| Asendorpf 2003 | benchmark (interpretation) | "Incremental validity of configural types over dimensions only in a very few cases" (abstract) [CL]. H13 — the same question in item prediction; rejection (K = 1) is consistent with it. |
| Kerber et al. 2021 | limitation | LPA on BFI‑S (15 items), 5 prototypes, no formal test of increment [CL]; H13 provides such a test. |
| Ghahramani & Jordan 1993 | method | Gaussian mixture and EM for missing data imputation; with one component — linear regression [CL]. Variant (a) of V‑M1 is their conditional expectation; with K = 1 variant (b) equals P4 with tolerance 1e‑8 [PR‑VM1]. |
| Vermunt 2008; Si & Reiter 2013; Vidotto 2015 | limitation | The goal of latent-class and DP-mixtures is unbiased parameters under multiple imputation, comparison with log-linear and chain equations, not with ridge (per abstracts) [CL]. They do not measure individual precision. |
| Austin 2006 | motivation | The only stable "cluster" signal is response style classes [CL] → V‑M1 is named "response style mixture". |
| Grimmond 2025 | competitor (not implemented) | Planned as competitor E9‑M1 [EX §4]; not reproduced in the protocol, replaced by PS [PR‑VM1] → **gap**. |
| Casella et al. 2024 | limitation | ML-imputation of psychometric scales without mixtures [CL]. |
| Xu et al. 2020 (BMC) | limitation | MI is better than hot-deck and mode; no mixtures [CL]. |
| Sarwar et al. 2002 | limitation | Preliminary clustering of users in CF trades precision for speed — per secondary sources [CL] — (verify). |

### 2.10. V‑M2 and V‑M2‑lite — image versus text (v3.2 §5, v3.9)

| Paper | Type | What connects |
|---|---|---|
| Gerlach 2018 | motivation | Original V‑M2: type (component of V‑M1) as carrier of prior knowledge [CL §4]. After K = 1, type is not used; the history profile itself is supplied as an image (v3.9). |
| Chernoff 1973 | method; limitation | Faces proposed for **perception** of points in k‑dimensional space [CL]. Profile rendering is their idea; their criterion is human tasks, not prediction → "communication" is the most natural role [CL §4]. |
| Morris et al. 2000 | limitation | Faces do not provide a significant advantage over other icons (annotation) [CL]. |
| Fuchs et al. 2017 | limitation | Review of 64 user studies of glyphs (annotation) [CL]; all concern perception. |
| SuperTML; IGTD | counterposition | Table as image yields gain over **own** baseline models [CL]. V‑M2‑lite compares with P4 and with text of the same model. |
| Medeiros Neto et al. 2023 | limitation | Independently: parity with tuned XGBoost (annotation) [CL]. |
| Daswani et al. 2024 | counterposition | Graph instead of numbers — up to +120–150 % on time series against the same LLM on long text [CL]. We have 20 integers; text is not the bottleneck. Outcome: image not better than text (forecast v3.9) — their effect does not transfer to short profile. |
| Hegselmann 2023 (TabLLM) | motivation | Competes with boosting "especially in the very‑few‑shot setting" [CL]. Hence the V‑M2 cohort grid N ∈ {25, 50, 100, 200}. |
| Rahmanzadehgervi et al. 2024 | limitation | VLMs poorly perceive fine geometry [CL] → risk for readability of L1a "bars" and L6 "rich 3D". |
| Huh 2024 (PRH) | motivation | Convergence of visual and linguistic representations — basis to retain the image channel (v3.9). |
| Ahn 2026 (IMS) | benchmark (interpretation) | Pilot: VLMs worse than average by item by +0.14…+0.77 [CL] — same direction as IMS for textual LLMs. |
| Cleveland & McGill; Valdez & Mehrabian; Ćwiek | method (B11–B13) | Norms of visual encoding, only under E9‑M2 [EX §5]; Cleveland & McGill — about people, not VLMs [RG]. Not unsealed — (verify). |

### 2.11. T1 — personal LoRA (Qwen3‑0.6B; IPIP‑1…3, Twin, HEXACO, 100NP)

| Paper | Type | What connects |
|---|---|---|
| Tan 2024 (OPPU) | method | Separate PEFT per person atop general; rivals receive history in prompt or via search [PR‑pilot]. T1 is arranged similarly (personal LoRA atop general) [NR §2.0]. Only annotation opened (LaMP, without questionnaires) [NR] — (verify recipe details). |
| Li 2026 (Aplaud) | counterposition; benchmark B5 | Theirs: OPPU better than general LoRA (TS, LLaMA‑2‑7B: 0.755/0.628 vs 0.705/0.534; GSS: 0.370/0.259 vs 0.379/0.248, table 1) [NR §2.3]; OPPU better than general LoRA in tables 8, 14, 17 [GAP]. Ours: personal step worse than pooled, LoRA worse than ridge by 0.33–0.62 [GAP §4]. Comparison asymmetric: 0.6B and recipe chosen upon MSE growth [GAP]. |
| Ahn 2026 (IMS) | benchmark | Ridge and item mean better than LLM [NR §5, T3]; T1 extends this to personal LoRA (ridge better by +0.33…+0.62). |
| Ahn 2026 (IMS) | metric (retest) | Previous responses to the **same** items recover 58 % of signal (Twin W1–3 → W4) [NR §3]. T1 — history T1 → **other** items T2: +0.055 (100NP), +0.006 (HEXACO) [NR §3]. |
| Mõttus 2019 | motivation | Stability of item signal at retest already shown (table 3) [NR §5, T2]; novelty of T1 — only "LoRA → other items T2". |
| Sui 2026 (LINEUP) | method (analog) | Closest methodological analog of control with frequency preservation [NR §2.6]. |
| Xu 2026 (VISTA) | method (analog) | Shuffled latent of another person [NR §2.6]. |
| WASP; Meta‑LoRA | method (analog) | Substitution of history owner; two histories [PR‑pilot]. |
| Grimmond 2025; Austin 2006; PMC8850762 | counterposition | Response style as alternative to LoRA gain [PR‑pilot, NR §3]; excluded by permutation within "domain × key". |
| Henry & Mõttus 2025 (100NP) | data | Retest 100NP: +0.055 [0.012; 0.101], 122 pairs [NR §2.0]. |
| Henry 2022 (HEXACO) | data | 52 pairs, CI includes zero [NR §2.0]. |
| Toubia 2025 (Twin) | data | Twin BFI‑44, 97 pairs, CI includes zero [NR §2.0]. |
| John & Srivastava 1999 | data | BFI‑44 — Twin instrument [RV]. |
| Goldberg 1992 | data | IPIP‑1, IPIP‑2: +0.041 and +0.047, 800 pairs [NR §2.0]. |
| Suh 2026 (GEMS); Li 2026 (Aplaud) | limitation | Models 7–8B vs our 0.135–1.5B: generalization "ridge better than personal LoRA" by scale not yet possible [NR §3, T3]. |
| Brockbank et al. 2025 | data (pilot) | Second BFI corpus of pilot, 19 validation pairs; archive fixed [PR‑pilot]. Conclusions of that audit do not transfer [PA]. |
| Deng, Ye, Candogan 2608.20344 | limitation (pilot) | Distinguish general tendency to buy and item choice on Twin [PR‑pilot]; pilot checked transfer to 40 purchase responses W4 (+0.00308 [0.00122; 0.00520]) [PR‑pilot]. |
| Soto et al. 2008 | counterposition (interpretation) | Agreement in BFI [RV] — possible reason why signal not confirmed on Twin BFI. |

### 2.12. E6 — personal adapters 7–8B by OPPU/Aplaud recipe (GPU; not launched)

| Paper | Type | What connects |
|---|---|---|
| Tan 2024 (OPPU) | method | Recipe taken from the primary source, protocol before launch [EX E6]. |
| Li 2026 (Aplaud) | benchmark | Repetition of "personal PEFT is better than general" in their class of models [EX §5 B5]. Outcome: personal step worse than pooled and pairing — subset of ridge → conclusion "contradicts PEFT line practice" [GAP §7 (a)]. |
| Ahn 2026 (IMS) | competitor | P1 and P4 on the same input — what Aplaud lacks [NR §7]. |
| Suh 2026 (GEMS) | limitation | Closes discrepancy with GEMS Table 5 on scale [NR §7]. |
| Henry & Mõttus 2025 | data | Retest 100NP, 122 pairs [EX E6]. |

### 2.13. T2 / R3 — fine-tuned reader Qwen3‑4B‑Base

| Paper | Type | What connects |
|---|---|---|
| Suh 2026 (GEMS) | counterposition | "Strongest objection": general few‑shot FT 7–8B outperforms MF on Twin [PR‑R3]. Outcome: R3 more accurate than ridge with gain from pairing → conclusion narrows to "small personal adapter loses" and matches GEMS; R3 ≤ ridge → limits transfer of GEMS to our setup [PR‑R3]. |
| Binz et al. 2025 (Centaur) | method (class) | Amortized model "in the spirit of GEMS and Centaur" [PR‑T5]; as an analog by outcome Centaur discarded (stepwise choices, not questionnaire) [NR §1]. |
| Ahn 2026 (IMS) | counterposition | Fine-tuned pooled models recover "person × item" signal worse than originals (annotation) [NR, amendment]. Outcome C̃(R3) ≈ 0 will support them (interpretation). |
| Li 2026 (Aplaud) | competitor (interpretation) | Their "general LoRA" is the closest analog to pooled R3. |
| Holtdirk 2025 (KONVENS) | limitation | Fine-tuned LLMs comparable to CatBoost with representative sample (annotation) [GAP]; our cohort of 2,000 is representative → expectation R3 ≈ or worse than P7/P4 (interpretation). |

### 2.14. T5 — series 2B/4B/9B/27B, T5‑perm, T5‑rep; variants v3.5 (auto, hp, Gemma, gpt‑oss) and v3.5.1 (small batch) (H11)

| Paper | Type | What connects |
|---|---|---|
| Suh 2026 (GEMS) | benchmark B4; counterposition | Theirs: 66.36 % vs 62.77 % (MF), class 7–8B [NR §2.2]. T5 at 9B — nearest class; H11 "decisive". Outcome (a) H11a/b confirmed → "pairing — subset of ridge" extends to class; (b) refuted → "where LLM adds to the cohort", scenario D′ [v3 H11]. |
| Li 2026 (Aplaud); Tan 2024 (OPPU) | limitation | Conclusions of this line are drawn on 7B [NR §3]; T5 — amortized, not personal (personal is impossible on the platform) [PR‑T5]. |
| Ahn 2026 (IMS) | counterposition | Fine-tuned GPT‑4.1 (Peng et al.), GPT‑4.1‑mini (Toubia et al.), Socrates (Qwen2.5‑14B): spread increases, "person × item" signal is not recovered (qualitatively) [NR §2.1, amendment]. Ours: H11c — C̃(T5) − C̃(T5‑perm) > 0. Outcome: difference ≈ 0 supports IMS; > 0 — fine-tuning learns pairing from data. |
| Toubia 2025 | data (interpretation) | Their fine-tuned GPT‑4.1‑mini is used in IMS [NR §2.1] — pool fine-tuning on Twin as a direct analog of T5. |
| Binz et al. 2025 (Centaur) | method (class) | Amortized class [PR‑T5]. |
| Holtdirk 2025 (KONVENS) | limitation | Fine-tuned LLM ≈ CatBoost on a representative sample [GAP]. |
| Kim & Lee | counterposition | Text model with a cohort outperforms MF and MICE [GAP]. |
| Xu 2026 (VISTA) | counterposition | LLM approach retains 93.6 % of gain vs ≤ 34.8 % for 2PL IRT/CAT with a small number of items [GAP] — an example where LLM beats a cohort psychometric model. |
| Huh 2024 (PRH) | motivation | Series by size provides points for H14 and H17 (structure slope) [v3.10, v3.12]. |
| Dawid & LeCun 2024 | counterposition | Scale does not fix what is absent in text [v3.12] → prediction: L(T5) does not decrease with size. Exploration: T5‑2B loses almost entirely in level (L = 0.204 at Δ = +0.283) [v3.5.1] (interpretation: consistent with this prediction, but the recipe is undertrained). |
| Sui 2026; WASP | method (analog) | T5‑perm — control by permutation in training, of the same kind as their shuffled/donor histories (interpretation). |

### 2.15. R5 ×4 — prompt of host models without cohort (H1/H1+, H2b; stability v3.2 §4)

| Article | Type | What connects |
|---|---|---|
| Ahn 2026 (IMS) | benchmark B1; motivation | Item mean ≥ LLM in 4 sets; LLM ≈ 10 % of the "person × item" signal [NR §2.1]. The result "R5 worse than average and ridge" repeats the IMS direction; new — IPIP‑50 population and probability format [RG B1]. |
| Argyle et al. 2023 | motivation | "Silicon samples" [RV] — the line that R5 tests at the individual level. |
| Bisbee et al. 2024 | limitation; method | Variance compression, sensitivity to prompt [RV] → R5‑T1 / R5‑point / R5‑cot robustness variants and signal SD within tolerance (interpretation of connection with v3.2 §4). |
| Park et al. 2024 | motivation; limitation | LLM simulation of 1.000 people; agents are conditioned on interviews, not response history [NR §1]; in the current version — variance compression [RV]. **Specify version**; full text not tested [GAP]. |
| Abdurahman et al. 2024 (PNAS Nexus) | limitation | Risks of LLM respondents in psychology [RV]. |
| Serapio‑García et al. 2025 | limitation | Psychometrics of the LLMs' own personality [RV]; such works are not analogs [GAP §1] — boundary of the field. |
| Di Cursi et al. 2611.16586 | benchmark (interpretation) | In meaning "text is often no better than 'no text'" [GAP §6, T3]; R5 has a none condition. Outcome: MSE(real) ≈ MSE(none) will support them. |
| Holtdirk 2026 | method (interpretation) | R5 is the "no cohort" arm of their ICL comparison; the cohort arm is R5‑icl. |
| Suh 2026 (GEMS) | limitation | R5 does not see the cohort and "loses by construction"; only a cohort-based approach can refute "no LLM" [RG B1]. |
| Holm 1979 | method | Refutations of H1+ and H2b — with Holm across 4 models (v3 §5). |
| Vu et al. 2020 | limitation | Input — posts, metric — correlation with the mean model [NR §1]; not an analog. |

### 2.16. R5‑icl — cohort in context (H12; v3.2 §1)

| Article | Type | What connects |
|---|---|---|
| Holtdirk 2026 | benchmark; competitor | "This is exactly the comparison of Holtdirk et al. 2026 on our equal input" (v3.2 §1). Theirs: best ICL (gpt‑oss‑120b, 100‑shot) "at best competitive" with MICE PMM/TabPFN, lower coverage, 2–3 orders of magnitude more computations, no differences after Holm [GAP]. Ours: k = 50 cohort rows, 4 models, real + 4 perm. Outcome: H12a confirmed — replication of their direction on personality items; refuted — contradiction. Addition: control for pairing H12c, which they lack (in the open part) [GAP]. |
| Hegselmann 2023 (TabLLM) | counterposition | Strength of LLM — "very‑few‑shot" [CL]; 50 examples — already not very‑few (interpretation). |
| Kim & Lee | counterposition | Text model with cohort better than MF/MICE [GAP]. |
| Schafer & Graham 2002 | method (framework) | Imputation [RV]; R5‑icl — LLM imputer with examples. |
| Holm 1979 | method | H12a: Holm across 4 models (v3.2 §1). |

### 2.17. R5‑mc / R5‑cal / R5‑stack (H10a–c)

| Article | Type | What connects |
|---|---|---|
| Ahn 2026 (IMS) | motivation | Mean per item higher than LLM [NR §2.1] → R5‑mc substitutes cohort means. Outcome H10a (R5‑mc ≈ P1): clarification of IMS — LLM has no individual information beyond the mean; refutation (Δmc < −0.02) — LLM carries it. |
| Bisbee et al. 2024 | method (interpretation) | Variance compression [RV] → slope b_j in R5‑cal. |
| Park et al. 2024 | limitation | Variance compression in current version [RV] — (verify version). |
| Suh 2026 (GEMS) | counterposition (interpretation) | Refutation of H10b (R5‑stack < P4 − 0.005) — scenario D, matching direction with GEMS. |
| Holtdirk 2026 | limitation | Compare LLM and statistics, but do not combine [GAP] → no analog of stacking found in literature (**gap**). |

### 2.18. Cohort curve and N\* (H4; v3.6 §1)

| Article | Type | What connects |
|---|---|---|
| Holtdirk 2025 (KONVENS) | counterposition; limitation | With small and biased samples, fine-tuned LLMs are often better than CatBoost (abstract) [GAP]. Our subsamples are random from a representative cohort → the bias mode is not tested; discussed as the boundary of N* (v3 §9). |
| Ahn 2026 (IMS) | limitation | If X is worse than the item average, N* is trivially small [GAP §6, T4]; at N = 10 P1 is already 1.486 < 1.53 [GAP]. |
| Suh 2026 (GEMS) | metric (interpretation) | GNN is comparable to LLM with ≈ 100× less computation [NR §2.2]; "Fig. 3 — computation" [GAP] — (verify). The cost in computation is the second axis of the "exchange rate". |
| Holtdirk 2026 | metric (interpretation) | ICL requires 2–3 orders of magnitude more computation [GAP]. |
| Hegselmann 2023 (TabLLM) | motivation (interpretation) | The very-few-shot niche is the lower edge of the grid N ∈ {1, 2, 5}. |
| Xu 2026 (VISTA) | limitation (interpretation) | Their "smallness" is few questions, not few people [GAP]; a different axis. |

### 2.19. H14 — scaling N* (v3.10 Q1)

| Article | Type | What connects |
|---|---|---|
| Huh 2024 (PRH) | motivation | With representation scale, convergence to a model of reality occurs (v3.12) → if knowledge about people grows, N* must grow with size. Author's forecast: growth is insignificant [v3.10]. |
| Dawid & LeCun 2024 | counterposition | Scale does not fix what is absent from the text [v3.12] → N* does not grow (interpretation). |
| Suh 2026 (GEMS); Li 2026 (Aplaud) | limitation | The 7–8B class is the generalization boundary "ridge is better" by scale [NR §3]. |
| Ahn 2026 (IMS) | limitation | Their models are 14B and GPT-4.1 [NR §3]; the upper edge of scale in the literature is higher than our T5 series (≤ 27B), but R5 is up to 397B [PM §0]. |

### 2.20. H15 — structure versus level (v3.10 Q2)

| Article | Type | What connects |
|---|---|---|
| Ahn 2026 (IMS) | motivation | "A gain at one level does not show a gain at another" [NR §2.1]. The share of L in the loss P4 and C̃(X)/C̃(P4) separate level and structure. Forecast: level ≥ 50 % of the loss [v3.10]. |
| Huh 2024 (PRH); Dawid & LeCun 2024 | motivation | The "structure versus measure" framework was introduced for H17 (v3.12); H15 is its descriptive version (interpretation). |
| Mõttus 2017 | motivation (interpretation) | Structure = item-level signal beyond domains [RV]; C̃ measures its use. |
| Bisbee et al. 2024 | limitation (interpretation) | Variance compression [RV] reduces C without losing structure — therefore C̃ is compared, not C. |

### 2.21. H16 — inflection point of the hybrid X-cal_N (v3.10 Q3)

| Article | Type | What connects |
|---|---|---|
| Hegselmann 2023 (TabLLM) | motivation | Competitive "especially in the very‑few‑shot setting" [CL]. H16 tests the same on a cohort N ≤ 20. The outcome "confirmed" (N_x ≤ 20) will support them. |
| Holtdirk 2025 (KONVENS) | motivation | LLMs are often better on small samples [GAP]. |
| Xu 2026 (VISTA) | motivation | LLM approach is better than IRT/CAT with a small number of items [GAP]. |
| Kim & Lee | motivation | Text + cohort is better than classics [GAP]. |
| Ahn 2026 (IMS) | counterposition | Uncalibrated LLM is worse than the item average [NR §2.1]; H16 asks whether its prior is useful after level calibration on N people. Refutation (all N ≤ 20: lower bound ΔN > 0) will expand IMS. |
| Holtdirk 2026 | limitation | ICL "at best competitive" [GAP]; H16 concerns calibrated prediction, not ICL (interpretation). |
| Dawid & LeCun 2024 | counterposition (interpretation) | If level is not inferred from text, calibration on N people should remove almost all the deficit—the hybrid wins only due to structure. |

### 2.22. H17 — PRH vs LeCun (v3.12)

| Article | Type | What connects |
|---|---|---|
| Huh 2024 (PRH) | counterposition (one of two) | Convergence to a common model of reality with scale [v3.12]. The outcome "ρ_structure > 0 and ρ_level < 0" is consistent with PRH. |
| Dawid & LeCun 2024 | counterposition (second) | Text provides part of the world; scale does not correct this [v3.12]. The outcome "ρ_structure > 0, ρ_level ≈ 0 or > 0" is consistent with this position (author's prediction). |
| LeCun 2022 | counterposition | In v3.12 the position is formulated based on "A Path Towards Autonomous Machine Intelligence" (2022); in .bib — Dawid & LeCun 2024. (verify) that the formulation "text provides only the part of the world expressed in language" exists in the cited source. |
| Ahn 2026 (IMS) | metric (interpretation) | Level (L) is what the LLM loses to the item average; the "level" axis of H17 inherits their observation. |

### 2.23. E10 / E11a–e and H18 — item and people kernels (v3.8, v3.9, v3.13)

| Experiment | Article | Type | What connects |
|---|---|---|---|
| E11a | Huh 2024 (PRH) | method; metric | Similarity via kernels, mutual‑kNN [v3.8]; our metric replicates `platonic-rep/metrics.py` [E11]. Exploration: embeddings above zero (mutual‑kNN ≈ 0.46–0.47 with q95 of zero 0.14) [E11]. |
| E11a | Abdurahman 2024 | method | The same embeddings `nli-roberta-large` as in H9‑b [E11, PR‑R7]. |
| E11a | Goldberg 1992 | data | Texts of 50 IPIP‑50 items and the kernel of people's responses to them [v3.8]. |
| E11a | Kim & Lee | method (interpretation) | LLM embeddings of questions as carriers of response structure [GAP]. |
| E10 / E11(g) | Park et al. 2024 | counterposition | Inflated item correlation in LLM simulations (current version) [RV] — (verify version). Prediction: correlation estimates for 1,225 pairs by host R5s are inflated relative to IPIP-4 (interpretation). |
| E11b | Huh 2024 (PRH) | motivation | N-equivalent of the kernel — our translation of PRH similarity into "number of people" [v3.8]. Exploration: N_eq of embeddings ≈ 10–50 people [E11]. |
| E11b | Ahn 2026 (IMS) | motivation (interpretation) | Small N_eq is consistent with "LLM ≈ 10% signal" at the representation level. |
| E11c | Huh 2024 (PRH) | motivation | Does fine-tuning shift the kernel toward people: T5-real vs T5-perm [v3.8]. |
| E11c | Ahn 2026 (IMS) | counterposition | Fine-tuning does not restore the "person × item" signal (qualitatively) [NR, amendment]. Outcome: shift T5-real ≈ T5-perm will support them. |
| E11c | Sui 2026 (LINEUP) | method (analog, interpretation) | They measure what training puts into weights (update energy vs pseudo-users) [NR §2.6]; E11c — the same for the representation kernel. |
| E11d | Huh 2024 (PRH) | counterposition | Link between kernel similarity and behavior (C̃, Δ to P4) [v3.8]; what PRH claims about the link between similarity and task quality — (verify via PDF). Prediction: link is weak, L dominates [v3.8]. |
| E11d | Ahn 2026 (IMS) | motivation (interpretation) | Level, not structure, determines LLM error. |
| E11e | Huh 2024 (PRH) | counterposition | Convergence of vision and language [v3.9] → human kernels "text" and "image → multimodal LLM" must coincide. |
| E11e | Dawid & LeCun 2024 | counterposition | The JEPA path, vision without language [v3.13]. |
| E11e | Assran 2023 (I‑JEPA) | method | Third image reader: checkpoint `facebook/ijepa_vith14_1k` or nearest, mean of patch tokens from the last layer [v3.13]. |
| E11e | Chernoff 1973 | method (interpretation) | Response profile rendered as an image — a descendant of glyphs [CL]. |
| E11e | Rahmanzadehgervi 2024 | limitation | VLMs poorly perceive fine geometry [CL] → the "image" kernel may lose due to reading issues, not content. |
| E11e | Daswani 2024 | counterposition | Image helps LLM on long sequences [CL]; our sequence is short (interpretation). |
| H18 | Huh 2024 (PRH) | counterposition | Outcome (1) ≈ (2) ≈ (3) with high mutual similarity → convergence [v3.13]. |
| H18 | Dawid & LeCun 2024 | counterposition | Outcome (3) ≥ (2) > (1) → image carries what text loses [v3.13]. |
| H18 | Assran 2023 (I‑JEPA) | method | Representation (3) — I‑JEPA. Author's prediction: (1) ≈ (2) > (3), because item captions carry meaning [v3.13]. |

### 2.23a. E11f and related works on PRH (v3.15; verified 2026-12-05)

**Cheng et al. 2026 (Plato's Key).** Claim: orthogonal Procrustes + one common scale, fitted in closed form on < 5,000 shared facts, allow one frozen LLM to use the hidden state of another (subject key); 12 base LLMs, 8 families, 1.5–27B, 20 pairs; median transfer accuracy 41% (34–46%) vs. 55% for self-swap; ridge/MLP rarely better; layer selection by mKNN yields 4.5%. What we test: E11f transfers not a fact but knowledge about a person (IPIP-4 profile) and measures **transfer share** relative to P1 and its "own" reader; their 73% of self-swap is a benchmark for the prediction "≥ 0.5 within family". Their observation "mKNN ≠ functional transfer" directly concerns E11a/E11b (we measure mKNN) and E11d (link between similarity and behavior). Their layer selection by validation — in our case the layer is fixed in advance (middle and last), so numbers are not directly comparable.

**Murphy & Brostow 2026 (J-space).** Claim: J-spaces of 23 LLMs (160M–32B), Qwen3-VL, SDXL and 19 ViT classifiers coincide approximately up to rotation (Procrustes on a subset of words transfers to new words; rotation recovers ≈ 92% of the best linear mapping). What we test: the "text↔image" pair in E11f and E11e/H18 — whether our transfer aligns with their "language ↔ vision via one rotation" on people, not on words.

**Balestriero & LeCun 2026.** Claim: JEPA on "good views" converges to one rotation (theorem); next-token is JEPA with "bad views", therefore LLMs align with vision only due to scale (42 times more data; textual JEPA 109M outperforms LLMs up to 72B). What we test: the LLM↔I-JEPA pair in E11f and outcomes H18 ((3) vs. (1)/(2)); for H17 — this is no longer a pure "counterposition" of LeCun to PRH, but its evidential variant under conditions on views.

**Koepke et al. 2026 (Back into Plato's Cave).** Claim: mutual-kNN on 1,024 pairs captures only coarse structure; at data scale (WIT-1M, LAION-15M) alignment drops if k does not grow proportionally; growth with LLM strength saturates. What we test: our E11a/E11b — 50 items and 400 people, i.e., small n, as in the original PRH; their criticism obliges reporting on several k and zero permutations, not a single number. For E11e/H18 — expect coarse, not fine, coincidence.

**Doshi et al. 2026.** Claim (on PCFG and OLMo‑3‑7B, Mistral‑7B synthetics): representation similarity (common neighborhood geometry) arises from a common hierarchy, alignment (common coordinates) — only with sufficient "mixed" signal; similarity peaks in middle layers. What we check: E11f measures precisely alignment (rotation), E11a — similarity; divergence of the two metrics in our data is an expected, not paradoxical, outcome. The middle layer in E11f agrees with their prediction.

**LeCun 2022.** Only metadata (Semantic Scholar); formulation H17 "text provides only the part of the world expressed in language" was not verified against the text.

### 2.24. Transfer and retest: 100NP, HEXACO, Twin (E8, D′; no time)

| Article | Type | What links |
|---|---|---|
| Henry 2022 | data; metric | Source of our HEXACO retest data; item reliability as ceiling [RV]. |
| Lee & Ashton 2018 | data | HEXACO‑100 instrument [RV]. |
| Henry & Mõttus 2025; OSF 2021 data | data | 100NP T1/T2; authors — Henry & Mõttus, not "Mõttus et al. 2024" [AU]. |
| Toubia 2025 | data | Twin‑2K‑500, BFI‑44 wave 1 [EX §1]; full text not checked [NR]. |
| John & Srivastava 1999 | data | BFI‑44 [RV]. |
| Brockbank et al. 2025 | data | For Twin, specification requires Brockbank archive ("his cloud does not yield it") [EX §1]. Audit conclusions [PA] do not transfer. |
| Ahn 2026 (IMS) | method; benchmark | G‑decomposition of retest: stable part 61.2%, "person × item" 54.8 pp vs. 6.4 pp for person [NR §2.1]. We: same share on 100NP and HEXACO; skipping "should not", calculation is cheap [GAP §7]. |
| Mõttus 2019 | benchmark B3 | Residual stability, median .23–.34 → repeat on 100NP and HEXACO [EX §5]. |
| Arterberry et al. 2014 | method (interpretation) | G‑study BFI‑44 with three administrations separates measurement chance component [PA]; sample for G‑decomposition. |
| Park et al. 2024; Toubia 2025 | benchmark B8 | Normalization by retest ceiling (Twin W1–W4, 100NP, HEXACO) [EX §5]; in Park — individual predictions vs. retest [RV]. |
| Deng, Ye, Candogan | limitation (pilot) | Twin W4, purchases [PR‑pilot]; transfer to another task type. |

### 2.25. Benchmarks — replications of published results (EX §5; all after E7, protocol before launch)

| Code | Article | Type | What we replicate and what we add |
|---|---|---|---|
| B1 | Ahn 2026 (IMS) | benchmark | Item mean ≥ LLM (Table 2A); ridge vs. LLM in de-centered R² (number — verify, §0); permutation of predictions; G-decomposition. We add equal input, C̃, L/D. Data: Twin, IPIP-4, 100NP, HEXACO. |
| B1 | Toubia 2025 | data | Twin — common corpus with IMS [NR]. |
| B2 | Grimmond 2025 | benchmark | Response style predicts hidden domain (Fig. 4B, log-likelihood, no exact numbers) [NR]. Their marginal model is better than the model-free one for O, C, and A [NR §2.4] — C is precisely our target. We: PS vs. PS + 4 domains, MSE; comparison with P4 and C. |
| B3 | Mõttus 2017/2019 | benchmark | Stability of item residuals; 100NP, HEXACO. |
| B4 | Suh 2026 (GEMS) | benchmark | Setting 1 on Twin (direct replication) and IPIP-4; variant accuracy; we add ridge and P1 and T5 as our analog. |
| B4 | Mazumder 2010 | method | MF competitor for B4 — soft-impute (interpretation: GEMS uses MF; our MF is P6). |
| B4 | Toubia 2025 | data | Twin-2K. |
| B5 | Li 2026 (Aplaud); Tan 2024 (OPPU) | benchmark | General vs. personal LoRA, MSE; we add P1, P4, permutation; our result is opposite. |
| B6 | Sui 2026 (LINEUP) | benchmark | Energy of LoRA updates vs. pseudo-users; IPIP-1…3 (Appendix F). |
| B7 | Xu 2026 (VISTA) | benchmark | Control "latent stranger" (+8.7 p.p.); all corpora (Appendix F). |
| B8 | Toubia 2025; Park 2024 | benchmark | Normalization by retest ceiling. |
| B9 | — | benchmark | "Semantic predictability of item correlations" = E10; **original not named in specification** → gap. |
| B10 | Gerlach 2018 | benchmark | 4 types by GMM with enrichment vs. shuffled zero (Fig. 2b); how many types survive a 20-item history. |
| B10 | Katahira 2020; Freudenstein 2019; Gerlach 2019 | counterposition | Critique and response; Gerlach's zero density model is mandatory [CL §4]. |
| B11–B13 | Cleveland & McGill; Valdez & Mehrabian; Ćwiek | benchmark | Visual encoding norms, only under E9-M2 [EX §5] — (verify: none have been unsealed). |

---

## 3. View "by article"

In short: experiment — role. Details — in §2.

**Ahn, Mao, Lee 2026 (IMS)** — closest predecessor by subject and evaluation method [NR §6, GAP §7].
- B1 — full repetition; P1 — main competitor; P4 — "reference" becomes a competitor on equal input.
- L/D, H10 (R5‑mc), H15, H17 — motivation for separating level and information; "A gain at one level…".
- R5 and H1/H1+ — direction already known; H2b — forecast for "≈ 10 % signal".
- C/C̃ — their permutation between people versus our within-person; amplitude.
- E1, negative control — their null as an analog.
- S1p — "no one has tested intersection with the cohort model".
- T1, T2, T5/H11c, E11c — fine-tuning does not restore the signal (qualitatively).
- E8 — G‑decomposition of retest; T1 — 58 % on the same items versus our other items.
- H4/N\* — triviality when X is worse than average; H14 — scale 14B/GPT‑4.1; H16 — contraposition.
- E11b/E11d — level dominates (interpretation); V‑M2‑lite — same direction for VLM (interpretation); IPIP‑5 — contrast by design.

**Holtdirk et al. 2026 (ICL‑imputation)** — strongest competitor to the thesis "text versus cohort" [GAP §7].
- R5‑icl/H12 — direct repetition on equal input; R5 — arm without cohort (interpretation).
- E2 — MICE/TabPFN as missing competitors; S1p — combination not tested.
- H4/N\*, H16 — cost in computations, "at best competitive"; Holm — they also use it.

**Holtdirk et al. 2025 (KONVENS)** — H4/N\* (boundary: small biased samples), H16 (motivation), T2 and T5 (≈ CatBoost with representative sample). Abstract only.

**Suh, Moon, Chang 2026 (GEMS)** — the only analog that can refute "no LLM approach" [RG §4].
- B4, T5/H11 — decisive repetition of class 7–8B; T2/R3 — "strongest objection".
- P6 — MF as our competitor; P7 — XGBoost on demographics (different input).
- Accuracy metric of the variant; H9 — Setting 3 not repeated.
- H1 — R5 "loses by construction"; H10b, S1p — refutation will coincide with GEMS in direction.
- H14, E6, T1 — boundary by scale; N\* — computations (check Fig. 3); IPIP‑5 — design contrast.

**Li et al. 2026 (Aplaud)** — closest by object (personal PEFT on surveys).
- T1, B5, E6 — "personal better than general" versus our "worse than pooled and worse than ridge".
- C — they lack control by permutation; P6 — CF "inapplicable"; T2 — their general LoRA as analog of R3; T5, H14 — class 7B.

**Tan et al. 2024 (OPPU)** — T1 (adapter structure), E6 (recipe), B5, T5 (why amortized and not OPPU), pilot. Only abstract is open.

**Abdurahman et al. 2024 (JPSP)** — H9‑b (competitor and specification), positive control r 0.45/0.37, "native" metric r within people, T0 (interpretation), S1p (Holm family member), negative control (bias at zero), E11a (same embeddings), T1 (interpretation of the adapter as personal reading of item texts, v3 §9), IPIP‑5 (verify whether it is the same archive in Study 3).

**Grimmond, Brown, Hawkins 2025** — PS (substitute for their model), PS+P4, B2, C (main alternative), E1/N0 (interpretation), goal rotation (interpretation), V‑M1 (planned but not implemented competitor), T1 (alternative), IPIP‑5 and leakage (same archive).

**Mõttus et al. 2017 / 2019** — C/C̄/C̃ (name and motivation), E1 (N1/N2 and decomposition of "loadings / nuances"), P2 (via Seeboth, Stewart), T1 (retest), B3, E8, H15 (interpretation).

**Huh et al. 2024 (PRH)** — E11a (method, metric, code), E11b (N_eq), E11c, E11d (verify link with quality), E11e and H18 (convergence of vision and language), H17 and H14 (scale), H15, V‑M2‑lite (argument to retain images).

**Dawid & LeCun 2024** — H17 (second position), H18/E11e (JEPA path), H14 (scale does not help), H16 and T5 (prediction "level does not learn", interpretation). Formulation in v3.12 — per LeCun 2022 (verify).

**Assran et al. 2023 (I‑JEPA)** — E11e and H18: third image reader.

**Toubia et al. 2025 (Twin‑2K‑500)** — E8, T1 (Twin not confirmed), B1, B4, B8 (data), T5 (their fine‑tuned GPT‑4.1‑mini in IMS — interpretation).

**Park et al. 2024** — R5 (motivation), L/D and H10 (variance compression — verify version), E10/E11 (inflated item correlation — verify), B8.

**Goldberg 1992** — all IPIP experiments and IPIP‑5 (instrument), E1 (generator), E11a (item texts).

**Elleman et al. 2020** — P4 (justification of ridge), P5, P7, E2.

**Austin et al. 2006** — PS (motivation), V‑M1/H13 (name "mixture of manners"), C and T1 (alternative).

**Gerlach et al. 2018** — V‑M1/H13 (motivation and prediction of weak types), V‑M2 (type as carrier of knowledge; removed after K = 1), B10.

**Freudenstein et al. 2019; Gerlach et al. 2019** — H13, B10 (dispute; both texts did not open — verify).

**Katahira et al. 2020** — H13 (K > 1 possible without clusters), B10.

**Henry et al. 2022 (HEXACO)** — E8/D′, T1 (52 pairs, zero in CI), B3, B8 (reliability ceiling), IPIP‑5 and leakage (external corpus D′).

**Henry & Mõttus 2025 (100NP) + OSF 2021** — E8/D′, T1 (+0.055), E6, R5 on 100NP [EX E8], B3, B8, IPIP‑5 (D′).

**Mazumder et al. 2010** — P6 (soft‑impute), B4 (MF competitor, interpretation).

**Holm 1979** — H1+, H2b, H3/S1p, H10, H12a; family X is fixed by the IPIP‑5 manifest.

**Works outside .bib (briefly).**
- Mõttus 2019 — C, E1, T1, B3, E8. Seeboth & Mõttus 2018, Stewart 2022 — P2 vs P4.
- Baumgartner & Steenkamp 2001, Van Vaerenbergh & Thomas 2013, Soto 2008, PMC8850762 — PS, C, T1.
- John & Srivastava 1999 — Twin/BFI‑44 (E8, T1). Lee & Ashton 2018 — HEXACO (E8).
- Schafer & Graham 2002 — P4, R5‑icl. Stekhoven & Bühlmann 2012 — P7 (interpretation).
- Argyle 2023, Abdurahman 2024 (PNAS Nexus), Serapio‑García 2025 — R5. Bisbee 2024 — R5, L/D, R5‑cal, C̃, H15. Binz 2025 (Centaur) — T2, T5.
- Sui 2026 — C, E1, T1, T5‑perm, negative control, E11c, B6. VISTA — C, T1, T5, H16, N*, B7.
- Kim & Lee — P6, T0, H9, R5‑icl, T5, S1p, H16, E11a. Di Cursi — P0, R5. Lehtonen — H9‑a. Vu 2020 — T0, R5 (boundary).
- Asendorpf 2003, Kerber 2021, Ghahramani & Jordan 1993, Vermunt / Si & Reiter / Vidotto, Casella 2024, Xu 2020, Sarwar 2002 — V‑M1 (Casella also P5, P7).
- Chernoff 1973, Morris 2000, Fuchs 2017, SuperTML/IGTD, Medeiros Neto 2023, Daswani 2024, Rahmanzadehgervi 2024 — V‑M2‑lite (Chernoff, Daswani, Rahmanzadehgervi also E11e). TabLLM — V‑M2, R5‑icl, H16, N*.
- Cleveland & McGill, Valdez & Mehrabian, Ćwiek — B11–B13.
- Meta‑LoRA, WASP — C, T1. Deng et al. — T1 (pilot), E8. Arterberry 2014 — C, E8, B3. Brockbank 2025 — E8 (Twin archive), T1 (pilot).
- LeCun 2022 — H17.

---

## 4. Gaps

### 4a. Experiments and links without literary support (or only with our interpretation)

1. **P3, factorial model with conditional expectation** — not a single reference to the method. A standard work on predicting items from a factorial model (conditional expectation in FA / IRT) is needed; it is absent in the sources.
2. **P4‑CV and selection of α by CV** (v3.4 §6) — no support; Elleman 2020 justifies ridge, but not shrinkage.
3. **S1p — partial correlation along the regularization path** (v3.4 §2) — no analogs found. It is worth searching for literature on forecast encompassing tests and on forecast stacking; no specific works are in the sources.
4. **Calibration of permutation contrasts** (E1, negative goal v3.4 §4: coverage 78/100, boundary 0.25·C̄) — only zero analogs (IMS, Sui), without works on power and coverage of such tests.
5. **Control of leakage into training and memorization of the public archive during pretraining** (v3.4 §5, v3.1 §5) — not a single reference on data contamination for survey archives.
6. **R5‑mc / R5‑cal / R5‑stack** — no literature on recalibration or stacking of LLM survey predictions on a cohort; Holtdirk 2026 only compares.
7. **H16, hybrid X‑cal_N** — support is only indirect (TabLLM, KONVENS, VISTA). No works on calibration of LLM priors on a small cohort are in the sources.
8. **N\* as an "exchange rate"** — no direct analog of "how many people a model is worth"; links to GEMS/Holtdirk (computations) are an interpretation.
9. **v3.5/v3.5.1, sensitivity of T5 to the recipe and underfitting** — no literature on fine-tuning recipes for questionnaire prediction.
10. **B9, "semantic predictability of item correlations" (= E10)** — the original is not named in the specification; no reference.
11. **E11d, link between kernel similarity and task quality** — it is unknown whether PRH claims this (verify against the PDF).
12. **r of the profile** (secondary metric R7) and **signal SD** in the tolerance — without literature.
13. **S‑dup (duplicates of 50‑vectors)** and straight-line responses — no reference on careless responding / straightlining.

### 4b. Competitors named in the literature but not implemented

- Grimmond 2025 scale bias model (PS — substitute) — for PS, B2, V‑M1.
- MICE PMM, MICE Forest, TabPFN‑3 (Holtdirk 2026) — for E2, R5‑icl.
- MissForest (Stekhoven & Bühlmann; Casella 2024) — P7 only an analog.
- GEMS (graph "people — options") — for B4/T5.
- Kim & Lee (embeddings of questions and respondents) — for H9 and T0.
- OPPU‑7B on our input — E6 awaits GPU.

### 4c. Facts that need to be verified against the PDF before citation

- IMS: number of ridge 15.35 % / 9.00 % (fork [GAP] and [NR], §0); do not use "5.67 → 0.52".
- OPPU: recipe details (only the abstract is open).
- Park et al.: which version yields "variance compression and inflated item correlation" (v1 or v4).
- Freudenstein 2019 (42 %, by retelling), Gerlach 2019 (answer content), Asendorpf 2003, Austin 2006, Sarwar 2002, Morris 2000, Fuchs 2017 — only abstracts or secondary retellings.
- Abdurahman JPSP Study 3 — whether it is the same IPIP‑FFM archive.
- GEMS Fig. 3 (calculations).
- LeCun 2022 vs Dawid & LeCun 2024 — where exactly position H17 is.
- Holtdirk 2026 — how the input of the target respondent is described (in the open part "not tested" [GAP]).
- Toubia 2025, 100NP (Henry & Mõttus 2025) — full texts were not opened [NR].

### 4c. Articles worth finding (search directions, without specific references)

- Predicting items by factor model or IRT for an individual person — support for P3 and CAT‑competitor (VISTA uses 2PL IRT/CAT).
- SAPA and "massively missing completely at random" (mentioned in [PM] as the same task under a different name) — support for the ladder and N\*.
- Tests of prediction coverage and stacking — for S1p and R5‑stack.
- Contamination of LLM training data by public survey archives — for v3.1 §5 and v3.4 §5.
- Calibration or post‑stratification of LLM survey predictions by a small sample of people — for H10 and H16.
- Literature on careless responding and straight‑lining — for S‑dup.
- Primary source of B9 (semantic prediction of item correlations from texts) — for E10/E11a.
- Works on whether PRH links representation similarity to task quality — for E11d.

### 4d. What is consciously not transferred

Works from `prior-art-audit.md` (Brockbank as result, Hofmann et al. REALM 2025, Meng et al., Liu et al. RoboCasa, Van Hasselt 2010, Qian, Glasserman & Yao, Jethani, SIMPA) relate to a removed experiment on text selection. Only the description of Arterberry 2014 (interpretively) and the Brockbank archive as a data source are used here. Discarded analogous works (Liu et al. 2511.03235, "Unlocking Latent Personalization" 2609.33182, SubPOP, "Specializing LLMs to simulate survey response distributions") do not participate in the matrix [NR, GAP].
