<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R7 on IPIP‑4: ladder of competitors, MSE decomposition, C̃ and negative control target (exploration)

December 4, 2026. Protocol — `adapter-identity-r7-protocol.md` **v1.2**; disclosure of event order — in section v1.2 of the protocol. Code — `adapter_identity_r7.py`, SHA‑256 `c1b50e70…2dd6b`. Code not committed; JSON records the HEAD commit hash at runtime and the list of modified r7 files. Aggregates — `adapter-identity-r7-ipip4.json`, code verification — `adapter-identity-r7-ipip1.json`. Individual predictions are in `work/r7/`, outside git; v1.1 output moved to `work/r7/superseded-v1.1/`.

**Status: exploration on an open sample.** IPIP‑4 is open from R2–R6, and this run was performed after two reviews and after the V‑M1 calculation used results from the negative target. Below is only a description; nothing here confirms or refutes the hypotheses of plan v3. IPIP‑5 was not involved. Versions: Python 3.13.13, numpy 2.5.1, scipy 1.18.1, sklearn 1.9.1, torch 2.13.0, macOS arm64.

## What was calculated

- 2,000 training people and 1,600 test people, 800 pairs, matched by history histogram. Main target — 10 items of C, histories E+A and ES+O. Rotation — each domain in turn.
- Competitors with cohort: P0–P7, PS.
- **T0 and H9‑a** — on `Qwen3-Embedding-0.6B`, revision `97b0c614`. SHA‑256 of weights matches LFS. Embeddings are produced by `adapter_identity_r6.py embed`.
- **H9‑b** (Abdurahman et al., 2024, online 2023) — on SBERT `nli-roberta-large`, revision `f8af28fc`. Our pipeline on `transformers` yields the same vectors as `sentence-transformers` 6.3.0 (max |Δ| = 0).

## Code verifications (completed)

| Verification | IPIP‑4 | IPIP‑1 |
|---|---|---|
| MSE and C for P1, PS, P3, P4 = R6 | |Δ| ≤ 6·10⁻¹⁶ (P4: 1.3155; 0.0902) | |Δ| ≤ 5·10⁻¹⁶ |
| **T0 = R6 T4** (MSE 1.3887; C −0.0009) | |ΔMSE| = 3·10⁻¹⁰, |ΔC| = 2·10⁻⁹ | 1·10⁻⁹; 2·10⁻⁹ |
| C(P1) = C(PS) = C(P2) = 0 | exact | exact |
| L + D = MSE(X) − MSE(P1); C(X̃) = k·C(X) | ≤ 9·10⁻¹⁶; ≤ 6·10⁻¹⁷ | same |
| Smoother H9‑b (ridge) vs `sklearn.Ridge` | 3.6·10⁻⁶ (float32) | 1.5·10⁻⁶ |

## Target C: table of competitors (test, average over two histories)

- **Notations.** L — level, D — deviations; L + D = MSE(X) − MSE(P1). k = SD(P4)/SD(X) on training people, C̃ = k·C. r of profile — correlation across people between predicted and true C score. r within person — native metric of Abdurahman: correlation across 10 target items within a person; 2 people are undefined for history. CI — 95 % percentile bootstrap: across people for Δ and r of profile, across pairs for C and C̃.
- **Caveat about settings.** P4 is the reference **without tuning** (α = 30), whereas for P5, P6 and H9‑b hyperparameters were selected by CV on training people. Ridge with α by the same CV (α = 300 on both histories) outperforms P4: Δ = −0.0040 [−0.0061; −0.0018]. On the remaining targets from −0.0024 to +0.0003. Therefore, the order of competitors below is "given the specified settings".
- **Caveat about noise in C̃.** C̃ = k·C, and the CI for C̃ is stretched by a factor of k. At large k (T0: 2.6; P5: 1.7) C̃ is noisier than C.

