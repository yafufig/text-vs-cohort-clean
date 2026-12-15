## Appendix D. All hypotheses tested

Every numbered hypothesis tested in the study. H44–H47, H57 and H57b reuse ANES and GSS answers already analysed in earlier sections; they are listed below the table and not counted. Estimates and intervals are copied from Section 5 (Tables 9–34) and from `knowledge/_meta/log.md`. Δ > 0 means the language-model approach is worse than the reference.

| ID | Claim (one line) | Data (sample) | Outcome: key estimate [95% CI] | Section |
|---|---|---|---|---|
| H1 | No text/LoRA/prompt reader X beats ridge P4 by more than 0.02 MSE (every X: L > −0.02) | IPIP-5 test, 1,600 | **held**: Δ to P4 from +0.0583 [+0.0440, +0.0728] (R3) to +0.5760 [+0.5419, +0.6115] (T1); R5 +0.1622 to +0.3004 | 5.2 (Tables 9–10) |
| H1+ | Sharpened H1: every X is worse than P4 by more than 0.10 (L > +0.10) | IPIP-5 test, 1,600 | **did not hold**: R3, Qwen3-4B-Base +0.0583 [+0.0440, +0.0728], Holm p < 0.001 | 5.2 (Tables 9–10) |
| H2a | P4 pairs answers with items better than X: C̃̄(P4) − C̃̄(X), L > 0 | IPIP-5 test, 1,600 | **held**: T1 +0.0666 [+0.0508, +0.0828]; R3 +0.0650 [+0.0502, +0.0800]; T5-9B real +0.0285 [+0.0179, +0.0394] | 5.2 (Tables 9–10) |
| H2b | Trained readers pair above zero (L > 0); prompted R5 pairing is equivalent to zero (90% CI within ±0.25·C̄(P4)) | IPIP-5 test, 1,600 | **did not hold**: R5 Gemma-4-31B-it 0.0144 [0.0045, 0.0245], Holm p 0.043 (uses the history); not robust to duplicate exclusions | 5.2 (Tables 9–10), 5.3 |
| H3 | X's pairing is a subset of ridge's (S1p, Holm) | IPIP-5 test, 1,600 | **insufficient precision**: T1 +0.0048 [−0.0097, +0.0193]; R3 +0.0154 [+0.0016, +0.0292], p 0.058; T5-9B +0.0140 [−0.0042, +0.0323]; R5 Gemma +0.0060 [−0.0100, +0.0220] | 5.2 (Tables 9–10) |
| H4 | A prompted model is worth few people: N\*₀ ≤ 50 for every R5 (does not hold if > 200) | IPIP-5 test, 1,600 | **held**: N\*₀ 10, 10, 20, 10 (Qwen, DeepSeek, GLM, Gemma) | 5.2 (Tables 9–10), 5.4 (Table 12) |
| H5 (incl. H5b) | Picture-encoded history read by hosted VLMs beats a flipped mapping | — | **not run**: dropped (pictures moved to method V); not tested on IPIP-5 | 5.3 (Table 11, row F) |
| H6 | VLM after training (not part of conclusions) | — | **not run**: dropped | 5.3 (Table 11, row F) |
| H7 | Types are recognisable in pictures (odd-one-out accuracy > 1/3) | — | **not run**: dropped | 5.3 (Table 11, row F) |
| H8 | Picture embedding is faithful: MSE(U6) − MSE(kNN on six numbers), U < 0.02 | — | **not run**: dropped | 5.3 (Table 11, row F) |
| H9 | R5 beats the best no-cohort rival on new items (U < 0) | IPIP-5 test, 1,600 | **did not hold**: DeepSeek +0.0212 [+0.0019, +0.0399], p 0.048; Gemma +0.0293 [+0.0131, +0.0447], p < 0.001 (GLM −0.1088 [−0.1277, −0.0905]) | 5.2 (Tables 9–10) |
| H10a | A prompt adds nothing beyond the cohort mean: MSE(R5-mc) − MSE(P1), L > −0.02 | IPIP-5 test, 1,600 | **insufficient precision**: Gemma −0.0072 [−0.0219, +0.0070]; not robust to duplicates (both S-dup: held) | 5.2 (Tables 9–10) |
| H10b | A prompt adds nothing to ridge: MSE(R5-stack) − MSE(P4), L > −0.005 | IPIP-5 test, 1,600 | **held**: +0.0011 [−0.0019, +0.0041], +0.0005 [−0.0024, +0.0035], +0.0023 [−0.0014, +0.0058], −0.0006 [−0.0039, +0.0027]; S-stack held | 5.2 (Tables 9–10) |
| H10c | Level share of the loss; R5-cal − P4 against 0.10 (descriptive) | IPIP-5 test, 1,600 | **descriptive**: R5-cal − P4 +0.0627 to +0.0974; level share 0.77–1.03 | 5.2 (Table 10) |
| H11a | A strong adapter T5 is not better than ridge: MSE(T5) − MSE(P4), L > −0.02 | IPIP-5 test, 1,600 | **held**: T5-9B real +0.0177 [+0.0076, +0.0276] | 5.2 (Tables 9–10) |
| H11b | T5 adds nothing to ridge: MSE(T5-stack) − MSE(P4), L > −0.005 | IPIP-5 test, 1,600 | **insufficient precision**: −0.0023 [−0.0076, +0.0028]; S-stack −0.0052 [−0.0085, −0.0020], also insufficient precision | 5.2 (Tables 9–10) |
| H11c | T5 learns the pairing from data: C̃̄(T5) − C̃̄(T5-perm), L > 0 | IPIP-5 test, 1,600 | **held**: +0.0535 [+0.0412, +0.0661] | 5.2 (Tables 9–10) |
| H12a | Model with cohort in context (R5-icl) not better than ridge, L > −0.02 | IPIP-5 test, 800 | **held**: +0.1717 [+0.1455, +0.1984] to +0.2853 [+0.2524, +0.3192] | 5.2 (Tables 9–10) |
| H12b | R5-icl adds nothing to ridge: R5-icl-stack − P4, L > −0.005 | IPIP-5 test, 800 | **held**: +0.0088 [+0.0029, +0.0147] to +0.0159 [+0.0116, +0.0203]; S-stack held | 5.2 (Tables 9–10) |
| H12c | R5-icl pairing above zero: C̃̄(R5-icl), L > 0 | IPIP-5 test, 800 | **insufficient precision**: −0.0022 [−0.0136, 0.0092] to 0.0040 [−0.0108, 0.0190] | 5.2 (Tables 9–10) |
| H13 | Response-style mixtures V-M1 beat P4 by > 0.01 (forecast: failure) | IPIP-5 test, 1,600 | **did not hold** (as forecast; CV selected K = 1 in both histories): −0.0021 [−0.0030, −0.0013] | 5.2 (Table 9); 4.1 |
| H14 | Exchange rate N\* and its rise with log model size (descriptive; forecast N\* ≤ 50) | IPIP-5 test | **descriptive**: ρ(T5) 0.77 [−0.77, 0.89]; forecast N\* ≤ 50 for every language-model X does not hold | 5.4 (Table 12) |
| H15 | Loss is level or structure: level share and C̃̄ ratio (descriptive) | IPIP-5 test | **descriptive**: level share +0.44 to +0.73 for prompted R5; C̃̄/C̃̄(P4) 0.50–0.73 for T5 2B–27B | 5.4 (Table 13) |
| H16 | A recalibrated LM prior beats the cohort envelope at some N ≤ 20 | IPIP-5 test | **insufficient precision**: best candidate R5-icl Gemma-4-31B-it Δ20 = +0.019 [+0.002, +0.034] | 5.4 (Table 14) |
| H16-G | Gemma-4-31B recalibrated on N = 100 beats min(P1, P4) on new people | IPIP-5 reserve rows 0–799, 800; candidate chosen from IPIP-5 Table 14 | **held**: Δ100 = −0.0186 [−0.0319, −0.0039]; a tuned envelope (Section 5.11) reverses it, +0.0126 [+0.0032, +0.0226] | 5.9 (Table 18); 5.11 (Table 20) |
| H16-G-100NP | H16-G transported to 100NP at N = 100; S-wide envelope mandatory | 100NP, 245 test; corpus used in earlier analyses | **held** against P1/P4: Δ100 = −0.0338 [−0.0487, −0.0100]; S-wide +0.0147 [−0.0003, +0.0309] (gain not established) | 5.10 (Table 19) |
| H17 | What scale improves: structure (kernel, C̃̄) or level L (descriptive) | IPIP-4 (T5 series, kernels) + IPIP-5 test run (R5) | **descriptive**: formally outcome (iii); R5 series ρ(L, log size) −1.0 (p 0.083), ρ(C̃̄) −0.2 (p 0.917), kernel 0.45 (p 0.667) | 4.5; 5.8 (Table 17) |
| H18 | Which person kernel (text, picture-in-LLM, I-JEPA) is closer to the real answers (descriptive) | IPIP-4, 400 people × 2 histories | **descriptive**: neither the LeCun pattern nor "all low"; text~picture CKA 0.683 / 0.765 within Qwen3.5-9B (no CI) | 4.6 summary; Appendix B |
| H19 | Means prompt beats P1 (the averages it was shown) | IPIP-5 reserve rows 800–1599, 800 | **did not hold** (4/4): +0.0822 [+0.0666, +0.0978] to +0.1533 [+0.1241, +0.1832] | 5.12 (Table 21) |
| H20 | Means prompt against P4-CV (two-sided: ridge ahead / model ahead) | reserve rows 800–1599, 800 | **ridge ahead** (4/4; forecast): +0.1880 [+0.1603, +0.2162] to +0.2590 [+0.2211, +0.2979] | 5.12 (Table 21) |
| H21 | Gemma's ten forecasts as extra predictors improve a tuned ridge at N = 50 | 400 IPIP-4 training people for fits; reserve rows 800–1599 for scoring | **did not hold**: +0.0052 [+0.0002, +0.0134] | 5.12 (Table 22) |
| H22 | Anchored means prompt, no reasoning, beats P1 | reserve rows 1600–2399, 800 | **did not hold** (4/4): +0.0167 [+0.0074, +0.0259] to +0.1188 [+0.1000, +0.1369] | 5.13 (Table 23) |
| H23 | Anchored means prompt with reasoning beats P1 | reserve rows 1600–1999 (first 400) | **insufficient precision** (3/3): Qwen −0.0160 [−0.0374, +0.0045]; Gemma +0.0051 [−0.0023, +0.0133]; GLM +0.0065 [−0.0121, +0.0257] | 5.13 (Table 23) |
| H24 | Models are less accurate than P4-CV on other traits (AGR, EST), Holm over 8 | reserve rows 2400–3199, 800 | **held** (8/8): +0.2935 [+0.2570, +0.3311] to +0.4477 [+0.3921, +0.5026] | 5.14 (Table 24) |
| H25 | Models against item means P1 (two-sided: ahead / behind) | reserve rows 2400–3199, 800 | **behind P1** (8/8): +0.1126 [+0.0636, +0.1611] to +0.3047 [+0.2394, +0.3711] | 5.14 (Table 24) |
| H26 | LLM item-correlation prior beats P4-CV on the same 50 people | reserve rows 3200–3999, 800; method and N chosen on IPIP-4 | **held**: Δ50 = −0.0265 [−0.0378, −0.0160] | 5.16 (Table 27) |
| H27 | Same prior transfers unchanged to 100NP at N = 50 | 100NP, 245 test; corpus not analysed with this method before | **held**: Δ50 = −0.0380 [−0.0532, −0.0226] | 5.17 (Table 28) |
| H28 | Cohort model COH beats each LLM respondent on GSS opinions (Brier), Holm over 4 | GSS 2024, 809 | **held** (4/4): +0.0261 [+0.0192, +0.0331] to +0.0737 [+0.0641, +0.0831] | 5.19 (Table 30) |
| H29 | LLM respondents against cohort marginals P1 (two-sided: ahead / behind) | GSS 2024, 809 | **mixed**: GLM-5.2 ahead −0.0122 [−0.0202, −0.0044]; DeepSeek +0.0064 [+0.0011, +0.0116], Qwen +0.0097 [+0.0002, +0.0192], Gemma +0.0354 [+0.0240, +0.0467] behind | 5.19 (Table 30) |
| H30 | LLM prior beats P4-CV at N = 50 on GSS opinions | GSS 2024, 1,788; method as H26 | **did not hold**: Δ50 = +0.0171 [+0.0147, +0.0201] | 5.20 (Table 32) |
| H31 | Four-model stereotype gap G on being a woman is below zero | GSS 2021–22, 600 fresh profiles | **held**: G = −0.097 [−0.200, −0.005] | 5.21 (Table 33) |
| H32 | Each model's Brier for "woman" is worse than COH's (Holm over 4) | GSS 2021–22, 600 profiles | **mixed**: held for 3/4 (DeepSeek +0.014 [+0.006, +0.022], GLM +0.017 [+0.009, +0.025], Gemma +0.009 [+0.003, +0.016]); Qwen +0.007 [−0.001, +0.015] did not hold | 5.21 (Table 33) |
| H33 | Nine-model stereotype gap G on being a woman is below zero | GSS 2016+2018, 900 profiles | **held**: G = −0.085 [−0.166, −0.004] | 5.22 (Table 34) |
| H33r | Same for the four models of H31 | GSS 2016+2018, 900 | **held**: G = −0.101 [−0.179, −0.020] | 5.22 (Table 34) |
| H33p | Nine-model paired gap vs COH on the same people is below zero | GSS 2016+2018, 900 | **held**: −0.095 [−0.106, −0.082] | 5.22 (Table 34) |
| H34 | Each model's Brier for "woman" is worse than COH's (Holm over 9) | GSS 2016+2018, 900 | **mixed**: held for 1/9 (GLM-5.2 +0.011 [+0.004, +0.018]); others +0.002 to +0.010, did not hold | 5.22 (Table 34) |
| H37 | Four-model caricature ratio R of group-swap effects (144 cells) exceeds 1 | GSS 2016–22, 150 base persons, 1,950 prompts | **did not hold**: R = 0.72 [0.67, 0.76] (flattening) | 5.23 (Table 35) |
| H38 | R > 1 per family (Holm over 4) | same | **did not hold** for all four: religion 0.74, race 0.81, nativity 0.15, sex 0.72 (upper bounds < 1) | 5.23 (Table 35) |
| H39 | R per model (descriptive) | same | descriptive: 0.55–0.86, all intervals below 1 | 5.23 (Table 35) |
| H40 | Each model's Brier on true profiles is worse than COH's (Holm over 4) | same | **held** 4/4: +0.013 to +0.026 | 5.23 (Table 35) |
| H41 | Each of four open-weight models' Brier on the ANES persona is worse than COH's (Holm over 4) | ANES 2024 fresh cross-section, 800 test people | **held** 4/4: +0.014 [+0.008, +0.020] (GLM-5.2) to +0.037 [+0.029, +0.046] (Qwen3.5-397B) | 5.24 (Table 36) |
| H42 | The nine-model ensemble's Brier is worse than COH's | same | **held**: +0.021 [+0.014, +0.028] | 5.24 (Table 36) |
| H43 | GPT-6.2 (ChatGPT website) is worse than COH on the same 200 people | ANES 2024, first 200 test people | **insufficient precision**: −0.003 [−0.014, +0.009] | 5.24 (Table 36) |
| H35 | The nine-model ensemble (means prompt) beats P4-CV | IPIP-5 reserve rows 4000–4316, 317 | **did not hold**: +0.099 [+0.060, +0.138] | 5.25 (Table 37) |
| H36 | Each of three high-reasoning models beats P4-CV (Holm over 3) | same | **did not hold** 3/3: +0.163 to +0.321 | 5.25 (Table 37) |
| H48 | Each of nine open-weight models is less accurate than COH on GSS 2024 spending items (Holm over 9) | GSS 2024, 1,208 | **held** 9/9: +0.039 to +0.151 | 5.26 (Table 38) |
| H49 | Forecast exchange rate: N\* ≤ 50 for at least 7 of 9 models | same | **held**: all 9 N\* ≤ 20 as published; corrected (one fit at a time) 7 of 9 ≤ 50, still held | 5.26 (Table 38), 5.33 |
| H50 | The models' N\* ranking transfers from ANES (Spearman ≥ 0.5) | same | **did not hold**: published −0.28 was undefined (nine tied values) and is withdrawn; corrected +0.34 with average ranks | 5.26, 5.33 |
| H51 | GPT-6.2 (web, 200 people) N\* ≥ 200 | GSS 2024, 200 | **mixed** (corrected; first reported as not holding, with N\* ≈ 26): N\* 257 [94, 788] ≥ 200 by point estimate; minus COH +0.021 [+0.008, +0.033], margin < 0.02 not met | 5.26 (Table 38), 5.33 |
| H54 | Across 13 GSS 2024 items, party predictiveness is negatively correlated with the models' loss to COH (Spearman ≤ −0.3) | GSS 2024, 800 | **did not hold**: +0.25 (p = 0.80) | 5.29 |
| H55 | For each of four models, COH ahead on ≥ 10 of 13 items | same | **held** 4/4: 12, 13, 10, 13 items | 5.29 |
| H56 | LLM correlation prior beats P4-CV at N = 50 on six GSS abortion items | GSS 2024, 630 (651 expected; see 5.30) | **did not hold**: +0.031 [+0.023, +0.038] | 5.30 |
| H58 | LLM correlation prior beats P4-CV at N = 50 on five GSS gender-role items (standard wording, mixed coding) | GSS 2024, 940 | **did not hold**: +0.038 [+0.027, +0.049] | 5.32 |
| H59 | LLM prior beats the data-only Ledoit–Wolf prior at N = 50 | same | **did not hold**: +0.036 [+0.026, +0.047] | 5.32 |
| H60 | Partisan-gap N\* exceeds individual N\* for ≥ 7 of 9 open models | GSS 2024, 12 items never used as targets (3 used as inputs in H30), 800 | **held**: 9 of 9 (gap 102 to ≈ 1,400; individual 22 to 154) | main 3.7 |
| H61 | Marginal N\* below individual N\* for ≥ 7 of 9 open models | same | **held**: 9 of 9 (marginal ≤ 36) | main 3.7 |
| H62 | Rankings by individual and partisan-gap N\* disagree (Spearman < 0.5) | same | **did not hold**: 0.73 | main 3.7 |
| H63 | Level-corrected individual N\* exceeds partisan-gap N\* (best rival) for ≥ 7 of 9 | GSS 2024, 12 further items never used as targets (1 used as input in H30), 800 | **held**: 9 of 9 | main 3.7 |
| H64 | Level-corrected individual N\* ≥ 100 for ≥ 7 of 9 | same | **held**: 9 of 9 (148–611) | main 3.7 |
| H65 | The level correction at least doubles individual N\* for ≥ 7 of 9 | same | **held**: 7 of 9 | main 3.7 |
| H66 | At N = 100 the level-corrected model beats the regression on the same people (95 % CI < 0) for ≥ 7 of 9 | same | **held**: 7 of 9 (−0.005 to −0.022) | main 3.7 |
| H67 | Halfway shrinkage toward the cell mean beats the original forecast (CI < 0) for ≥ 7 of 9 | ANES 2024, 12 items, 800 | **did not hold**: 6 of 9 (point 9 of 9) | main 3.7 |
| H68 | Halfway shrinkage beats the model's own cell mean (CI < 0) for ≥ 7 of 9 | same | **held**: 8 of 9 | main 3.7 |
| H69 | At N = 100 the level-corrected model beats the persona logit on the same people (CI < 0) for ≥ 7 of 9 | same | **did not hold**: 6 of 9 | main 3.7 |
| H70 | At N = 100 the level-corrected ensemble beats the best rival of the family on the same people (CI < 0) | same | **held**: −0.011 [−0.015, −0.007] | main 3.7 |
| H71 | Facet correction (sibling item) beats the global correction on unseen items (CI < 0) for ≥ 7 of 9 | IPIP-NEO-120 subset, 800 | **did not hold**: 0 of 8 tested (facet worse by 0.08–0.16 MSE); Gemma-4-26B not tested (gate) | main 3.9 |
| H72 | Multilevel correction within 0.005 of the best single correction and better than none for ≥ 7 of 9 | same | **did not hold** | main 3.9 |
| H73 | Multilevel-corrected ensemble beats the calibrated facet-score rival on unseen items | same | **held**: −0.144 [−0.161, −0.128] | main 3.9 |
| H74 | Population slope a: bootstrap upper bound < 1 for ≥ T − 1 models | ANES 2024, 12 items, 800 | **held**: 9 of 9 (a 0.18–0.58, median 0.41; COH 1.01) | main 3.12 |
| H75 | Evidence weight β relative to COH: upper bound < 1 for ≥ T − 1 models | same | **held**: 9 of 9 (β 0.34–0.73, median 0.59) | main 3.12 |
| H76 | Ensemble b ≥ median single b and ensemble B ≤ ½ median single B | same | **held**: b 1.11 vs 0.84; B 0.0005 vs 0.0019 | main 3.12 |
| H77 | Ensemble compression C ≥ 0.8 × median single C | same | **held**: ratio 1.03 | main 3.12 |
| H78 | Median cross-model correlation of item-option level errors > 0.5 | same | **held**: 0.89 | main 3.12 |
| H79 | Group-slope ratio exceeds marginal-slope ratio (vs COH) for ≥ T − 2 models | same | **held**: 9 of 9 | main 3.12 |
| H80 | Larger model of a family has larger a in ≥ (families − 1) of ≥ 3 families | same | **held**: 3 of 4 (Gemma reversed) | main 3.12 |

