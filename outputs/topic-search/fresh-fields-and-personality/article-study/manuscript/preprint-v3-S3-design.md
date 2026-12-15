## 3 Design

IPIP-1 to IPIP-4 are development data and IPIP-5 holds the test people (Section 3.1). The design below is the one applied to IPIP-5. Section 3.8 lists, in a table, each step by which it was reached, with the date, what each changed and what had been seen when it was made. Four of these steps (v3.10, v3.14, v3.17 and v3.19) came after development results bearing on them had been seen, and two more (v3.4 and v3.5.1) after specific development values had been seen. Full protocols are in the companion repository (see “Data, code and disclosure”). Two later analyses, v3.21 and v3.22, were designed after the IPIP-5 results: one tests a single finding on reserve IPIP-5 rows, and the other its external transport and tuned-envelope sensitivity on 100NP. They are reported with their results (Sections 5.9 and 5.10). A last one, v3.23, is a sensitivity check of the reserve result (Section 5.11).

### 3.1 Data and the held-out test sample

All data come from the IPIP-FFM raw-data archive of the Open-Source Psychometrics Project (release of 8 November 2018; 1,015,341 records). Respondents rated the 50 IPIP Big-Five markers [@goldberg1992markers] on a 1–5 scale. A fixed lottery (`random.Random(28477)` < 0.025) drew 25,218 rows. Of these, 14,893 had IPC = 1, the archive's flag for a single submission from one network address, and complete answers. The eligible rows were put in one fixed random order. Four consecutive blocks of 3,600 rows in that order, IPIP-1 to IPIP-4, are development data, each with 2,000 training and 1,600 test respondents. The 2,000 IPIP-4 training respondents are the cohort for every approach: every rival is fitted on them, every adapter is fine-tuned on them, and every in-context example is drawn from them.

The test sample, IPIP-5, comes from a second lottery over the rows the first lottery passed over. `random.Random(50505)` was called once, in archive order and before filtering, for every such row, and selected it if the value was < 0.01. Of the 9,920 rows selected, 5,917 passed the filters. After a fixed permutation, the first 1,600 are the test people. The other 4,317 rows are a reserve for later tests. Counts of exact answer matches with earlier blocks found three test people whose 50-answer vectors match someone in IPIP-1 to IPIP-4, although their archive rows differ. The primary analysis keeps all 1,600 people, because a coincident pattern in a fresh draw is a property of the population rather than a leak. Sensitivity analyses exclude matches by hash (one person under S-dup(a), three under S-dup(b)). An outcome that changes under either is labelled "not robust to duplicates".

The archive is public, and hosted models may have seen it in pre-training, which affects all five blocks alike.

### 3.2 Task and units

Each person contributes two problems with the same target, their ten Conscientiousness answers. In one, the history is their 20 Extraversion and Agreeableness answers; in the other, their 20 Emotional Stability and Openness answers. Every approach receives exactly these 20 answers, plus the item texts where it can read them, and the same cohort. Results are averaged over the two histories. The person is the unit for accuracy. The matched pair of people is the unit for the pairing contrast (Section 3.5).

### 3.3 Cohort rivals

The rivals (Table 1) run from no information to flexible non-linear learners. Ridge on item-level answers is the natural linear baseline for item-level personality prediction [@elleman2020biscuit]. P4, a ridge with α = 30, is the benchmark for every comparison. Its penalty was fixed without tuning, whereas P5, P6 and H9-b are tuned by cross-validation on the cohort. The order of the rivals therefore holds only at the given settings. Development data later showed that α = 30 is under-regularised: CV selects α = 300. The benchmark was kept, and P4-CV is reported as a qualifier: its Δ stands next to the Δ to P4 in every table. Where it changes a conclusion, both readings are stated. The word "parity" is used only with its reference named: parity with P4 is not parity with P4-CV.

