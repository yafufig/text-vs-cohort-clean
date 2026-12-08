---
title: "Text vs. Cohort — amendment v3.20 (resolving scenario selection ambiguities before unsealing)"
type: plan-amendment
created: 2026-12-06
status: pre-registered
version: v3.20
amends: "[[text-vs-cohort-plan-v3]] §8, v3.4 §6, v3.19 §1"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.20

**When and why.** 2026-12-06, before the 15:00 cutoff and before unsealing IPIP-5 (objectives were not read; the prediction manifest was not committed). The Section 5 generator (`manuscript/make_s5.py`), tested on a dry run of IPIP-4, found places where the scenario selection rules in v3 §8 are ambiguous. These are closed here, before any IPIP-5 verdict is known. Verdicts and thresholds do not change; only how combinations of verdicts are translated into scenarios and text changes.

## Rules

1. **D′ and H12b.** v3 §8 names refutation of H10b or H11b as the trigger for D′; v3.4 §6 places H12b in the same row as them as the benchmark for "X adds to ridge". Decision: **refutation of H12b also triggers D′** (with the same consequences: external repetition before submission).
2. **Only the S-stack row.** If the main H10b/H11b/H12b is not refuted, but only its S-stack row is refuted (v3.19 §1) — **D′ is not triggered**; in the text: "the addition to ridge depends on stacking fit", both numbers side by side. If the main one is refuted but S-stack is not — D′ is triggered (main rule), S-stack is cited as a caveat.
3. **Scenario E.** Trigger E from v2 (stopping rule at 400 pairings) does not exist in v3. **E is not applied.** Verdicts of "insufficient precision" are reported as is, without a scenario.
4. **Multiple scenarios at once.** If several thesis-changing scenarios are triggered (B, C, D, D′, H), **all are reported**, consequences are summed; there is no priority. The thesis is formulated according to the strongest assertion that none of them refutes.
5. **G.** Condition G (N0 > 7.5 %) was resolved before IPIP-5 (§3.6); it is not recalculated in Section 5.
6. **"Was it reproduced" (IPIP-4 → IPIP-5), descriptively.** Class by 95 % CI of Δ: "worse", "better", "CI covers 0". "Yes" — the class matched; "direction only" — the sign of the point estimate matched; "no" — the sign changed. Without verdicts.
7. **T5-2b-relabel on IPIP-5.** Relation R (v3.19 §7) is calculated on IPIP-5 (first 400) by the same script with corpus replacement; reading follows the same rule; the result is descriptive.

## Where applied

`manuscript/make_s5.py` outputs `[SCENARIO: decide]` in these places; after unsealing, the coordinator replaces them according to rules 1–7 and references v3.20.