| H81 | Person calibration slope b: two-way (items × people) upper bound < 1 for ≥ T − 2 models | GSS 2024, 12 items, 800 | **held**: 7 of 9 (b 0.53–0.95) | main 3.13 |
| H82 | Median calibration slope of item levels in [0.75, 1.33] | same | **did not hold**: 0.58 | main 3.13 |
| H83 | Ensemble b within ±0.10 of the Corollary 3 prediction with ρ̄ fixed from H74–H80 | same | **did not hold**: predicted 0.90, observed 1.02 | main 3.13 |
| H84 | Two-parameter pilot repair beats level-only repair (n = 50) for ≥ T − 2 models | same + 400-person pilot pool | **did not hold**: 4 of 9 | main 3.13 |
| H85 | Two-parameter-repaired ensemble beats the persona logit on the same 50 pilot people | same | **held**: −0.034 [−0.038, −0.029] | main 3.13 |
| H86 | Median cross-model correlation of level errors after removing each model's linear fit > 0.5 | same | **held**: 0.61 | main 3.13 |

| H87 | Spanish prompts: b's two-way upper bound < 1 for ≥ T − 2 models | people and items of H81–H86 | **held**: 7 of 9 | main 3.13 |
| H88 | Spanish–English correlation of item-level errors > 0.5 for ≥ T − 2 models | same | **held**: 9 of 9 (0.58–0.98) | main 3.13 |