H9-a and H9-b read item text without using the cohort. H9-b reimplements a per-person nearest-neighbour regression on item embeddings [@abdurahman2024deep] from the source's description. The V-M1 mixtures ask whether non-linear response-style structure, which ridge cannot represent, beats ridge. With one component, the mixture of regressions is exactly P4. PS is a simple response-style rival; it does not reproduce the scale-use model of Grimmond et al. [@grimmond2025response]. Multiple imputation by chained equations (P8, MICE) is included as a descriptive rival. Other strong rivals were not run: TabPFN, an ordinal item-response (MIRT, graded-response) model and a graph model of the GEMS type [@suh2026graph]. Section 6.4 lists them as a limitation.

**Table 1.** Rivals on the same input: 20 history answers, with the 2,000 IPIP-4 training respondents as the cohort.

| Code | Model |
|---|---|
| P0 / P1 | Scale midpoint / cohort mean of each item |
| PS | Response style (answer histograms within domain × key) → ridge |
| P2 | Keyed domain scores of the history → ridge |
| P3 | Five-factor model, conditional expectation |
| **P4** | **Ridge on 20 standardised answers, α = 30 (benchmark)** |
| P4-CV | Same ridge, α by 5-fold CV (qualifier) |
| P5 / P6 / P7 | kNN / soft-impute [@mazumder2010spectral] / gradient-boosted trees, tuned by CV |
| P8 | MICE: iterative imputation with Bayesian ridge, trained on all 50 items of the cohort (descriptive) |
| T0 | Item-text embeddings → ridge |
| H9-a / H9-b | Text-similarity rule / per-person kNN on item embeddings (no cohort) |
| V-M1 | Gaussian mixture or mixture of ridge regressions, K by CV |

### 3.4 Language-model approaches

The language-model approaches (Table 2) differ in how much of the cohort they can use.

**Table 2.** Language-model approaches.

| Code | Base model(s) | Cohort access | Role |
|---|---|---|---|
| T1 | Qwen3-0.6B, personal LoRA on a shared adapter | item marginals | primary |
| T2 (R3) | Qwen3-4B-Base, pooled LoRA reader | full | primary if it passes the gate |
| T5 | Qwen3.5-9B, same reader | full | primary |
| T5 series | Qwen3.5-2B/4B, Qwen3.6-27B | full | descriptive; 4B is the fallback for T5 |
| T5-perm / T5-rep | as T5, histories permuted within key / repeat run | full | controls |
| T5-2B-relabel | Qwen3.5-2B, item texts consistently permuted across items in training and scoring | full | control, descriptive |
| T5 variants | platform-chosen and stronger recipes; Gemma-3-4B, gpt-oss-20b; batch size 8 | full | secondary |
| R5 | qwen3.5-397b, deepseek-v4-flash, glm-5.2, gemma-4-31b-it | none | primary |
| R5-icl | the same four, with 50 respondents in the prompt | sample | co-primary |

The pooled readers were fine-tuned on the Adaption platform on 40,000 rows: one row per training person, history and target item. Each prompt lists the 20 history statements with the person's answers, then the target statement, and the completion is one digit. A single LoRA recipe (rank 16, two epochs, learning rate 10⁻⁴, one platform iteration) was fixed in advance for every base. T5-perm keeps the targets but permutes the histories within domain and key, so comparing it with T5 shows whether the adapter's pairing needs the link between histories and targets. The checkpoints revealed that the platform packs sequences at maximal batch size, which leaves only 184 optimiser steps. Recipe and model-family variants were also trained. Small-batch runs were added after the T5-2B result on IPIP-4 had been seen.

The platform does not serve fine-tuned models, so the adapters are scored on a rented GPU with vLLM. The prediction is the expectation over the probabilities of the digits 1–5. The fine-tuning template is undocumented, and a first raw reading of T2 put almost no probability on digits. The reading format is therefore chosen by the lowest negative log-likelihood on 200 training people. A technical gate then requires more than 0.9 of the probability mass on the digits and at least 95% valid predictions.

