---
title: "IPIP‑5 Unsealing Protocol (after cutoff 2026‑12‑06 15:00, only by user decision)"
type: runbook
created: 2026-12-06
plan: v3.11 (cutoff), v3.19
---
<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->

# IPIP‑5 Unsealing Protocol

All commands are from the root of the `text-vs-cohort` repository, `A = outputs/topic-search/fresh-fields-and-personality/article-study`. Order is mandatory: predictions are fixed before reading goals.

## 0. Cutoff 15:00 (without user decision — only this)
1. Stop R5 schedulers: `pkill -f r5_scheduler` (by PID, without touching your own ssh/shell session).
2. If T5‑2b‑relabel evaluation is in progress — wait; if it did not complete by 15:00 on IPIP‑5 — status "not tested (deadline)" is recorded in the log before the manifest.
3. Relabel predictions are already in work/t5/probs/ (full protocol, GPU; descriptive X, v3.19 §7).
4. `.venv/bin/python $A/adapter_identity_confirm5.py manifest-draft` → check `work/ipip5/predictions-manifest-draft.json`: each X has status "confirmed" or "not tested: reason"; no status "expected".
5. Log entry: cutoff time, R5 coverage (N = 1,600 / rule 800), R5‑icl N, T5‑2b‑relabel status.

## 1. User decision "unseal"
6. Record the decision verbatim in the log with timestamp.
7. `cp work/ipip5/predictions-manifest-draft.json $A/ipip5-predictions-manifest.json`, change field status to "REGISTERED", add v3.20 to plan_versions, `git add` + commit + push. **Only after the commit** will the goals loader open.
8. `cd $A && ../../../../.venv/bin/python adapter_identity_confirm5.py run --corpus ipip5 --out-prefix adapter-identity-confirm5-ipip5` (one frozen command; verdicts H1–H16 + S‑stack + S‑dup).
9. H17 with behavioral part R5: `.venv/bin/python $A/h17_prh_vs_lecun.py run --confirm5 $A/adapter-identity-confirm5-ipip5.json`.
10. T5‑2b‑relabel: ratio R = C̃̄(relabel)/C̃̄(t5‑2b‑real) on common people with people bootstrapping — on IPIP‑4 (400) and IPIP‑5 (400) — reading rule v3.19 §7.
11. Commit aggregates (json/md), without individual data.

## 2. Manuscript
12. S5: `cd $A && OMP_NUM_THREADS=2 ../../../../.venv/bin/python manuscript/make_s5.py --json adapter-identity-confirm5-ipip5.json --ipip4-json adapter-identity-confirm5-ipip4-dryrun-v319.json` → manuscript/preprint-v3-S5-confirmatory.md + abstract-numbers.json; check stderr for UNTRANSLATED; resolve places [SCENARIO: decide] (plan ambiguities: D′ under H12b; only S‑stack; E; several scenarios at once) and record the decision in the log; add S5 to build_preprint.py.
13. Remove labels [IF CONFIRMED]/[IF NOT]/[S5] in S6; abstract; summary table "question → experiment → answer" updated.
14. Second review (fast pass) and PDF build.

## If the user does not decide to unseal
The manuscript remains with exploration (S4) and conditional S6; IPIP‑5 is sealed; the draft manifest is stored locally.