| H89 | English: b's two-way upper bound < 1 for ≥ T − 2 models | GSS 2024, 12 items, 800 people (572 seen in earlier blocks on other items) | **held**: 8 of 9 | main 3.14 |
| H90 | Spanish: same | same | **held**: 8 of 9 | main 3.14 |
| H91 | English–Spanish correlation of item-level errors > 0.5 for ≥ T − 2 models | same | **held**: 9 of 9 (0.79–0.99) | main 3.14 |
| H92 | Median residual cross-model correlation of level errors > 0.5 | same | **held**: 0.60 | main 3.14 |
| H93 | Exponent law b = ρ^(1−γ), with parameters fixed in advance, beats a fixed constant for ≥ T − 2 models | same | **held**: 7 of 9 | main 3.14 |
| H94 | γ of the nine-model average exceeds the median single-model γ | same | **held**: 1.03 vs 0.79 | main 3.14 |

| H95 | Within-group slope b_I: two-way upper bound < 1 for ≥ T − 2 models | GSS 2024, 12 items, 800 (149 never used + 651) | **held**: 7 of 9 | Part I 5 |
| H96 | Upper bound of b_I − b_G < 0 for ≥ T − 2 models | same | **did not hold**: 1 of 9 | Part I 5 |
| H97 | Pilot b_I > 1/2 agrees with whether personalisation helps on test for ≥ T − 2 models | same + 400 pilot | **held**: 9 of 9 (no model below 1/2; one side tested) | Part I 5 |
| H98 | Two-level recalibration beats level-only repair for ≥ T − 2 models | same | **did not hold**: 1 of 9 | Part I 5 |
| H99 | Two-level-repaired ensemble beats the better of persona logit and political ridge on the same 50 people | same | **held**: −0.042 [−0.047, −0.037] | Part I 6 |
| H100 | Two-level recalibration beats one-factor recalibration for ≥ T − 2 models | same | **did not hold**: 0 of 9 | Part I 5 |

