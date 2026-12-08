<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# E11f — "Plato's key" for people (v3.15)

Status: exploratory, open IPIP-4 (test 0..399); IPIP-5 not used. Created 2026-12-06 08:12.

Transfer share = (MSE_P1 − MSE_transfer)/(MSE_P1 − MSE_own); "D → R": donor D reader on recipient R representations, rotated by key R→D (Procrustes + scale, fit 0–199). Evaluation: people 200–399; CI 95 % — bootstrap of people evaluations (1,000, seed 4343); "20 splits" — median [p10; p90]. Group share — pooled ratio Σ(MSE_P1 − MSE_transfer)/Σ(MSE_P1 − MSE_own) across group pairs (robust to small denominators; mean and median of pair shares — in JSON). Pair share is undefined if the CI of the gain of the recipient's own reader over P1 contains 0 (column "ref." below).


## Goal: 10 answers C

P1 (mean fits): MSE 1.432, profile r 0.40; P1 (cohort 2,000): MSE 1.432.


### Pair groups, layer last

| Group | pairs | share (fixed) | CI 95 % | 20 splits |
|---|---|---|---|---|
| size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text) | 12 | 1.11 | −2.60; 2.99 | 1.01 [0.89; 1.26] |
| base<->T5-real (Qwen3.5-9B) | 2 | 1.15 | −1.78; 3.17 | 1.00 [0.94; 1.13] |
| T5-real<->T5-perm | 2 | 0.98 | 0.58; 1.45 | 1.00 [0.78; 1.08] |
| text<->picture (same model; Qwen3.5-9B, gemma-3-4b) | 4 | 1.10 | −2.43; 4.13 | 0.92 [−0.55; 3.42] |
| LLM<->I-JEPA (picture L1a) | 8 | 0.86 | 0.68; 2.19 | 0.87 [−0.01; 2.01] |
| F3: T5-real -> Qwen3.5-9B | 1 | 1.21 | −2.21; 5.31 | 0.94 [0.76; 1.78] |
| F3: other bases (2B/4B/27B) -> Qwen3.5-9B | 3 | 0.94 | −3.09; 5.15 | 0.85 [0.71; 1.64] |
| check: Qwen3.5-9B e11e<->e11f (same model re-extracted) | 2 | 1.00 | 1.00; 1.00 | 1.00 [1.00; 1.00] |

### Pair groups, layer mid

| Group | pairs | share (fixed) | CI 95 % | 20 splits |
|---|---|---|---|---|
| size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text) | 12 | 0.99 | 0.52; 1.59 | 0.97 [0.94; 1.07] |
| base<->T5-real (Qwen3.5-9B) | 2 | 1.00 | 0.85; 1.54 | 0.97 [0.94; 1.03] |
| T5-real<->T5-perm | 2 | 0.93 | 0.61; 1.25 | 0.97 [0.94; 1.03] |
| text<->picture (same model; Qwen3.5-9B, gemma-3-4b) | 4 | 0.94 | −0.11; 2.60 | 0.83 [0.35; 1.15] |
| LLM<->I-JEPA (picture L1a) | 8 | 0.74 | 0.62; 1.20 | 0.83 [0.65; 1.01] |
| F3: T5-real -> Qwen3.5-9B | 1 | 1.22 | 0.44; 1.45 | 1.15 [0.96; 1.29] |
| F3: other bases (2B/4B/27B) -> Qwen3.5-9B | 3 | 0.87 | 0.14; 1.03 | 0.98 [0.87; 1.13] |
| check: Qwen3.5-9B e11e<->e11f (same model re-extracted) | 2 | 1.00 | 1.00; 1.00 | 1.00 [1.00; 1.00] |

### Own reader vs P1 (denominator of share) and benchmark on raw answers (v3.19 §6)