| Opponent | MSE | Δ to P4 [95 % CI] | L | D | k | C [95 % CI] | C̃ [95 % CI] | C/S | Profile r [95 % CI] | Within-person r | Variant precision | De-centered R² |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P0 midpoint | 1.672 | 0.356 [0.327; 0.385] | 0.270 | 0.000 | — | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | — | — | — | 0.235 | −0.195 |
| P1 item mean | 1.402 | 0.086 [0.067; 0.105] | 0.000 | −0.000 | — | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | — | — | 0.408 | 0.277 | −0.002 |
| PS manner | 1.358 | 0.042 [0.029; 0.056] | 0.000 | −0.044 | 1.30 | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.00 | 0.204 [0.168; 0.240] | 0.423 | 0.293 | 0.029 |
| P2 domains | 1.369 | 0.053 [0.039; 0.067] | −0.000 | −0.033 | 1.90 | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.00 | 0.163 [0.127; 0.200] | 0.422 | 0.287 | 0.021 |
| P3 FA(5) | 1.336 | 0.020 [0.012; 0.028] | 0.000 | −0.066 | 0.96 | 0.099 [0.075; 0.124] | 0.096 [0.073; 0.120] | 0.76 | 0.316 [0.280; 0.350] | 0.434 | 0.302 | 0.045 |
| **P4 ridge (α = 30)** | 1.316 | 0.000 [0.000; 0.000] | −0.000 | −0.086 | 1.00 | 0.090 [0.070; 0.111] | 0.090 [0.070; 0.111] | 0.76 | 0.329 [0.292; 0.366] | 0.442 | 0.304 | 0.059 |
| P5 kNN (CV) | 1.338 | 0.022 [0.011; 0.033] | 0.000 | −0.064 | 1.74 | 0.032 [0.023; 0.041] | 0.055 [0.041; 0.071] | 0.58 | 0.275 [0.238; 0.312] | 0.436 | 0.296 | 0.043 |
| P6 soft-impute (CV) | 1.328 | 0.013 [0.005; 0.020] | 0.000 | −0.074 | 1.27 | 0.064 [0.047; 0.082] | 0.081 [0.060; 0.103] | 0.74 | 0.304 [0.268; 0.339] | 0.440 | 0.292 | 0.050 |
| P7 HGB | 1.354 | 0.039 [0.029; 0.048] | −0.000 | −0.047 | 0.99 | 0.073 [0.055; 0.092] | 0.073 [0.054; 0.092] | 0.68 | 0.312 [0.276; 0.348] | 0.421 | 0.302 | 0.032 |
| T0 text + cohort moments | 1.389 | 0.073 [0.057; 0.089] | −0.000 | −0.013 | 2.64 | −0.001 [−0.002; −0.000] | −0.002 [−0.005; −0.000] | −0.06 | 0.153 [0.114; 0.193] | 0.409 | 0.280 | 0.007 |
| H9‑a text rule | 1.587 | 0.271 [0.248; 0.294] | 0.164 | 0.021 | 1.21 | −0.002 [−0.003; −0.000] | −0.002 [−0.004; −0.000] | −0.05 | 0.155 [0.116; 0.195] | 0.184 | 0.250 | −0.135 |
| H9‑b Abdurahman (MSE variant) | 1.618 | 0.302 [0.281; 0.325] | 0.175 | 0.042 | 0.86 | 0.021 [0.014; 0.028] | 0.018 [0.012; 0.024] | 0.42 | 0.166 [0.130; 0.204] | 0.223 | 0.265 | −0.157 |
| H9‑b‑K5 (article) | 1.919 | 0.603 [0.574; 0.633] | 0.238 | 0.279 | 0.55 | 0.012 [0.001; 0.023] | 0.007 [0.001; 0.013] | 0.21 | 0.122 [0.084; 0.161] | 0.182 | 0.279 | −0.372 |

Descriptively:

