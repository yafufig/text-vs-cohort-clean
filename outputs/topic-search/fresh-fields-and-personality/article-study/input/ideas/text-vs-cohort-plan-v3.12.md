---
title: "Text vs. Cohort — Amendment v3.12 (H17: PRH Fork vs. LeCun's Position — What Improves with Scale: Structure or Level)"
type: plan-amendment
created: 2026-12-05
status: pre-registered
version: v3.12
amends: "[[text-vs-cohort-plan-v3.8]] (E11), [[text-vs-cohort-plan-v3.10]] (H14, H15)"
methodology: quantitative
ipip5_seen: false
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# Amendment v3.12 — H17 (Descriptive, No New Challenges)

**When.** 2026-12-05, before E11 results on hidden states (GPU has not yet computed) and before unsealing IPIP-5. Only the cores of two embedding models are visible (E11 local).

**Two Positions.** (a) Huh, Cheung, Wang, Isola (2024, ICML; PRH): as scale increases, representations converge to a common statistical model of reality. (b) LeCun (2022, "A Path Towards Autonomous Machine Intelligence"): models trained only on text acquire only that part of the world expressed in language; scale does not correct this. In our task, "reality" is measured directly: the core of joint human responses (structure) and means/distributions of responses across items (level, calibration).

**H17.** Across a series of LLM-X, ordered by number of parameters (T5 2B/4B/9B/27B; bases for cores; R5 — by total number of parameters, where known), two slopes are estimated (Spearman ρ with log-size, bootstrap over people):
- **structure:** similarity of the item core with K_ref (E11a, mutual-kNN k=5) and C̃(X);
- **level:** L(X) from MSE decomposition.

**Interpretation (recorded in advance).**
- ρ_structure > 0 and ρ_level < 0 (both significant at 5%) → consistent with PRH;
- ρ_structure > 0 and ρ_level not distinguished from 0 or > 0 → consistent with LeCun's position ("form, but not measure");
- both not distinguished from 0 → ceiling of knowledge about people in this domain; neither position is confirmed by scale.
The number of points is small (4–8), therefore the conclusion is descriptive, with an explicit caveat about power.

**Author's forecast:** the second outcome (structure increases, level does not).