| Space | k | Own MSE | Gain vs P1 | CI 95 % | det. | Reference share [CI] | Profile r |
|---|---|---|---|---|---|---|---|
| **reference: 20 raw responses** | 20 | 1.379 | 0.053 | 0.027; 0.080 | — | 1 | 0.41 |
| Qwen3.5-9B|text|mid | 199 | 1.423 | 0.010 | 0.001; 0.018 | yes | 0.18 [0.03; 0.37] | 0.40 |
| Qwen3.5-9B|l1a|mid | 199 | 1.422 | 0.010 | −0.005; 0.025 | no | 0.20 [−0.10; 0.48] | 0.40 |
| Qwen3.5-9B|text|last | 199 | 1.426 | 0.007 | −0.007; 0.019 | no | 0.13 [−0.16; 0.39] | 0.40 |
| Qwen3.5-9B|l1a|last | 199 | 1.427 | 0.006 | −0.008; 0.018 | no | 0.10 [−0.17; 0.36] | 0.40 |
| gemma-3-4b-pt|text|mid | 199 | 1.428 | 0.004 | −0.005; 0.013 | no | 0.08 [−0.11; 0.24] | 0.40 |
| gemma-3-4b-pt|l1a|mid | 199 | 1.432 | −0.000 | −0.001; 0.001 | no (α at grid edge) | −0.00 [−0.03; 0.02] | 0.40 |
| gemma-3-4b-pt|text|last | 199 | 1.425 | 0.007 | −0.002; 0.015 | no | 0.13 [−0.05; 0.33] | 0.40 |
| gemma-3-4b-pt|l1a|last | 199 | 1.430 | 0.002 | −0.005; 0.009 | no (α at grid edge) | 0.04 [−0.14; 0.17] | 0.40 |
| I-JEPA|l1a|last | 199 | 1.419 | 0.014 | 0.003; 0.025 | yes (α at grid edge) | 0.26 [0.07; 0.50] | 0.40 |
| Qwen3.5-2B|text|mid | 199 | 1.429 | 0.003 | −0.008; 0.013 | no | 0.06 [−0.17; 0.25] | 0.40 |
| Qwen3.5-2B|text|last | 199 | 1.428 | 0.004 | −0.009; 0.015 | no | 0.08 [−0.21; 0.31] | 0.40 |
| Qwen3.5-4B|text|mid | 199 | 1.425 | 0.008 | −0.003; 0.017 | no | 0.14 [−0.06; 0.34] | 0.40 |
| Qwen3.5-4B|text|last | 199 | 1.425 | 0.007 | −0.003; 0.017 | no | 0.14 [−0.08; 0.35] | 0.40 |
| Qwen3.5-9B@e11f|text|mid | 199 | 1.423 | 0.010 | 0.001; 0.018 | yes | 0.18 [0.03; 0.37] | 0.40 |
| Qwen3.5-9B@e11f|text|last | 199 | 1.426 | 0.007 | −0.007; 0.019 | no | 0.13 [−0.16; 0.39] | 0.40 |
| Qwen3.6-27B|text|mid | 199 | 1.422 | 0.010 | −0.003; 0.024 | no | 0.20 [−0.08; 0.45] | 0.40 |
| Qwen3.6-27B|text|last | 199 | 1.429 | 0.003 | −0.008; 0.013 | no | 0.06 [−0.17; 0.25] | 0.40 |
| t5-9b-perm|text|mid | 199 | 1.425 | 0.007 | −0.003; 0.017 | no | 0.14 [−0.07; 0.34] | 0.40 |
| t5-9b-perm|text|last | 199 | 1.426 | 0.006 | −0.005; 0.017 | no | 0.12 [−0.10; 0.35] | 0.40 |
| t5-9b-real|text|mid | 199 | 1.420 | 0.012 | −0.003; 0.027 | no | 0.23 [−0.06; 0.50] | 0.40 |
| t5-9b-real|text|last | 199 | 1.424 | 0.008 | −0.008; 0.022 | no | 0.15 [−0.17; 0.45] | 0.40 |

Reference ≥ each hidden state reader (gain vs P1): yes (max own 0.014 for I-JEPA|l1a|last; reference 0.053; median of 20 splits 0.046).