- **Accuracy.** P4 yields the lowest MSE among the ladder competitors. Closest is P6 (Δ = 0.013 [0.005; 0.020]), then P3 (0.020) and P5 (0.022). The gap between P6 and P4 is larger than the gain of CV‑ridge over P4 (0.004).
- **Decomposition.** For competitors with cohort L ≈ 0, the entire gain over P1 lies in D. For H9‑a and H9‑b, the loss is mainly due to level: L = 0.164 and 0.175, D = +0.021 and +0.042.
- **Pairing C̃.** C̃(P3) = 0.096, C̃(P6) = 0.081, C̃(P7) = 0.073 — comparable to C̃(P4) = 0.090. For H9‑b, C̃ = 0.018 [0.012; 0.024]. For T0 and H9‑a, C̃ ≈ 0, slightly negative: −0.002 [−0.005; −0.000]. Sign similarity of texts does not distinguish items within "domain × key".
- **Profile r.** P4 — 0.329 [0.292; 0.366], P3 — 0.316, P7 — 0.312, P6 — 0.304, P5 — 0.275. Manner (PS) — 0.204. Competitors without cohort — 0.12–0.17. T0 — 0.153: text weights plus cohort moments recover the domain score approximately twice as poorly as ridge.
- **Without cohort (H9 plan v3).** The best competitor is selected on the training people from {P0, H9‑a, H9‑b}. For target C this is **H9‑a**: training MSE 1.624 versus 1.661 for H9‑b and 1.706 for P0. On the test set, for H9‑a Δ to P4 = 0.271 [0.248; 0.294], for H9‑b — 0.302. By targets, the choice differs: C and O — H9‑a, ES and A — H9‑b, E — P0.

## H9‑b: native metric, source mode and differences

- **Positive implementation control** (training IPIP‑4, test items not used).
  - Article mode: all 50 items, 10-fold CV across items, 90 % of items known. K‑NN, K = 5, on SBERT. r within person across 50 items = **0.376** (IPIP‑1 — 0.385). In the original source: Study 3 (IPIP, 161 people, 3,563 items) — 0.37; Study 1 (NEO‑PI‑R) — 0.45. The order of magnitude matches: implementation H9‑b‑K5 works as described.
  - The same metric for the normative profile — means across items for the same people — **0.477**, higher than for K‑NN. A significant portion of "item-level accuracy" in this metric is achievable without individual information. The original source lacks such a benchmark.
  - Mode closer to ours: 2–3 C items hidden, remaining C items and one 20-item history known. r across 10 C items = 0.216 (across histories 0.190 and 0.243). For the normative profile — 0.401.
- **Native metric on our task** (test, 10 C items, no C items known):
  - H9‑b — 0.223, H9‑b‑K5 — 0.182, H9‑a — 0.184;
  - P1 — 0.408, P4 — 0.442.
  - On the native metric, H9‑b underperforms both P4 and the item mean. As with MSE, the main factor is the level and ordering of items provided by the cohort.
- **Differences from the original source.**
  - Mode. In our case, no items of the target domain are known; the history consists of 20 items from two other domains. In the article, 90 % of items from the same questionnaire are known.
  - Metric. Our primary metric is expectation MSE. The article uses within-person r, insensitive to level and scale.
  - Variant H9‑b is selected by MSE on 2,000 training people (9 variants per "target, history" pair). This is limited cohort information; strictly without cohort only H9‑b‑K5.

## Target rotation (descriptive, without amendment for multiplicity)

Δ to P4 [95 % CI]:

| Opponent | CSN: Δ to P4 [95 % CI] | EXT: Δ to P4 [95 % CI] | EST: Δ to P4 [95 % CI] | AGR: Δ to P4 [95 % CI] | OPN: Δ to P4 [95 % CI] |
|---|---|---|---|---|---|
| P0 midpoint | 0.356 [0.327; 0.385] | 0.324 [0.296; 0.352] | 0.281 [0.253; 0.309] | 0.680 [0.626; 0.733] | 0.990 [0.936; 1.045] |
| P1 item mean | 0.086 [0.067; 0.105] | 0.195 [0.169; 0.222] | 0.163 [0.136; 0.189] | 0.117 [0.100; 0.134] | 0.063 [0.052; 0.075] |
| PS style | 0.042 [0.029; 0.056] | 0.122 [0.101; 0.144] | 0.088 [0.068; 0.108] | 0.061 [0.048; 0.075] | 0.027 [0.016; 0.037] |
| P2 domains | 0.053 [0.039; 0.067] | 0.129 [0.107; 0.151] | 0.128 [0.105; 0.151] | 0.070 [0.056; 0.084] | 0.045 [0.034; 0.056] |
| P3 FA(5) | 0.020 [0.012; 0.028] | 0.016 [0.007; 0.024] | 0.011 [0.003; 0.019] | 0.019 [0.013; 0.026] | 0.005 [0.001; 0.009] |
| **P4 ridge (α = 30)** | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] |
| P5 kNN (CV) | 0.022 [0.011; 0.033] | 0.056 [0.041; 0.071] | 0.061 [0.046; 0.077] | 0.042 [0.031; 0.054] | 0.018 [0.010; 0.026] |
| P6 soft-impute (CV) | 0.013 [0.005; 0.020] | 0.031 [0.019; 0.042] | 0.023 [0.012; 0.034] | 0.021 [0.013; 0.030] | 0.010 [0.005; 0.014] |
| P7 HGB | 0.039 [0.029; 0.048] | 0.055 [0.043; 0.067] | 0.062 [0.050; 0.074] | 0.045 [0.036; 0.054] | 0.022 [0.014; 0.030] |
| T0 text + cohort moments | 0.073 [0.057; 0.089] | 0.137 [0.115; 0.159] | 0.140 [0.117; 0.163] | 0.097 [0.082; 0.112] | 0.056 [0.045; 0.067] |
| H9‑a text rule | 0.271 [0.248; 0.294] | 0.397 [0.359; 0.433] | 0.408 [0.369; 0.445] | 0.515 [0.471; 0.558] | 0.821 [0.770; 0.872] |
| H9‑b Abdurahman (MSE variant) | 0.302 [0.281; 0.325] | 0.380 [0.349; 0.411] | 0.276 [0.251; 0.300] | 0.412 [0.377; 0.447] | 0.883 [0.830; 0.935] |
| H9‑b‑K5 (article) | 0.603 [0.574; 0.633] | 0.875 [0.821; 0.928] | 0.491 [0.462; 0.521] | 0.509 [0.476; 0.543] | 1.031 [0.974; 1.088] |

C̃ [95 % CI]:

| Opponent | CSN: C̃ [95 % CI] | EXT: C̃ [95 % CI] | EST: C̃ [95 % CI] | AGR: C̃ [95 % CI] | OPN: C̃ [95 % CI] |
|---|---|---|---|---|---|
| P0 midpoint | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] |
| P1 item mean | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] |
| PS manner | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] |
| P2 domains | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] | 0.000 [0.000; 0.000] |
| P3 FA(5) | 0.096 [0.073; 0.120] | 0.241 [0.197; 0.289] | 0.097 [0.078; 0.116] | 0.103 [0.080; 0.127] | 0.082 [0.065; 0.099] |
| **P4 ridge (α = 30)** | 0.090 [0.070; 0.111] | 0.227 [0.188; 0.270] | 0.107 [0.087; 0.127] | 0.104 [0.082; 0.126] | 0.081 [0.067; 0.097] |
| P5 kNN (CV) | 0.055 [0.041; 0.071] | 0.136 [0.111; 0.161] | 0.067 [0.052; 0.083] | 0.059 [0.046; 0.073] | 0.040 [0.029; 0.051] |
| P6 soft-impute (CV) | 0.081 [0.060; 0.103] | 0.247 [0.204; 0.294] | 0.112 [0.090; 0.133] | 0.096 [0.073; 0.119] | 0.071 [0.056; 0.086] |
| P7 HGB | 0.073 [0.054; 0.092] | 0.177 [0.143; 0.212] | 0.086 [0.068; 0.104] | 0.095 [0.074; 0.116] | 0.049 [0.038; 0.061] |
| T0 text + cohort moments | −0.002 [−0.005; −0.000] | 0.008 [0.005; 0.011] | 0.000 [−0.002; 0.002] | −0.001 [−0.003; 0.001] | 0.002 [0.001; 0.003] |
| H9‑a text rule | −0.002 [−0.004; −0.000] | 0.002 [−0.000; 0.004] | −0.001 [−0.002; 0.000] | −0.001 [−0.002; 0.000] | 0.001 [0.001; 0.002] |
| H9‑b Abdurahman (MSE variant) | 0.018 [0.012; 0.024] | 0.031 [0.020; 0.043] | 0.033 [0.022; 0.045] | 0.023 [0.015; 0.031] | 0.010 [0.006; 0.014] |
| H9‑b‑K5 (article) | 0.007 [0.001; 0.013] | 0.036 [0.026; 0.047] | 0.024 [0.013; 0.036] | 0.017 [0.009; 0.026] | 0.019 [0.014; 0.024] |