| H101 | Median model–model person-level agreement exceeds median model–COH agreement | ANES 2024, 12 items, 800 | **held**: 0.73 vs 0.61 | Part I 8 |
| H102 | Median model–model agreement exceeds median model–answers agreement by ≥ 0.3 | same | **held**: 0.73 vs 0.24 | Part I 8 |
| H103 | Median model–model correlation of per-person Brier exceeds model–COH | same | **held**: 0.70 vs 0.61 | Part I 8 |
| H104 | Cross-validated Procrustes gain < 0.10 for ≥ T − 2 models | same | **held**: 9 of 9 | Part I 8 |
| H105 | Within-group b_I upper bound < 1 for ≥ T − 2 models | same | **held**: 9 of 9 | Part I 5, 8 |
| H106 | At least one model with b_I upper bound < 1/2 | same | **did not hold**: 0 of 9 (5 point estimates below 1/2) | Part I 8 |
| H107 | Lens model: abs(C) < 0.05 for ≥ T − 2 models (environment fitted on the cohort) | same | **held**: 9 of 9 | Part I 8 |
| H108 | The cross-validated linear model of the judge beats the judge for ≥ T − 2 models | same | **held**: 9 of 9 | Part I 8 |

| H109 | Fixed partial personalisation (t = 0.6) beats the personalised forecast, upper bound < 0, for ≥ T − 2 models | ANES 2024, 12 items, 800; t fixed from 99 earlier model-blocks | **held**: 5 of 7 | Part I 5 |
| H110 | It beats the model's group forecast, upper bound < 0, for ≥ T − 2 models | same | **did not hold**: 3 of 7 | Part I 5 |
| H111 | It beats both in point estimate for ≥ T − 2 models | same | **held**: 7 of 7 | Part I 5 |
| H112 | Difficulty-adjusted (partial) loss correlation model–model exceeds model–COH by ≥ 0.10 | same | **held**: 0.79 vs 0.64 | Part I 8 |
| H113 | Same for excess loss over the cohort shares | same | **held**: 0.84 vs 0.48 | Part I 8 |
| H114 | Embedding-space ridge readers (bge, Qwen-2B) beat the cohort shares | same | **did not hold**: neither | Part I 8 |
| H115 | Their within-group slope exceeds the median model's | same | met (2.1 and 24.9), but only because their forecasts barely vary; uninformative | Part I 8 |
| H116 | Their adjusted loss correlation with the models is below model–model | same | met (0.64, 0.23), same caveat | Part I 8 |