R5 asks each hosted model for a JSON probability distribution over 1–5 for each target item, under fixed decoding: temperature 0, no reasoning, at most 1,500 tokens. Each person is scored with the real history, four within-key permutations of it, and no history. A model qualifies if, on training people, at least 95% of its responses are valid and its signal SD exceeds 0.05. The signal SD is the between-person SD left after subtracting repeat-call noise. Three derived predictors are fitted on training people only. R5-mc substitutes the cohort item means, R5-cal recalibrates each item, and R5-stack adds a cross-fitted β_j(R5 − P4) to P4. R5-icl prepends 50 randomly drawn training respondents, each with their history and target answers. This is the in-context imputation design of Holtdirk et al. [@holtdirk2026imputation] on our equal input. Under a platform limit of about 25 requests per minute per account, call volumes were fixed in advance. If R5 has not covered all 1,600 IPIP-5 people by the cutoff, it is evaluated on the first 800.

### 3.5 Metrics

For each approach, accuracy is the MSE over the ten target items. Δ = MSE(X) − MSE(P4), with 95% intervals from a paired bootstrap over people (10,000 draws). The same Δ against P4-CV is reported next to it.

An approach can lose to ridge because it has the wrong item means even while ordering people correctly. X-mc replaces X's item means, estimated on training people, with the cohort means. Level is L = MSE(X) − MSE(X-mc), and deviations are D = MSE(X-mc) − MSE(P1). By construction, L + D = MSE(X) − MSE(P1). In the language of person-perception accuracy, L, the error in item means, is closest to normative accuracy (Cronbach's elevation plus stereotype accuracy), and D to the remaining, distinctive part. The pairing contrast below, with response style held fixed, is closest to Cronbach's differential accuracy, or distinctive accuracy in Biesanz's terms [@cronbach1955processes; @furr2008profile; @biesanz2010social].

The pairing contrast C asks whether a prediction uses the link between a specific answer and a specific item. Test people in one random half are matched to people in the other half on the histogram of their history answers. For each pair, the difference between the two person-centred prediction profiles is multiplied by the difference between their person-centred answer profiles. C is this score on real histories minus its mean over four within-key permutations. Permuting within key keeps response style and domain level but breaks which answer belongs to which item. We call the result item pairing rather than nuance [@mottus2017nuances], because calibration (Section 3.6) attributes the ridge's C to heterogeneous factor loadings. Since one random pairing adds noise of its own, C̄ averages C over 50 pairings, with an interval from a bootstrap over people's influence values. LLM predictions can be compressed or exaggerated. C̃ = k·C rescales them to the amplitude of the ridge, with k = SD(P4)/SD(X) between people on training data. The equivalence bands for R5 are ±0.25·C̄(P4).

Two caveats limit what C and C̃ mean. First, under heterogeneous loadings the ridge's C is fully explained by those loadings, so "pairing" here means knowledge of the loading pattern, which the factor model P3 also has. A share of ridge's pairing is therefore a share of that pattern. Second, C̃ normalises by the total between-person SD. A noisy copy of P4 therefore gets a lower C̃ than P4, so a low ratio mixes noise with missing pairing. For adapters, k comes from their own training people, and it errs upward: for T5-9B it is 1.297 on training people against 1.230 on test people, so C̃ is about 5% higher than a test-based k would give.

S1p asks whether an approach's pairing signal lies outside what ridge already extracts. It is the partial correlation between the approach's real-minus-permuted prediction and the answer, controlling for real and permuted ridge predictions along the regularisation path α ∈ {3, 30, 300, 3,000}. A positive S1p means information beyond ridge's regularisation path on the same cohort. It means neither information beyond the cohort nor higher accuracy. Its interval also includes the variance from refitting the path on bootstrapped training sets.

Finally, N\* is the smallest cohort size, from 1 to 2,000, at which the better of P1 and P4, trained on 200 random subsamples of that size, matches X's MSE. We separate two kinds. N\*₀ is the exchange rate of an approach that uses no cohort answers (R5, the text methods without a cohort). N\*_trained is the rate of an approach trained on the 2,000 cohort people (T5, T1, R3). It is bounded above by that cohort and is better read as cohort efficiency than as the worth of a prior. N\* is reported on the grid and, descriptively, by log-linear interpolation between grid points. A sensitivity analysis widens the envelope to the best of P1, P2, P3, P4 and P4-CV at each N (same subsamples). N_eq (Section 4.5) is a different unit: it measures how close an item kernel lies to the human one, not how well a person is predicted.