r of the profile:

| Opponent | CSN: profile r | EXT: profile r | EST: profile r | AGR: profile r | OPN: profile r |
|---|---|---|---|---|---|
| P0 midpoint | — | — | — | — | — |
| P1 item mean | — | — | — | — | — |
| PS manner | 0.204 | 0.259 | 0.284 | 0.198 | 0.255 |
| P2 domains | 0.163 | 0.250 | 0.177 | 0.191 | 0.139 |
| P3 FA(5) | 0.316 | 0.435 | 0.449 | 0.369 | 0.350 |
| **P4 ridge (α = 30)** | 0.329 | 0.447 | 0.450 | 0.388 | 0.353 |
| P5 kNN (CV) | 0.275 | 0.382 | 0.363 | 0.314 | 0.327 |
| P6 soft-impute (CV) | 0.304 | 0.433 | 0.424 | 0.352 | 0.347 |
| P7 HGB | 0.312 | 0.424 | 0.425 | 0.365 | 0.369 |
| T0 text + cohort moments | 0.153 | 0.257 | 0.160 | 0.174 | 0.146 |
| H9‑a text rule | 0.155 | 0.253 | 0.160 | 0.169 | 0.141 |
| H9‑b Abdurahman (MSE variant) | 0.166 | 0.253 | 0.269 | 0.270 | 0.153 |
| H9‑b‑K5 (paper) | 0.122 | 0.217 | 0.278 | 0.241 | 0.183 |

Selection on training people (history 1 / history 2), reference CV‑ridge and best opponent without cohort:

| Target | Histories | P5 k | P6 (r, f) | H9‑b variant | CV‑ridge α | CV‑ridge Δ to P4 [95 % CI] | Best without cohort | MSE on training people: P0 / H9‑a / H9‑b |
|---|---|---|---|---|---|---|---|---|
| CSN | EXT+AGR, EST+OPN | 100 / 100 | (4; 0.2) / (5; 0.2) | ridge_a1000 / ridge_a1000 | 300 / 300 | −0.0040 [−0.0061; −0.0018] | H9a_text_rule | 1.706 / 1.624 / 1.661 |
| EXT | EST+CSN, AGR+OPN | 100 / 50 | (6; 0.2) / (6; 0.2) | ridge_a1000 / ridge_a10000 | 100 / 100 | −0.0010 [−0.0020; −0.0000] | P0_midpoint | 1.751 / 1.844 / 1.806 |
| EST | EXT+CSN, AGR+OPN | 50 / 50 | (3; 0.2) / (5; 0.2) | ridge_a1000 / ridge_a1000 | 100 / 100 | −0.0018 [−0.0028; −0.0010] | H9b_abdurahman | 1.729 / 1.859 / 1.697 |
| AGR | EXT+CSN, EST+OPN | 100 / 100 | (5; 0.2) / (5; 0.2) | ridge_a1000 / ridge_a1000 | 300 / 300 | 0.0002 [−0.0021; 0.0025] | H9b_abdurahman | 1.916 / 1.757 / 1.636 |
| OPN | EXT+AGR, EST+CSN | 100 / 50 | (8; 0.2) / (3; 0.2) | knn_K10 / ridge_a1000 | 300 / 300 | −0.0020 [−0.0036; −0.0004] | H9a_text_rule | 2.018 / 1.891 / 1.927 |