Transfer in fractions of the reference (combined by group): last/size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text): 0.11; last/base<->T5-real (Qwen3.5-9B): 0.16; last/T5-real<->T5-perm: 0.13; last/text<->picture (same model; Qwen3.5-9B, gemma-3-4b): 0.11; last/LLM<->I-JEPA (picture L1a): 0.15; last/F3: T5-real -> Qwen3.5-9B: 0.15; last/F3: other bases (2B/4B/27B) -> Qwen3.5-9B: 0.12; mid/size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text): 0.14; mid/base<->T5-real (Qwen3.5-9B): 0.21; mid/T5-real<->T5-perm: 0.17; mid/text<->picture (same model; Qwen3.5-9B, gemma-3-4b): 0.11; mid/LLM<->I-JEPA (picture L1a): 0.14; mid/F3: T5-real -> Qwen3.5-9B: 0.22; mid/F3: other bases (2B/4B/27B) -> Qwen3.5-9B: 0.16.

## Objective: 20 history responses

P1 (average fits): MSE 1.386, profile r 0.48; P1 (cohort 2,000): MSE 1.378.


### Pair groups, last layer

| Group | pairs | fraction (fixed) | CI 95 % | 20 splits |
|---|---|---|---|---|
| size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text) | 12 | 0.60 | 0.58; 0.62 | 0.56 [0.51; 0.61] |
| base<->T5-real (Qwen3.5-9B) | 2 | 0.77 | 0.75; 0.79 | 0.77 [0.75; 0.78] |
| T5-real<->T5-perm | 2 | 0.81 | 0.80; 0.83 | 0.81 [0.80; 0.82] |
| text<->picture (same model; Qwen3.5-9B, gemma-3-4b) | 4 | 0.49 | 0.45; 0.52 | 0.52 [0.48; 0.55] |
| LLM<->I-JEPA (picture L1a) | 8 | 0.28 | 0.23; 0.31 | 0.25 [0.22; 0.29] |
| F3: T5-real -> Qwen3.5-9B | 1 | 0.72 | 0.70; 0.75 | 0.72 [0.70; 0.75] |
| F3: other bases (2B/4B/27B) -> Qwen3.5-9B | 3 | 0.60 | 0.57; 0.63 | 0.54 [0.49; 0.58] |
| check: Qwen3.5-9B e11e<->e11f (same model re-extracted) | 2 | 1.00 | 1.00; 1.00 | 1.00 [1.00; 1.00] |

### Pair groups, mid layer

| Group | pairs | fraction (fixed) | CI 95 % | 20 splits |
|---|---|---|---|---|
| size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text) | 12 | 0.79 | 0.77; 0.80 | 0.77 [0.75; 0.79] |
| base<->T5-real (Qwen3.5-9B) | 2 | 0.91 | 0.91; 0.92 | 0.91 [0.90; 0.92] |
| T5-real<->T5-perm | 2 | 0.90 | 0.89; 0.91 | 0.90 [0.89; 0.90] |
| text<->picture (same model; Qwen3.5-9B, gemma-3-4b) | 4 | −0.07 | −0.16; 0.00 | 0.12 [−0.27; 0.26] |
| LLM<->I-JEPA (picture L1a) | 8 | −0.01 | −0.09; 0.06 | 0.08 [−0.10; 0.14] |
| F3: T5-real -> Qwen3.5-9B | 1 | 0.90 | 0.89; 0.91 | 0.90 [0.89; 0.91] |
| F3: other bases (2B/4B/27B) -> Qwen3.5-9B | 3 | 0.75 | 0.72; 0.77 | 0.71 [0.69; 0.74] |
| check: Qwen3.5-9B e11e<->e11f (same model re-extracted) | 2 | 1.00 | 1.00; 1.00 | 1.00 [1.00; 1.00] |

### Own reader versus P1 (fraction denominator) and reference on raw responses (v3.19 §6)