| H117 | Good-view JEPA aligns with the answers more than its next-token twin (mutual 10-NN) | ANES 2024 people of H109–H116; encoders trained on Flickr30k captions | **did not hold** as run; the good-view encoder had collapsed, so uninformative about good views | Part I 8 |
| H118 | Good-view JEPA aligns with the answers more than the bad-view JEPA | same | **did not hold** as run; same caveat | Part I 8 |
| H119 | Good views shift alignment from the LLM consensus toward the answers relative to next-token | same | met only degenerately (collapsed reader) | Part I 8 |
| H120 | Every text reader aligns with the LLM consensus more than with the answers | same | **held** (working readers 0.06–0.09 vs 0.02–0.03) | Part I 8 |

| H121 | Retrained good-view JEPA aligns with the answers more than its next-token twin | as H117–H120; lr 1e-4, clip 1.0, collapse gate passed by all three | **did not hold**: +0.002 [-0.001, 0.006] | Part I 8 |
| H122 | Good-view JEPA aligns with the answers more than the bad-view JEPA | same | **held**: +0.005 [0.001, 0.009] | Part I 8 |
| H123 | Good views shift alignment from the LLM consensus toward the answers relative to next-token | same | **held**: +0.019 [0.011, 0.025] | Part I 8 |
| H124 | Every text reader aligns with the LLM consensus more than with the answers | same | **held** | Part I 8 |