On all targets, the order by MSE is almost the same: P4 < {P3, P6} < {P5, P7} < {T0, PS, P2, P1} ≪ {H9‑a, H9‑b, P0}. For H9‑b, C̃ > 0 on all five targets (0.010–0.033); for T0 and H9‑a, |C̃| ≤ 0.008. This is 5 × 13 comparisons; individual CIs not covering zero are not interpreted without correction for multiplicity.

## Negative control target (target C, responses shuffled between test people)

Registered criterion v1.0: on seed 4040, the 90 % CI C̃ of each X lies within ±0.25·C(P4). Calibration (v1.2) was built on 200 null permutations (`default_rng(4041)`). For each X, the coverage of zero by the 90 % CI and the mean bootstrap SD versus the SD of the null distribution C̃ are calculated.

IPIP‑4 (boundary ±0.0226; "all at once" pass on **10.5 %** of null permutations):

| Competitor | C̃ (4040) | 90 % CI | Within ±0.25·C(P4)? | Coverage of 0 by 90 % CI (200 nulls) | Bootstrap SD (mean) | SD of null C̃ | Proportion passing criterion |
|---|---|---|---|---|---|---|---|
| P0 midpoint | 0.0000 | [0.0000; 0.0000] | yes | — | — | — | — (constant) |
| P1 item mean | 0.0000 | [0.0000; 0.0000] | yes | — | — | — | — (constant) |
| PS style | 0.0000 | [0.0000; 0.0000] | yes | 1.00 | 0.0000 | 0.0000 | 1.00 |
| P2 domains | 0.0000 | [0.0000; 0.0000] | yes | 1.00 | 0.0000 | 0.0000 | 1.00 |
| P3 FA(5) | −0.0114 | [−0.0301; 0.0079] | **no** | 0.92 | 0.0114 | 0.0107 | 0.22 |
| **P4 ridge (α = 30)** | −0.0067 | [−0.0230; 0.0096] | **no** | 0.92 | 0.0097 | 0.0090 | 0.50 |
| P5 kNN (CV) | −0.0104 | [−0.0231; 0.0021] | **no** | 0.91 | 0.0071 | 0.0066 | 0.89 |
| P6 soft-impute (CV) | −0.0207 | [−0.0384; −0.0027] | **no** | 0.94 | 0.0109 | 0.0099 | 0.39 |
| P7 HGB | −0.0061 | [−0.0213; 0.0089] | yes | 0.90 | 0.0092 | 0.0086 | 0.62 |
| T0 text + cohort moments | −0.0011 | [−0.0033; 0.0010] | yes | 0.89 | 0.0012 | 0.0012 | 1.00 |
| H9‑a text rule | −0.0007 | [−0.0022; 0.0008] | yes | 0.90 | 0.0008 | 0.0008 | 1.00 |
| H9‑b Abdurahman (MSE variant) | 0.0015 | [−0.0037; 0.0066] | yes | 0.94 | 0.0031 | 0.0028 | 1.00 |
| H9‑b‑K5 (article) | 0.0041 | [−0.0013; 0.0096] | yes | 0.91 | 0.0031 | 0.0031 | 1.00 |

IPIP‑1 (boundary ±0.0231; "all at once" pass on **8 %**):