| Space | k | Own MSE | Gain vs P1 | CI 95 % | det. | Reference share [CI] | Profile r |
|---|---|---|---|---|---|---|---|
| **reference: 20 raw responses** | 20 | 0.000 | 1.386 | 1.298; 1.470 | — | 1 | 1.00 |
| Qwen3.5-9B|text|mid | 199 | 0.325 | 1.060 | 0.994; 1.125 | yes (α at grid edge) | 0.77 [0.75; 0.78] | 0.89 |
| Qwen3.5-9B|l1a|mid | 199 | 0.358 | 1.028 | 0.967; 1.087 | yes (α at grid edge) | 0.74 [0.73; 0.76] | 0.88 |
| Qwen3.5-9B|text|last | 199 | 0.403 | 0.983 | 0.920; 1.047 | yes | 0.71 [0.69; 0.73] | 0.86 |
| Qwen3.5-9B|l1a|last | 199 | 0.487 | 0.899 | 0.843; 0.955 | yes (α at grid edge) | 0.65 [0.63; 0.67] | 0.83 |
| gemma-3-4b-pt|text|mid | 199 | 0.341 | 1.045 | 0.979; 1.105 | yes | 0.75 [0.74; 0.77] | 0.88 |
| gemma-3-4b-pt|l1a|mid | 199 | 0.596 | 0.790 | 0.734; 0.845 | yes (α at grid edge) | 0.57 [0.55; 0.59] | 0.78 |
| gemma-3-4b-pt|text|last | 199 | 0.501 | 0.884 | 0.828; 0.941 | yes | 0.64 [0.62; 0.66] | 0.82 |
| gemma-3-4b-pt|l1a|last | 199 | 0.758 | 0.628 | 0.572; 0.679 | yes | 0.45 [0.42; 0.48] | 0.72 |
| I-JEPA|l1a|last | 199 | 0.359 | 1.027 | 0.962; 1.089 | yes | 0.74 [0.73; 0.76] | 0.87 |
| Qwen3.5-2B|text|mid | 199 | 0.340 | 1.046 | 0.981; 1.110 | yes | 0.75 [0.74; 0.77] | 0.88 |
| Qwen3.5-2B|text|last | 199 | 0.326 | 1.059 | 0.997; 1.122 | yes | 0.76 [0.75; 0.78] | 0.89 |
| Qwen3.5-4B|text|mid | 199 | 0.329 | 1.057 | 0.991; 1.122 | yes (α at grid edge) | 0.76 [0.75; 0.78] | 0.89 |
| Qwen3.5-4B|text|last | 199 | 0.415 | 0.971 | 0.906; 1.035 | yes | 0.70 [0.68; 0.72] | 0.85 |
| Qwen3.5-9B@e11f|text|mid | 199 | 0.325 | 1.060 | 0.994; 1.125 | yes (α at grid edge) | 0.77 [0.75; 0.78] | 0.89 |
| Qwen3.5-9B@e11f|text|last | 199 | 0.403 | 0.983 | 0.920; 1.047 | yes | 0.71 [0.69; 0.73] | 0.86 |
| Qwen3.6-27B|text|mid | 199 | 0.225 | 1.161 | 1.091; 1.228 | yes (α at grid edge) | 0.84 [0.83; 0.85] | 0.93 |
| Qwen3.6-27B|text|last | 199 | 0.439 | 0.947 | 0.887; 1.007 | yes | 0.68 [0.66; 0.70] | 0.85 |
| t5-9b-perm|text|mid | 199 | 0.330 | 1.056 | 0.994; 1.116 | yes | 0.76 [0.75; 0.77] | 0.89 |
| t5-9b-perm|text|last | 199 | 0.356 | 1.029 | 0.967; 1.091 | yes | 0.74 [0.73; 0.76] | 0.88 |
| t5-9b-real|text|mid | 199 | 0.273 | 1.113 | 1.049; 1.178 | yes (α at grid edge) | 0.80 [0.79; 0.81] | 0.91 |
| t5-9b-real|text|last | 199 | 0.319 | 1.067 | 1.001; 1.133 | yes | 0.77 [0.76; 0.78] | 0.89 |