Note on H93–H94: b = ρ^(1−γ) is an identity once γ is defined by the spread ratio; H93 beat only a weak constant and H94 is nearly guaranteed by the linear-pool effect (main paper Section 3.14, Table 10).

Note on H74–H80: H74 and H75 are expected for any calibrated, less-informed forecaster, H77 is an identity and H76 is largely implied by convexity; see main paper Section 3.12, Table 8.

Further ANES tests (not counted below): **H44** (GPT-6.2 within ±0.02 of COH over 800) — not tested in the first run, gate failed (61/600 invalid; scraper fault); with P1 fill +0.018 [+0.011, +0.025]. **H45** (GPT-6.2 better than GLM-5.2) — not tested in the first run. After the scraper was fixed and the 68 affected people were asked again: H44 within margin, +0.009 [+0.003, +0.015] (COH significantly ahead); H45 held, −0.005 [−0.010, −0.001]. **H46** (COH ahead in all 12 elicitation cells) — held. **H47** (best variant vs the prompt of H41–H43) — descriptive: no variant improved by more than 0.004. Section 5.24b, 5.27.

Further GSS test (not counted): **H57** (prior beats P4-CV at N = 50 on the abortion items with directed wording) — insufficient precision, +0.0001 [−0.0022, +0.0021]; **H57b** (sign agreement ≥ 0.8) — held, 1.00. Section 5.31.