| Opponent | C̃ (4040) | 90 % CI | Within ±0.25·C(P4)? | Coverage of 0 by 90 % CI (200 zeros) | Bootstrap SD (mean) | SD of null C̃ | Proportion passing criterion |
|---|---|---|---|---|---|---|---|
| P0 midpoint | 0.0000 | [0.0000; 0.0000] | yes | — | — | — | — (constant) |
| P1 item mean | 0.0000 | [0.0000; 0.0000] | yes | — | — | — | — (constant) |
| PS manner | 0.0000 | [0.0000; 0.0000] | yes | 1.00 | 0.0000 | 0.0000 | 1.00 |
| P2 domains | 0.0000 | [0.0000; 0.0000] | yes | 1.00 | 0.0000 | 0.0000 | 1.00 |
| P3 FA(5) | −0.0150 | [−0.0341; 0.0035] | **no** | 0.91 | 0.0113 | 0.0113 | 0.27 |
| **P4 ridge (α = 30)** | −0.0078 | [−0.0247; 0.0086] | **no** | 0.92 | 0.0100 | 0.0096 | 0.52 |
| P5 kNN (CV) | −0.0024 | [−0.0153; 0.0100] | yes | 0.90 | 0.0072 | 0.0072 | 0.89 |
| P6 soft-impute (CV) | −0.0251 | [−0.0459; −0.0052] | **no** | 0.89 | 0.0120 | 0.0121 | 0.22 |
| P7 HGB | −0.0038 | [−0.0177; 0.0097] | yes | 0.89 | 0.0081 | 0.0082 | 0.76 |
| T0 text + cohort moments | 0.0002 | [−0.0015; 0.0019] | yes | 0.93 | 0.0010 | 0.0010 | 1.00 |
| H9‑a text rule | 0.0005 | [−0.0007; 0.0018] | yes | 0.90 | 0.0007 | 0.0007 | 1.00 |
| H9‑b Abdurahman (MSE variant) | 0.0017 | [−0.0033; 0.0065] | yes | 0.90 | 0.0030 | 0.0030 | 1.00 |
| H9‑b‑K5 (paper) | 0.0033 | [−0.0017; 0.0083] | yes | 0.89 | 0.0030 | 0.0031 | 1.00 |

- **Criterion v1.0 on seed 4040 not met** on IPIP‑4 (P3, P4, P5, P6) and on IPIP‑1 (P3, P4, P6). Verdict reported as is.
- **Calibration.**
  - Coverage of zero by 90 % CI on 200 null permutations — 0.89–0.94 on IPIP‑4 and 0.89–0.93 on IPIP‑1, at nominal 0.90.
  - Mean bootstrap SD matches SD of null distribution within ~11 %. For example, for P4: 0.0097 vs 0.0090.
  - Thus, intervals are calibrated. Failure of criterion explained by power: half-width of 90 % CI ≈ 1.645·0.0097 ≈ 0.016 close to boundary 0.0226. Even at exact zero P4 passes in 50 % of cases, all X immediately — in 8–10 %.
  - Statement v1.1 "mean of null C̃ ≈ 0, hence no defect" withdrawn: under permutation symmetry this mean ≈ 0 for almost any code.
- **Scope of control.** Permutation of target responses with unchanged predictions tests formula C and calibration of its CI, but not leakage of test answers into prediction.
- New criterion and leakage control specified by amendment to plan v3.4 (`input/ideas/text-vs-cohort-plan-v3.4.md`, §4). R7 does not apply it.

## Sensitivity of C to pairing (descriptive)

Point C on target C over 30 random splits into halves (`default_rng(9000…9029)`); seed R6 — 8149.

