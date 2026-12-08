---
title: "Text vs. Cohort — Amendment v3.1 (IPIP‑5: Duplicates, Reserve, Separate Access)"
type: plan-amendment
created: 2026-12-04
status: pre-registered
version: v3.1
amends: "[[text-vs-cohort-plan-v3]]"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.1 to Plan v3

**When and why.** The amendment was made on 2026‑12‑04 after the blind IPIP‑5 manifest was built (`ipip5-manifest.json`, commit `b634c4b`). IPIP‑5 responses were not read, and there are no predictions for IPIP‑5. The basis is the reviews of task 0′: for compliance with the specification and for methodology.
- The manifest contains 3 test people from IPIP‑5 out of 1,600 whose 50‑vector of responses exactly matches someone from IPIP‑1…4. The archive rows do not intersect in this case (index intersection = 0).
- Plan v3 has no rule for such a case.

The other parts of v3 remain unchanged. Method V (images and clustering) will be registered as a separate version v3.2.

## 1. Duplicate Responses

- **Main analysis — all 1,600 test people**, as frozen in §6 of v3.
  - Reason: the archive rows are different. The match is a property of the responses, for example a stereotypical pattern, and in a fresh sample from the same population such patterns would occur with the same frequency.
  - We do not replace them with people 1,601+.
- **Pre‑registered sensitivity S‑dup.** The exclusion is performed by code based on hashes. No one looks at who these people are or what their responses are.
  - **S‑dup(a):** exclude test people from IPIP‑5 whose 50‑vector or any 30‑vector "history + C" (EXT+AGR+CSN or EST+OPN+CSN) exactly matches anyone from the 2,000 training people of IPIP‑4. Only this cohort participates in training X.
  - **S‑dup(b):** exclude all test people with an exact 50‑match with IPIP‑1…4.
- **Decision rule.** The verdict is issued based on the main analysis. A hypothesis whose outcome (confirmed / refuted / insufficient precision) changes in S‑dup(a) or S‑dup(b) is marked in the article as "unstable to duplicates". This especially concerns H10b and H11b with the threshold −0.005.
- For S‑dup, the C pairs are rebuilt on the remaining people using the same algorithm, seed 8149.

## 2. IPIP‑5 Reserve

Eligible IPIP‑5 rows after the first 1,600 (4,317 rows according to the manifest) are an inviolable reserve. They are not used for training, tuning, or sensitivity. They can only be used by a separate future version of the plan, prior to reading.

## 3. Separate Access to IPIP‑5

- Task 7 predictions use only the function that returns 40 history columns without target items C (`ipip5_access.load_ipip5_inputs`).
- Target columns are returned by `load_ipip5_targets`. It refuses to work until the prediction manifest `ipip5-predictions-manifest.json` with hashes of all files `work/ipip5/pred-*.npy` is committed.
- `adapter_identity_ipip.load_ipip5` remains for the manifest (its hash is frozen). It is not used for predictions.
- Prediction hashes are written to a new file. `ipip5-manifest.json` is not rewritten.

## 4. Manifest metadata

- The supplement `ipip5-manifest-addendum.json` contains:
  - Python and NumPy versions;
  - CSV parser dialect;
  - number of records and SHA‑256 of the `data-final.csv` member;
  - hashes of sorted index lists;
  - blind counters for S‑dup;
  - commitment hash of the 1,600 × 10 target matrix.
- Extra service numbers in the original manifest (`rows_passed_second_lottery` = 9,920, first lottery pool size, breakdown of matches by blocks) are recognized as acceptable. These are selection aggregates, not responses to targets.

## 5. Constraints (for S7 manuscript)

- The IPIP‑FFM archive is public, so the "sealed" nature of IPIP‑5 is procedural. Host models could have seen the archive during pretraining. This equally applies to IPIP‑1…5 and is checked under scenario D′ on 100NP and HEXACO.
- External timestamp: upon registering the plan in an external registry (OSF or AsPredicted), SHA‑256 hashes of files `ipip5-manifest.json`, `ipip5-manifest-addendum.json`, plans v3 and v3.1 are also recorded there.