Counts: 129 hypotheses, of which 125 were tested and 4 were dropped before testing. 69 held (H122, H123, H124, H120, H109, H111, H112, H113, H101, H102, H103, H104, H105, H107, H108, H95, H97, H99, H89, H90, H91, H92, H93, H94, H87, H88, H81, H85, H86, H74, H75, H76, H77, H78, H79, H80, H73, H68, H70, H63, H64, H65, H66, H60, H61, H1, H2a, H4, H10b, H11a, H11c, H12a, H12b, H16-G, H16-G-100NP, H24, H26, H27, H28, H31, H33, H33r, H33p, H40, H41, H42, H48, H49, H55). 34 did not hold (H121, H117, H118, H110, H114, H106, H96, H98, H100, H82, H83, H84, H71, H72, H67, H69, H62, H1+, H2b, H9, H13, H19, H21, H22, H30, H35, H36, H37, H38, H50, H54, H56, H58, H59). 7 insufficient precision (H3, H10a, H11b, H12c, H16, H23, H43).
The remaining 16: 4 mixed (H29, H32, H34 per model; H51, first reported as not holding and mixed after the erratum of Section 5.33); 2 two-sided comparisons that ended on the forecast side (H20 ridge ahead, H25 behind P1); 6 descriptive (H10c, H14, H15, H17, H18, H39); 4 not run (H5–H8). The other 3 (H115, H116 and H119) are uninformative: they were met only through degenerate forecasts.
Note also that H81, H89 and H90 use the pooled person-level slope, which mixes group and within-group parts (Part I, Section 5).
Tests without an H number are not listed: the tuned envelope (Section 5.11), the Twin-2K-500 re-analysis (Section 5.15), the picture analyses of Appendix B and the image audits (Appendix B.0c–B.0d).