| Opponent | C (seed 8149) | C over 30 splits: mean ± SD | min–max |
|---|---|---|---|
| PS manner | 0.000 | 0.000 ± 0.000 | 0.000–0.000 |
| P2 domains | 0.000 | 0.000 ± 0.000 | 0.000–0.000 |
| P3 FA(5) | 0.099 | 0.105 ± 0.008 | 0.087–0.119 |
| **P4 ridge (α = 30)** | 0.090 | 0.095 ± 0.007 | 0.084–0.107 |
| P5 kNN (CV) | 0.032 | 0.036 ± 0.003 | 0.029–0.040 |
| P6 soft-impute (CV) | 0.064 | 0.067 ± 0.007 | 0.054–0.078 |
| P7 HGB | 0.073 | 0.081 ± 0.006 | 0.067–0.093 |
| T0 text + cohort moments | −0.001 | −0.001 ± 0.000 | −0.002–−0.000 |
| H9‑a text rule | −0.002 | −0.002 ± 0.001 | −0.003–−0.001 |
| H9‑b Abdurahman (MSE variant) | 0.021 | 0.021 ± 0.002 | 0.017–0.025 |
| H9‑b‑K5 (article) | 0.012 | 0.007 ± 0.003 | 0.001–0.017 |

- C(P4) = 0.095 ± 0.007 (on IPIP‑1 — 0.098 ± 0.007). Seed 8149 (0.090) lies in the lower half of the distribution.
- SD over splits (≈ 0.007) is comparable to bootstrap‑SE over pairs (≈ 0.010) and is not included in the conditional CI.

## Self-check

**(a) Compliance with protocol (v1.2)**

| Item | Completed | Comment |
|---|---|---|
| Data, offset 10,800, 2,000 / 1,600, target rotation | yes | target C histories match `load_ipip` (assert) |
| P0–P7, PS | yes, P6 per v1.1 | P6: (rank, f) via CV |
| T0, H9‑a on Qwen3‑Embedding | yes (v1.2) | T0 reproduces R6 T4 |
| H9‑b per original source, K5 always | yes | positive control in article mode yields 0.376 vs. 0.37 in Study 3 |
| Best without cohort from {P0, H9‑a, H9‑b} | yes | |
| MSE, Δ, L, D, C, C̃, C/S, variant precision, de-centered R² | yes | |
| profile r, within-person r | yes (v1.2) | |
| Negative target (seed 4040) and calibration | yes | criterion not met; CIs calibrated |
| Individual data outside git | yes | `work/r7/` |

**(b) Methodological questions**

- **Leakage of test answers into training not found.** All models, hyperparameters, k, and m_j are estimated only on training people. The positive control H9‑b also uses only training people. Transitive P6 includes histories of test people without target answers, as recorded in the protocol.
- **Cross-fit k and m_j.** Each training person receives a prediction from a model trained without them. Hyperparameters are taken from CV on all 2,000 — slight optimism, as specified by the protocol. For P0 and P1, k is undefined (corrected in v1.1).
- **C on pairs.** The score is linear in the prediction, so C on the mean of permutations equals the mean of C. C is invariant to shift by item and by person, so C(X̃) = k·C(X); verified numerically. Bootstrap on pairs is conditional: variability of pair selection is shown separately and is not included in the CI.
- **Strength of competitors.** P4 is not tuned; CV‑ridge is better by 0.001–0.004 in MSE. H9‑b in our mode selects an almost fully shrunk ridge (α = 1,000–10,000), i.e., the prediction is close to the person's mean.

## Changes by version

- **v1.1:**
  - k for P0 and P1 is undefined (previously cross-fit yielded 19–32);
  - soft-impute tolerance — according to the `fancyimpute` rule;
  - for P6 (rank, shrinkage) are selected by CV;
  - added automatic checks against R6.
- **v1.2:**
  - T0 and H9‑a on Qwen3‑Embedding; substitutes on roberta removed;
  - r of the profile and r within person;
  - positive control H9‑b;
  - calibration of zero target instead of argument about the mean;
  - sensitivity to partitioning into pairs;
  - reference CV‑ridge;
  - versions and commit hash in JSON;
  - disclosure of event order.