### 3.6 Calibration and controls

Every instrument was first tested on synthetic data with a known truth (E1). A five-factor model fitted to the IPIP-4 training respondents generated 200 data sets per condition, rounded to 1–5. Under the exact null, loadings and thresholds are equal within each domain × key group, so the true C is zero. The interval for C(P4) excluded zero from above in 1.0% of sets, below the 7.5% threshold. Empirical loadings with no item-specific signal already give C(P4) = 0.100, against 0.090 observed on IPIP-4. As a result, the power criterion was met trivially.

The same exercise exposed instrument defects, which were fixed before any IPIP-5 analysis. The original subset statistic was biased downward (−0.077 under the null), which made "subset" nearly automatic. It was replaced by the path-controlled S1p. On synthetic nulls S1p gave false positives in 0–7.5% of sets at a nominal 5%, and it had 100% power against non-linear signal outside the path. The original negative control was underpowered: under the null it passed for P4 only 48% of the time. It became a criterion over 100 permutations of the target among test people. At least 78 of the 100 90% intervals must cover zero, and the mean C̃ must be equivalent to zero within ±0.25·C̄(P4). The under-regularised benchmark gained the P4-CV qualifier. A missing check for leakage into training was added: targets are permuted among training respondents before refitting, 100 times. For learners that use only the cohort, the 99% interval of the mean C̃ must contain zero. On IPIP-4 this check detects leakage of 5% of test people at z ≈ 9–11, but it cannot detect memorisation during pre-training. On IPIP-5, two placebo gates guard the S1p test: if a ridge with α = 100 or α = 1,000 shows signal outside the path by S1p, the S1p result is not interpreted.

The permuted-history twin shows whether an adapter's pairing needs the link between histories and targets. It cannot show whether the model's prior knowledge of the item texts contributes. We therefore added an item-text relabelling control (T5-2B-relabel, Table 2). Its design and reading rule are given with the results (Sections 4.2 and 6.1).

### 3.7 Hypotheses and decision rules

Each hypothesis is read as holding, failing, or undecided for insufficient precision, or as not tested with a stated reason. "For every X" requires each X to pass on its own. Failures "for some X" use one-sided bootstrap p-values with Holm correction [@holm1979simple]. A failure requires both the interval bound and the Holm p; holding requires only the interval bound.

**Table 3.** Decision rules. L and U are the bounds of the 95% interval.

| Question | Quantity | Holds | Fails |
|---|---|---|---|
| No gain / large loss | Δ (T1, T2, R5) | L > −0.02 / L > +0.10, every X | U < −0.02 / U < +0.10, some X |
| Less pairing than P4 | C̃̄(P4) − C̃̄(X) (T1, T2, T5) | L > 0 | not specified |
| Pairing against zero | C̃̄(X) | T1, T2, T5: L > 0. R5: 90% CI within ±0.25·C̄(P4) | U < 0. R5: L > 0 or U < 0 |
| Pairing inside ridge's path | S1p(X), if L of C̃̄ > 0 | U < 0.02 and L ≤ 0 | Holm p < 0.05 (takes precedence) |
| Exchange rate | N\*₀ (R5) | ≤ 50 | > 200 |
| Against text methods | MSE(R5) − best no-cohort rival | U < 0 | L > 0 |
| Prompted: mean-corrected / stacked | R5-mc − P1 / R5-stack − P4 | L > −0.02 / L > −0.005 | U < −0.02 / U < −0.005 |
| Fine-tuned: alone / stacked | T5 − P4 / T5-stack − P4 | L > −0.02 / L > −0.005 | U < −0.02 / U < −0.005 |
| Fine-tuned: real vs permuted | C̃̄(T5) − C̃̄(T5-perm) | L > 0 | — |
| In-context | R5-icl, rules of fine-tuned alone, prompted stacked, pairing against zero | | |
| Response-style mixtures | V-M1 − P4 | gain: U < −0.01 | failure (predicted): L > −0.01 or K = 1 |