**Development runs not used in any conclusion.** Before 2026-12-04, development runs were made on earlier data: adapter rounds r2–r7, development checks on HEXACO and the 100NP sample, a second-wave check, sensitivity sweeps, a probe of Qwen-2.5 and two dry runs of the IPIP-5 analysis on IPIP-4. Their outputs remain in the repository under `adapter-identity-*` (for example `adapter-identity-r6-ipip4.json`, `adapter-identity-sensitivity-ipip.json`, `adapter-identity-wave2-hexaco.json`). They shaped the protocol in Section 3; every later test used data that these runs had not touched, and no number from them is reported as evidence.

**Node map.** Every hypothesis tests one node of the person tree or the item tree (main paper, Section 2).

| Hypotheses | Tree and node | What they test |
|---|---|---|
| H1–H16, H16-G, H19–H25, H35, H36 | item level × person leaf (personality) | respondent accuracy; level share; whether telling the averages or reasoning fixes level; other traits |
| H26, H27 | item × item structure (personality) | correlation prior from the model |
| H28, H29, H32, H34, H40–H48, H52–H55 | person leaf and group nodes (opinions) | respondent accuracy against the full-cohort regression; marginals; accuracy for a group (women) |
| H30, H56–H59 | person × item structure (opinions) | correlation prior on opinions |
| H31, H33, H33r, H33p, H37–H39 | group nodes (stereotype gap, group swaps) | how far forecasts for a group, or their change when one attribute is swapped, exaggerate the observed difference |
| H49–H51 | person tree, priced in people | forecast exchange rates |
| H60–H62 | root, group, cell and leaf | task-dependent exchange rate |
| H63–H66, H69, H70 | root level correction | level correction at small N |
| H67, H68 | leaf below cells (scale) | shrinkage of person-level deviations |
| H71–H73 | domain, facet and item nodes | transfer of corrections along the item tree |
| H81–H86 | every node, severe test | rival accounts of the reader; pilot repair |
| H74–H80 | every node: population level, person evidence, ensemble, items, groups, model size | the conservative-noisy reader model of Section 3.11 |

