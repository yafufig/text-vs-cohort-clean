<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# R6. Textual and psychological approaches to predicting responses: the ladder of competitors and the cohort curve

Version 1.0, fixed on December 4, 2026. At the time of fixing, test responses for IPIP‑4 had not been read. R4 on IPIP‑4 is in the queue; R3 and R5 have not been evaluated. On IPIP‑1…3, the P2, P3, and T4 models described here were not run.

## Question

A personalized LLM knows about the connections between questionnaire items from their wording. Psychological models know about them from the responses of the cohort. Three questions arise:

1. How many people in the training cohort does a psychological model need to predict a new person's responses as accurately as the textual approach, which does not need a cohort?
2. At what level of personality description does each approach operate: response style, Big Five traits, or individual items (nuances)?
3. How well does text alone reproduce the empirical structure of connections between items?

## Data

IPIP‑50, IPIP‑4 sample according to the [R3 protocol](adapter-identity-r3-protocol.md): 2,000 training people, 1,600 test people. Histories E+A and ES+O, target — 10 items C, as in the entire article. For replication, items A and C (without LLM) are also calculated on IPIP‑1, IPIP‑2, and IPIP‑3. These samples are already unsealed, so the result on them is replication, not confirmation.

## Competitors

**Psychological approach** — uses training people:

| ID | Model | Level |
|---|---|---|
| P1 | Item mean | population |
| PS | Ridge on histograms of responses in "domain × key" groups (as in the article) | response style |
| P2 | Linear regression of the target item on scores of two history domains. Score — mean across items of the domain taking the key into account | Big Five traits |
| P3 | Factor model: `FactorAnalysis(n_components=5)` on all 50 items of training people. Prediction — conditional mean of target items given observed history items under a Gaussian factor analysis model | psychometric model with latent traits |
| P4 | Ridge on items (`alpha=30`, standardization, as in the article) | nuances |

**Textual approach** — the cohort is used only for the mean and scale:

| ID | Model |
|---|---|
| T4 | Semantic model. Statement embeddings — `Qwen/Qwen3-Embedding-0.6B`, revision `97b0c614`. For history item h and target item t, the weight is `w_ht = max(cos(h, t), 0)^2`, with the sign "key h × key t". Prediction: `ȳ_t + s_t · Σ_h w_ht · z_h / Σ_h |w_ht|`. Here z_h is the person's response, standardized by the means and standard deviations of items across training people; ȳ_t and s_t are the mean and standard deviation of the target across training people; `s_t` is multiplied by one global shrinkage coefficient fitted on training people. The cohort provides only marginal moments and a single number. Connections between items are taken from the text. |
| T1–T3, T5 | Personal LoRA (R4 on IPIP‑4), fine-tuned model (R3), prompt of large models (R5). Their final MSEs on the same test people are used |

## A. Cohort curve

For N ∈ {10, 20, 50, 100, 200, 500, 1,000, 2,000}, we take 20 random subsamples of training people (seed 6060; for N = 2,000, one sample). On each subsample, we train P1, PS, P2, P3, P4 and the shrinkage coefficient for T4. Models P3 at N < 50 and P4 at N < 20 may be unstable; we report the result as is.

**Metric** — MSE on 1,600 test people, averaged over two histories. For each N, we report the median across subsamples and the 10th–90th percentiles.

**Intersection point N\*(M, X)** — the smallest N from the grid at which the median MSE of psychological model M (P2, P3, P4) is not higher than the MSE of text-based approach X (T1, T3 models, T4, T5). The interval for N\* is obtained by bootstrapping over test people (1,000 samples, seed 42) on top of the medians across subsamples. If M does not catch up to X even at N = 2,000, we write "> 2,000". If M is already better than X at N = 10, we write "≤ 10".

There is no decisive threshold here. This is a descriptive estimate, and in the article it is presented exactly as such. Only the grid, seeds, and definition of N\* were preregistered.

## B. Ladder of levels

On the full cohort (N = 2,000) for each model P1–P4 and T4:

- MSE versus P4, paired bootstrap over people;
- centered contrast "real minus shuffled history", 4 permutations (`shuffle_within_key`, seed 1974), bootstrap over pairs. This is the same quantity as R1a.

**Expectation, verified by construction.** For P2, the contrast equals zero: the domain score does not change upon permutation within domain and key. This is a code check, not a result.

**Primary comparison of levels:** MSE(P2) − MSE(P4), i.e., how much precision the item level provides beyond traits. We interpret this together with the pairing contrast of text-based approaches: how much of this "nuanced" information the text extracts.

## C. Does the text know the questionnaire structure

All 1,225 pairs from 50 items of IPIP. We compare with the signed empirical correlation of items among 2,000 training people of IPIP‑4. Sources of pair evaluation:

- (a) signed cosine similarity of embeddings, with key sign accounted for;
- (b) cosine without accounting for the key;
- (c) large model evaluation: host models `qwen3.5-397b` and `deepseek-v4-flash` receive two statements and return the expected correlation of people's responses from −1 to 1. Parameters: `temperature=0`, `seed=0`, JSON. Only item texts are sent.

**Metrics:**

- Pearson and Spearman correlation with the empirical matrix across 1,225 pairs, bootstrap over items (1,000, seed 42);
- separately for pairs within one domain and for pairs from different domains.

## What does not change

No R6 result changes the decisions of R1–R5. Model selection after unsealing is not performed: the article reports all listed competitors.

## Cost

Parts A and B and embeddings (a, b) are computed locally, at no cost. Part (c) — about 2,500 short calls, less than one dollar.