Reference ≥ each reader of hidden states (gain vs P1): yes (max own 1.161 for Qwen3.6-27B|text|mid; reference 1.386; median of 20 partitions 1.389). For the "history" target, the reference reads the responses submitted to it—a trivial ceiling.

Transfer in fractions of the reference (combined by group): last/size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text): 0.43; last/base<->T5-real (Qwen3.5-9B): 0.57; last/T5-real<->T5-perm: 0.62; last/text<->picture (same model; Qwen3.5-9B, gemma-3-4b): 0.30; last/LLM<->I-JEPA (picture L1a): 0.19; last/F3: T5-real -> Qwen3.5-9B: 0.51; last/F3: other bases (2B/4B/27B) -> Qwen3.5-9B: 0.43; mid/size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text): 0.61; mid/base<->T5-real (Qwen3.5-9B): 0.72; mid/T5-real<->T5-perm: 0.70; mid/text<->picture (same model; Qwen3.5-9B, gemma-3-4b): −0.05; mid/LLM<->I-JEPA (picture L1a): −0.00; mid/F3: T5-real -> Qwen3.5-9B: 0.69; mid/F3: other bases (2B/4B/27B) -> Qwen3.5-9B: 0.57.

## Author's predictions (goal C; descriptive, without verdict)

- layer last: F1 same family share >= 0.5: size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text) 1.11, base<->T5-real (Qwen3.5-9B) 1.15, T5-real<->T5-perm 0.98; F2 text<->picture share < 0.5: text<->picture (same model; Qwen3.5-9B, gemma-3-4b) 1.10; F3 T5-real -> base < base -> base: T5-real -> 9B 1.21, other bases -> 9B 0.94, note literal 'base -> base' (diagonal) = 1 by construction; operationalised as other bases -> 9B; F4 LLM<->I-JEPA lowest: LLM<->I-JEPA 0.86
- layer mid: F1 same family share >= 0.5: size<->size (Qwen3.5-2B/4B/9B, Qwen3.6-27B; text) 0.99, base<->T5-real (Qwen3.5-9B) 1.00, T5-real<->T5-perm 0.93; F2 text<->picture share < 0.5: text<->picture (same model; Qwen3.5-9B, gemma-3-4b) 0.94; F3 T5-real -> base < base -> base: T5-real -> 9B 1.22, other bases -> 9B 0.87, note literal 'base -> base' (diagonal) = 1 by construction; operationalised as other bases -> 9B; F4 LLM<->I-JEPA lowest: LLM<->I-JEPA 0.74

## Extraction checks

| Pair | avg. row cosine | min. | rel. difference |
|---|---|---|---|
| Qwen3.5-9B|text vs Qwen3.5-9B@e11f|text (mid) | 1.0000 | 1.0000 | 0.0000 |
| Qwen3.5-9B@e11f|text vs t5-9b-real|text (mid) | 0.9948 | 0.9941 | 0.1023 |
| Qwen3.5-9B@e11f|text vs t5-9b-perm|text (mid) | 0.9964 | 0.9961 | 0.0847 |
| t5-9b-real|text vs t5-9b-perm|text (mid) | 0.9988 | 0.9986 | 0.0486 |
| Qwen3.5-9B|text vs Qwen3.5-9B@e11f|text (last) | 1.0000 | 1.0000 | 0.0000 |
| Qwen3.5-9B@e11f|text vs t5-9b-real|text (last) | 0.9885 | 0.9844 | 0.1518 |
| Qwen3.5-9B@e11f|text vs t5-9b-perm|text (last) | 0.9907 | 0.9881 | 0.1370 |
| t5-9b-real|text vs t5-9b-perm|text (last) | 0.9983 | 0.9976 | 0.0586 |

Diagonal (own = transfer with identity key): max. |fraction − 1| = 0.000000.

Not registered (control/sensitivity, in JSON for each pair): key on shuffled correspondence of fitting people (`sens_shuffled_key_share`), k = 64 and k = 16, P1 by cohort 2,000.