**Stacking sensitivity (S-stack).** In the primary stack, X-stack = P4 + β_j(X − P4), with β_j fitted by OLS on IPIP-4 training people 0–399. For the adapters these are people they were trained on. Their in-sample predictions are too good, so β_j is too large, the stack over-weights the reader on new people, and the result leans towards "the language model adds nothing". A sensitivity analysis fits β_j instead on IPIP-4 test people, whom no adapter saw: all 1,600 (800 for T5-27B; the first 200 for R5), with P4 as the usual cohort prediction. These β_j are then applied to IPIP-5 unchanged, and the three stacking comparisons are read again with the same thresholds, in a separate row labelled "S-stack". If the two readings differ, we report that the result "depends on the stacking fit" and give both numbers. On IPIP-4 itself the S-stack is in-sample, because β is fitted and evaluated on the same people (Section 4.2).

If T5-9B is not scored, the fine-tuned comparisons use T5-4B and are reported as a claim about that class.

### 3.8 Analysis history and disclosures

A first design was fixed on 4 December 2026, after pre-tests on IPIP-4. Table 3a lists the base design (v3) and every later step. IPIP-4 served as development data throughout, and every step precedes the IPIP-5 analysis. Times are Moscow time. The column "Seen when made" states which development results existed. Rows marked **after development results** were made after IPIP-4 results bearing on them had been seen.

**Table 3a.** Design steps during development.

| Step | Date, time | What it changed | Seen when made | Status |
|---|---|---|---|---|
| v3 | 4 Dec, 19:20 | Null calibration, L/D, C̃, three-outcome rules | IPIP-4 pre-tests of the cohort rivals | base design |
| v3.1 | 4 Dec, 19:36 | Duplicate handling, reserve | IPIP-5 aggregates only (duplicate counts) | before prediction |
| v3.2 | 4 Dec, 19:40 | R5-icl, T5 size series, robustness, method V | R5 pilot on 20 training people; no test predictions of new variants | before prediction |
| v3.3 | 4 Dec, 19:51 | Call volumes under the API limit | No new results | before prediction |
| v3.5 | 4 Dec, 21:53 | Recipe and model-family variants of T5 | No T5 predictions yet | before prediction |
| v3.4 | 4 Dec, 22:28 | S1p replaces the subset statistic; C̄ over 50 pairings; new negative-control criterion; P4-CV qualifier; leakage control | Synthetic calibration; values of S1p and the negative control on IPIP-4 and IPIP-1 | **after specific values** |
| v3.5.1 | 4 Dec, 22:52 | Small-batch T5 variants | T5-2B-real on IPIP-4 (Δ +0.283, L 0.204; later void, Section 4.2) | **after specific values** |
| v3.6 | 5 Dec, 00:06 | Cohort curve for the exchange rate; cross-fitted T1 training predictions; closed list of predictions | No new IPIP-4 numbers viewed for these decisions | before prediction |
| v3.7 | 5 Dec, 01:23 | R5 call volumes fitted to the preprint deadline | No R5 results viewed | before prediction |
| v3.8 | 5 Dec, 01:36 | E11 item kernel | Before any E11 computation | before computation |
| v3.9 | 5 Dec, 01:48 | E11e cross-modal kernel; V-M2-lite | Before computation | before computation |
| v3.10 | 5 Dec, 01:50 | Scaling, structure-versus-level and crossover questions and the exchange-rate framing; forecasts N\* ≤ 50 and no significant rise with size | Cohort rivals, T1, R3, and the void T5-2B numbers; written before the merge error was found (02:50) and before any valid T5 result | **after development results** |
| v3.11 | 5 Dec, 01:52 | Cutoff moved to 6 Dec 15:00 | As for v3.10 | procedural |
| v3.12 | 5 Dec, 02:00 | Structure against level with scale | Kernels of two embedding models only | before computation |
| v3.13 | 5 Dec, 02:02 | I-JEPA as third reader | Before E11e computation | before computation |
| v3.14 | 5 Dec, 02:29 | Crossover slope shrinkage, candidate list, grid and median; a failure needs both bound and Holm p | Dry run on IPIP-4 (T1 and the void T5-2B) showed unstable crossover calibration | **after development results** |
| v3.15 | 5 Dec, 06:45 | E11f (Plato's key) | Before E11f computation; valid T5-9B result on IPIP-4 already seen | before computation |
| v3.16 | 5 Dec, 06:48 | Structure-versus-level wording after Balestriero & LeCun; E11 reported at k ∈ {3, 5, 10, 20} | Before hidden-state kernels | wording only |
| v3.17 | 5 Dec, 09:30 | Platform-recipe 9B scored on all 1,600 | Its result on the first 400 IPIP-4 people (Δ −0.003) | **after development results** |
| v3.18 | 5 Dec, 18:33 | Classical glyphs in E11e and V-M2-lite | Before E11e and V-M2-lite; T5 size series on IPIP-4 seen | before computation |
| v3.19 | 6 Dec, 07:55 | S-stack; N\*₀ and N\*_trained; wider envelope and interpolation; P4-CV next to P4; MICE; scoring-key kernel; raw-answer reader for E11f; item-text relabelling control | All of Section 4 | **after development results**; adds sensitivities and descriptive blocks only |
| v3.20 | 6 Dec, 10:51 | How results are summarised; "reproduced" is descriptive; relabelling ratio also on IPIP-5 | Generator of Section 5 run on the IPIP-4 dry run; no IPIP-5 target | before IPIP-5 analysis; thresholds unchanged |

Three disclosures follow. First, S1p and the new negative-control criterion were chosen after their values had been seen on IPIP-4 and IPIP-1. Their results on IPIP-5 therefore carry the weight, and the original versions are reported alongside. On IPIP-4, S1p found pairing outside ridge's path (Section 4.3), against our thesis, so this change did not favour it. Second, the steps marked "after development results" were not blind to IPIP-4. v3.10 introduced the exchange-rate framing and our forecasts after the void T5 numbers had been seen. v3.14 made a failure require both the bound and the Holm p. This makes failure harder for every hypothesis, including those whose failure would go against our thesis (the stacking comparisons); by its own record, the change was not tried against outcomes on IPIP-4. v3.17 added a variant that had looked favourable on 400 people. v3.19 adds only sensitivities and descriptive blocks and leaves every decision rule unchanged. Third, some operational choices were made outside these steps and are logged with the analyses: for the scaling slopes of structure and level, the significance method, the primary kernel metric and the reading of two structure measures (D1–D5); for E11f, PCA to k = 199 components, pooled-ratio group shares and the rule that a share is undefined when the receiving reader's gain includes zero; for P8 and the S-stack, their implementation details. IPIP-4 has been analysed repeatedly, so Section 4 reports development results.

Fourteen later analyses, designed after the IPIP-5 results, are not part of Table 3a. v3.21 (Section 5.9), v3.25 (Section 5.12), v3.26 (Section 5.13), v3.28 (Section 5.14) and v3.31 (Section 5.16) are tests on new reserve people. v3.22 (Section 5.10) is a test on the 100NP corpus, which was not held out. v3.23 (Section 5.11) is a sensitivity check on targets already analysed, and v3.24 (Appendix B, Table B2), v3.27 (Appendix B.0) and v3.29 (Appendix B.0) are picture experiments on IPIP-4. v3.30 (Section 5.15) is a re-analysis of the public Twin-2K-500 digital twins, v3.32 (Section 5.17) a transfer of the v3.31 method to the 100NP data, v3.33 (Section 5.19) and v3.34 (Section 5.20) tests with the held-out GSS 2024 wave. Section 5.12 also reports a rescoring of v3.25 with proper scoring rules. Across these tests we did not apply a family-wise correction; each is reported with its own decision rule. The comparisons with the ridge are far from zero; the borderline intervals (the reserve hybrid and the tuned ridge with Gemma's forecasts) are read as such.
