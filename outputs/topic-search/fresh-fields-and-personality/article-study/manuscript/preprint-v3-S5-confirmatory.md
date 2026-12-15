
## 5 Tests on new items and people

### 5.1 Data and run

IPIP-5 is the main test sample. Its predictions were collected until 6 December, 11:26, earlier than the 15:00 cutoff set in v3.11. Collection then continued only for R5-icl on the first 200 IPIP-4 test people, which the S-stack fit of H12b needs (v3.19 §1); it ended at 12:37.

One secondary replicate, T5-4B-rep, could not be scored. Its predictions were computed on a rented GPU machine that was destroyed before they were downloaded. It is listed as "not tested (forecasts lost)" and carries no result.

This section reports the run of the analysis code on IPIP-5 (`adapter_identity_confirm5.py run --corpus ipip5`), generated 2026-12-06 12:52:57 MSK. The code had SHA-256 `d6560faa522c…`. The run passed 14 of its 14 self-checks. Results follow the decision rules of Section 3.7; Holm corrections are within each hypothesis [@holm1979simple].

**Table 8.** What the IPIP-5 run contains (all entries from the run's JSON).

| Item | Value |
|---|---|
| Test people (main sample) | 1,600 |
| Predictions file | SHA-256 `ccf67ef74816…`; git commit `98e06f4d40` at 2026-12-06T12:42:00+03:00 |
| R5, four hosted models | N = 1,600; complete block 0–1,599 for all four models; all four models complete for people 0–1,599 → N = 1,600 |
| R5 complete prefixes | Qwen3.5-397B 1,600; DeepSeek-V4-Flash 1,600; GLM-5.2 1,600; Gemma-4-31B-it 1,600 |
| R5-icl, four hosted models | N = 800; common complete prefix ≥ 400 (v3.7) |
| R5 secondary models | GLM-5.3-Flash: not tested (no data (cache/array missing)); Qwen3.8-27B: not tested (no data (cache/array missing)); Gemma-4-26B-A4B-it: not tested (no data (cache/array missing)) |
| H11 reader | T5-9B real; 9B (primary) |
| T2 / T5 readers scored | R3, Qwen3-4B-Base (1,600); T5-2B perm (1,600); T5-2B real (1,600); T5-4B perm (1,600); T5-4B real (1,600); T5-9B perm (1,600); T5-9B real (1,600); T5-9B rep (1,600); Platform recipe 9B (auto-9b-full) (1,600); T5-27B perm (800); T5-27B real (800); T5-2B relabel (400); Platform recipe 9B (auto-9b) (400); Small batch 4B (400); Small batch 9B (400); Gemma-3-4B (400); Stronger recipe 9B (400); gpt-oss-20B (400) |
| T2 / T5 not scored | T5-4B rep: forecasts lost: computed on GPU machine 1 but not downloaded before it was destroyed; re-scoring would need a GPU (vast.ai budget spent); secondary replicate, carries no result |
| Cohort and text rivals (local) | 22 |
| S-dup sensitivity (v3.1) | (a) 1, (b) 3 people excluded; counts match the earlier listing |
| Not ready at the run | R5-secondary:glm-5.3-flash: no data (cache/array missing); R5-secondary:qwen3.8-27b: no data (cache/array missing); R5-secondary:gemma-4-26b-a4b-it: no data (cache/array missing) |

### 5.2 Verdicts

Table 9 lists every hypothesis (held: H1, H2a, H4, H10b, H11a, H11c, H12a, H12b; did not hold: H1+, H2b, H9, H13; insufficient precision: H3, H10a, H11b, H12c, H16). Table 10 gives the statistic behind each result, per X. Every Δ is MSE(X) − MSE(reference) on the same people; Δ > 0 means worse than the reference. P4-CV, the qualifier of v3.4 §6, gains −0.0045 [−0.0066, −0.0024] over P4 on this sample.

**Table 9.** Hypotheses: results. S-stack: sensitivity of the stacking fit (v3.19 §1), a separate reading that leaves the main result unchanged. S-dup: duplicate exclusions (v3.1).

| H | Quantity and rule | Result | Key statistic [95% CI] | S-stack | S-dup |
|---|---|---|---|---|---|
| H1 | Δ = MSE(X) − MSE(P4); L > −0.02 every X | held | T1 personal LoRA: +0.5760 [+0.5419, +0.6115]; R3, Qwen3-4B-Base: +0.0583 [+0.0440, +0.0728]; R5 Qwen3.5-397B: +0.2758 [+0.2450, +0.3066]; R5 DeepSeek-V4-Flash: +0.2922 [+0.2696, +0.3151]; R5 GLM-5.2: +0.1622 [+0.1427, +0.1816]; R5 Gemma-4-31B-it: +0.3004 [+0.2795, +0.3214] |  | robust |
| H1+ | Δ = MSE(X) − MSE(P4); L > +0.10 every X | not held | T1 personal LoRA: +0.5760 [+0.5419, +0.6115]; R3, Qwen3-4B-Base: +0.0583 [+0.0440, +0.0728]; R5 Qwen3.5-397B: +0.2758 [+0.2450, +0.3066]; R5 DeepSeek-V4-Flash: +0.2922 [+0.2696, +0.3151]; R5 GLM-5.2: +0.1622 [+0.1427, +0.1816]; R5 Gemma-4-31B-it: +0.3004 [+0.2795, +0.3214] |  | robust |
| H2a | C̃̄(P4) − C̃̄(X); L > 0 | held | T1 personal LoRA: +0.0666 [+0.0508, +0.0828]; R3, Qwen3-4B-Base: +0.0650 [+0.0502, +0.0800]; T5-9B real: +0.0285 [+0.0179, +0.0394] |  | robust |
| H2b | C̃̄(X); T: L > 0; R5: 90% CI within ±0.25·C̄(P4) | not held | T1 personal LoRA: 0.0185 [0.0101, 0.0271]; R3, Qwen3-4B-Base: 0.0201 [0.0144, 0.0259]; T5-9B real: 0.0566 [0.0445, 0.0690]; R5 Qwen3.5-397B: 0.0078 [−0.0084, 0.0243]; R5 DeepSeek-V4-Flash: 0.0041 [−0.0138, 0.0225]; R5 GLM-5.2: 0.0088 [−0.0065, 0.0240]; R5 Gemma-4-31B-it: 0.0144 [0.0045, 0.0245] |  | **not robust to duplicates** (S-dup(a): not held; S-dup(b): insufficient precision) |
| H3 | S1p (path), full CI; Holm | insufficient precision | T1 personal LoRA: +0.0048 [−0.0097, +0.0193]; R3, Qwen3-4B-Base: +0.0154 [+0.0016, +0.0292]; T5-9B real: +0.0140 [−0.0042, +0.0323]; R5 Gemma-4-31B-it: +0.0060 [−0.0100, +0.0220] |  | robust |
| H4 | N\*₀ (R5), median envelope; ≤ 50 / > 200 | held | R5 Qwen3.5-397B: N\*₀ 10; R5 DeepSeek-V4-Flash: N\*₀ 10; R5 GLM-5.2: N\*₀ 20; R5 Gemma-4-31B-it: N\*₀ 10 |  | robust |
| H9 | MSE(R5) − best no-cohort rival; U < 0 | not held | R5 Qwen3.5-397B: +0.0047 [−0.0248, +0.0347]; R5 DeepSeek-V4-Flash: +0.0212 [+0.0019, +0.0399]; R5 GLM-5.2: −0.1088 [−0.1277, −0.0905]; R5 Gemma-4-31B-it: +0.0293 [+0.0131, +0.0447] |  | robust |
| H10a | MSE(R5-mc) − MSE(P1); L > −0.02 | insufficient precision | R5 Qwen3.5-397B: +0.0423 [+0.0270, +0.0578]; R5 DeepSeek-V4-Flash: +0.0048 [−0.0034, +0.0140]; R5 GLM-5.2: +0.0019 [−0.0087, +0.0126]; R5 Gemma-4-31B-it: −0.0072 [−0.0219, +0.0070] |  | **not robust to duplicates** (S-dup(a): held; S-dup(b): held) |
| H10b | MSE(R5-stack) − MSE(P4); L > −0.005 | held | R5 Qwen3.5-397B: +0.0011 [−0.0019, +0.0041]; R5 DeepSeek-V4-Flash: +0.0005 [−0.0024, +0.0035]; R5 GLM-5.2: +0.0023 [−0.0014, +0.0058]; R5 Gemma-4-31B-it: −0.0006 [−0.0039, +0.0027] | held | robust |
| H10c | R5-cal − P4 against 0.10 (descriptive) | descriptive | per-X table below |  | — |
| H11a | MSE(T5) − MSE(P4); L > −0.02 | held | T5-9B real: +0.0177 [+0.0076, +0.0276] |  | robust |
| H11b | MSE(T5-stack) − MSE(P4); L > −0.005 | insufficient precision | T5-9B real: −0.0023 [−0.0076, +0.0028] | insufficient precision | robust |
| H11c | C̃̄(T5) − C̃̄(T5-perm); L > 0 | held | T5-9B real: +0.0535 [+0.0412, +0.0661] |  | robust |
| H12a | MSE(R5-icl) − MSE(P4); L > −0.02 | held | R5-icl Qwen3.5-397B: +0.2782 [+0.2393, +0.3176]; R5-icl DeepSeek-V4-Flash: +0.2853 [+0.2524, +0.3192]; R5-icl GLM-5.2: +0.2755 [+0.2344, +0.3164]; R5-icl Gemma-4-31B-it: +0.1717 [+0.1455, +0.1984] |  | robust |
| H12b | MSE(R5-icl-stack) − MSE(P4); L > −0.005 | held | R5-icl Qwen3.5-397B: +0.0136 [+0.0089, +0.0185]; R5-icl DeepSeek-V4-Flash: +0.0104 [+0.0053, +0.0155]; R5-icl GLM-5.2: +0.0159 [+0.0116, +0.0203]; R5-icl Gemma-4-31B-it: +0.0088 [+0.0029, +0.0147] | held | robust |
| H12c | C̃̄(R5-icl); L > 0 | insufficient precision | R5-icl Qwen3.5-397B: 0.0020 [−0.0108, 0.0151]; R5-icl DeepSeek-V4-Flash: 0.0022 [−0.0066, 0.0109]; R5-icl GLM-5.2: 0.0040 [−0.0108, 0.0190]; R5-icl Gemma-4-31B-it: −0.0022 [−0.0136, 0.0092] |  | robust |
| H13 | MSE(V-M1) − MSE(P4); gain U < −0.01 | failure (CV selected K = 1 in both histories) | −0.0021 [−0.0030, −0.0013]; K = [1, 1] |  | — |
| H14 | N\* and ρ(log size, N\*) (descriptive) | descriptive | Section 5.4 |  | — |
| H15 | level share, C̃̄ ratio (descriptive) | descriptive | Section 5.4 |  | — |
| H16 | X-cal_N − envelope, N ≤ 20 | insufficient precision | best R5-icl Gemma-4-31B-it: Δ20 = +0.019 [+0.002, +0.034] |  | — |

**Table 10.** Statistic behind each result, per X. Estimates with 95% paired bootstrap intervals over people (C̃̄: influence intervals). Δ to P4-CV is the qualifier of v3.4 §6 (for stacks: P4-CV + β_j(X − P4-CV)). Holm p is one-sided, within the hypothesis.

| H | X | Estimate [95% CI] | Δ to P4-CV [95% CI] | Holm p | Outcome |
|---|---|---|---|---|---|
| H1 | T1 personal LoRA | +0.5760 [+0.5419, +0.6115] | +0.5805 [+0.5463, +0.6158] | 1.000 | held |
| H1 | R3, Qwen3-4B-Base | +0.0583 [+0.0440, +0.0728] | +0.0628 [+0.0501, +0.0755] | 1.000 | held |
| H1 | R5 Qwen3.5-397B | +0.2758 [+0.2450, +0.3066] | +0.2803 [+0.2505, +0.3100] | 1.000 | held |
| H1 | R5 DeepSeek-V4-Flash | +0.2922 [+0.2696, +0.3151] | +0.2967 [+0.2753, +0.3186] | 1.000 | held |
| H1 | R5 GLM-5.2 | +0.1622 [+0.1427, +0.1816] | +0.1667 [+0.1486, +0.1848] | 1.000 | held |
| H1 | R5 Gemma-4-31B-it | +0.3004 [+0.2795, +0.3214] | +0.3049 [+0.2849, +0.3250] | 1.000 | held |
| H1+ | T1 personal LoRA | +0.5760 [+0.5419, +0.6115] | +0.5805 [+0.5463, +0.6158] | 1.000 | held |
| H1+ | R3, Qwen3-4B-Base | +0.0583 [+0.0440, +0.0728] | +0.0628 [+0.0501, +0.0755] | < 0.001 | not held |
| H1+ | R5 Qwen3.5-397B | +0.2758 [+0.2450, +0.3066] | +0.2803 [+0.2505, +0.3100] | 1.000 | held |
| H1+ | R5 DeepSeek-V4-Flash | +0.2922 [+0.2696, +0.3151] | +0.2967 [+0.2753, +0.3186] | 1.000 | held |
| H1+ | R5 GLM-5.2 | +0.1622 [+0.1427, +0.1816] | +0.1667 [+0.1486, +0.1848] | 1.000 | held |
| H1+ | R5 Gemma-4-31B-it | +0.3004 [+0.2795, +0.3214] | +0.3049 [+0.2849, +0.3250] | 1.000 | held |
| H2a | T1 personal LoRA | +0.0666 [+0.0508, +0.0828] | — | 1.000 | held |
| H2a | R3, Qwen3-4B-Base | +0.0650 [+0.0502, +0.0800] | — | 1.000 | held |
| H2a | T5-9B real | +0.0285 [+0.0179, +0.0394] | — | 1.000 | held |
| H2a | R5 Qwen3.5-397B | +0.0773 [+0.0560, +0.0990] | — | — | descriptive (R5) |
| H2a | R5 DeepSeek-V4-Flash | +0.0811 [+0.0559, +0.1059] | — | — | descriptive (R5) |
| H2a | R5 GLM-5.2 | +0.0763 [+0.0553, +0.0978] | — | — | descriptive (R5) |
| H2a | R5 Gemma-4-31B-it | +0.0708 [+0.0537, +0.0876] | — | — | descriptive (R5) |
| H2b | T1 personal LoRA | 0.0185 [0.0101, 0.0271]; 90% [0.0115, 0.0256] | — | 1.000 | held |
| H2b | R3, Qwen3-4B-Base | 0.0201 [0.0144, 0.0259]; 90% [0.0153, 0.0250] | — | 1.000 | held |
| H2b | T5-9B real | 0.0566 [0.0445, 0.0690]; 90% [0.0464, 0.0670] | — | 1.000 | held |
| H2b | R5 Qwen3.5-397B | 0.0078 [−0.0084, 0.0243]; 90% [−0.0056, 0.0214]; bound ±0.0213 | — | 1.000 | insufficient precision |
| H2b | R5 DeepSeek-V4-Flash | 0.0041 [−0.0138, 0.0225]; 90% [−0.0109, 0.0196]; bound ±0.0213 | — | 1.000 | held |
| H2b | R5 GLM-5.2 | 0.0088 [−0.0065, 0.0240]; 90% [−0.0042, 0.0218]; bound ±0.0213 | — | 1.000 | insufficient precision |
| H2b | R5 Gemma-4-31B-it | 0.0144 [0.0045, 0.0245]; 90% [0.0061, 0.0228]; bound ±0.0213 | — | 0.043 | not held (uses the history as its own) |
| H3 | T1 personal LoRA | +0.0048 [−0.0097, +0.0193] | — | 0.461 | held |
| H3 | R3, Qwen3-4B-Base | +0.0154 [+0.0016, +0.0292] | — | 0.058 | insufficient precision |
| H3 | T5-9B real | +0.0140 [−0.0042, +0.0323] | — | 0.197 | insufficient precision |
| H3 | R5 Gemma-4-31B-it | +0.0060 [−0.0100, +0.0220] | — | 0.461 | insufficient precision |
| H3 | placebo ridge α = 100 | −0.0069 [−0.0298, +0.0160] | — | p = 0.723 | gate does not fire |
| H3 | placebo ridge α = 1,000 | +0.0064 [−0.0168, +0.0296] | — | p = 0.294 | gate does not fire |
| H3 | status | — | — | — | valid (placebo gates passed) |
| H4 | R5 Qwen3.5-397B | N\*₀ ≤ 10, censored below (exactly 10) (p10/p90 envelope 5 / 20); R5-mc 50, R5-cal 500 | — | — | held |
| H4 | R5 DeepSeek-V4-Flash | N\*₀ ≤ 10, censored below (exactly 10) (p10/p90 envelope 5 / 20); R5-mc 200, R5-cal 200 | — | — | held |
| H4 | R5 GLM-5.2 | N\*₀ 20 (p10/p90 envelope 10 / 50); R5-mc 200, R5-cal 500 | — | — | held |
| H4 | R5 Gemma-4-31B-it | N\*₀ ≤ 10, censored below (exactly 10) (p10/p90 envelope 5 / 20); R5-mc 500, R5-cal 500 | — | — | held |
| H9 | R5 Qwen3.5-397B | +0.0047 [−0.0248, +0.0347] | — | 0.757 | insufficient precision |
| H9 | R5 DeepSeek-V4-Flash | +0.0212 [+0.0019, +0.0399] | — | 0.048 | not held |
| H9 | R5 GLM-5.2 | −0.1088 [−0.1277, −0.0905] | — | 1.000 | held |
| H9 | R5 Gemma-4-31B-it | +0.0293 [+0.0131, +0.0447] | — | < 0.001 | not held |
| H10a | R5 Qwen3.5-397B | +0.0423 [+0.0270, +0.0578] | — | 1.000 | held |
| H10a | R5 DeepSeek-V4-Flash | +0.0048 [−0.0034, +0.0140] | — | 1.000 | held |
| H10a | R5 GLM-5.2 | +0.0019 [−0.0087, +0.0126] | — | 1.000 | held |
| H10a | R5 Gemma-4-31B-it | −0.0072 [−0.0219, +0.0070] | — | 1.000 | insufficient precision |
| H10b | R5 Qwen3.5-397B | +0.0011 [−0.0019, +0.0041] | +0.0024 [+0.0007, +0.0042] | 1.000 | held |
| H10b | R5 DeepSeek-V4-Flash | +0.0005 [−0.0024, +0.0035] | +0.0020 [+0.0002, +0.0038] | 1.000 | held |
| H10b | R5 GLM-5.2 | +0.0023 [−0.0014, +0.0058] | +0.0041 [+0.0017, +0.0065] | 1.000 | held |
| H10b | R5 Gemma-4-31B-it | −0.0006 [−0.0039, +0.0027] | +0.0008 [−0.0012, +0.0029] | 1.000 | held |
| H10b S-stack | R5 Qwen3.5-397B | +0.0023 [−0.0002, +0.0048]; β̄ 0.073 (fixed 0.087), fit n = 200 | +0.0068 [+0.0043, +0.0094] | 1.000 | held |
| H10b S-stack | R5 DeepSeek-V4-Flash | −0.0012 [−0.0039, +0.0015]; β̄ 0.053 (fixed 0.095), fit n = 200 | +0.0033 [+0.0009, +0.0057] | 1.000 | held |
| H10b S-stack | R5 GLM-5.2 | +0.0020 [−0.0003, +0.0044]; β̄ 0.070 (fixed 0.127), fit n = 200 | +0.0065 [+0.0040, +0.0092] | 1.000 | held |
| H10b S-stack | R5 Gemma-4-31B-it | −0.0003 [−0.0032, +0.0027]; β̄ 0.102 (fixed 0.121), fit n = 200 | +0.0043 [+0.0019, +0.0067] | 1.000 | held |
| H10c | R5 Qwen3.5-397B | R5-cal − P4 +0.0807 [+0.0635, +0.0979]; level share 0.77 | — | — | descriptive; upper < 0.10: yes |
| H10c | R5 DeepSeek-V4-Flash | R5-cal − P4 +0.0974 [+0.0788, +0.1170]; level share 0.98 | — | — | descriptive; upper < 0.10: no |
| H10c | R5 GLM-5.2 | R5-cal − P4 +0.0774 [+0.0610, +0.0942]; level share 0.97 | — | — | descriptive; upper < 0.10: yes |
| H10c | R5 Gemma-4-31B-it | R5-cal − P4 +0.0627 [+0.0481, +0.0775]; level share 1.03 | — | — | descriptive; upper < 0.10: yes |
| H11a | T5-9B real | +0.0177 [+0.0076, +0.0276] | +0.0222 [+0.0135, +0.0308] | 1.000 | held |
| H11b | T5-9B real | −0.0023 [−0.0076, +0.0028] | +0.0019 [−0.0021, +0.0057] | 0.841 | insufficient precision |
| H11b S-stack | T5-9B real | −0.0052 [−0.0085, −0.0020]; β̄ 0.309 (fixed 0.507), fit n = 1,600 | −0.0007 [−0.0033, +0.0017] | 0.456 | insufficient precision |
| H11c | T5-9B real | +0.0535 [+0.0412, +0.0661] | — | 1.000 | held |
| H12a | R5-icl Qwen3.5-397B | +0.2782 [+0.2393, +0.3176] | +0.2843 [+0.2466, +0.3220] | 1.000 | held |
| H12a | R5-icl DeepSeek-V4-Flash | +0.2853 [+0.2524, +0.3192] | +0.2914 [+0.2600, +0.3235] | 1.000 | held |
| H12a | R5-icl GLM-5.2 | +0.2755 [+0.2344, +0.3164] | +0.2816 [+0.2421, +0.3208] | 1.000 | held |
| H12a | R5-icl Gemma-4-31B-it | +0.1717 [+0.1455, +0.1984] | +0.1777 [+0.1535, +0.2027] | 1.000 | held |
| H12b | R5-icl Qwen3.5-397B | +0.0136 [+0.0089, +0.0185] | +0.0140 [+0.0099, +0.0181] | 1.000 | held |
| H12b | R5-icl DeepSeek-V4-Flash | +0.0104 [+0.0053, +0.0155] | +0.0112 [+0.0066, +0.0158] | 1.000 | held |
| H12b | R5-icl GLM-5.2 | +0.0159 [+0.0116, +0.0203] | +0.0188 [+0.0130, +0.0246] | 1.000 | held |
| H12b | R5-icl Gemma-4-31B-it | +0.0088 [+0.0029, +0.0147] | +0.0098 [+0.0048, +0.0147] | 1.000 | held |
| H12b S-stack | R5-icl Qwen3.5-397B | +0.0028 [+0.0008, +0.0048]; β̄ 0.000 (fixed 0.081), fit n = 200 | +0.0089 [+0.0049, +0.0129] | 1.000 | held |
| H12b S-stack | R5-icl DeepSeek-V4-Flash | +0.0016 [−0.0026, +0.0058]; β̄ 0.073 (fixed 0.036), fit n = 200 | +0.0077 [+0.0041, +0.0113] | 1.000 | held |
| H12b S-stack | R5-icl GLM-5.2 | +0.0073 [+0.0030, +0.0115]; β̄ 0.036 (fixed −0.026), fit n = 200 | +0.0134 [+0.0082, +0.0184] | 1.000 | held |
| H12b S-stack | R5-icl Gemma-4-31B-it | +0.0011 [−0.0025, +0.0045]; β̄ 0.046 (fixed 0.107), fit n = 200 | +0.0071 [+0.0034, +0.0109] | 1.000 | held |
| H12c | R5-icl Qwen3.5-397B | 0.0020 [−0.0108, 0.0151] | — | 1.000 | insufficient precision |
| H12c | R5-icl DeepSeek-V4-Flash | 0.0022 [−0.0066, 0.0109] | — | 1.000 | insufficient precision |
| H12c | R5-icl GLM-5.2 | 0.0040 [−0.0108, 0.0190] | — | 1.000 | insufficient precision |
| H12c | R5-icl Gemma-4-31B-it | −0.0022 [−0.0136, 0.0092] | — | 1.000 | insufficient precision |

For H11, neither (a) nor (b) holds in full.

### 5.3 Scenario

The scenario rules of v3 §8 (G, H, D′, T5 not scored) complement the table A–F of the outline. Table 11 applies them to the results of Table 9. Triggered: B (outline) and C (outline). Four further rules (v3.20) resolve the cases the original rules left open: when several scenarios trigger, all are reported and their consequences combine (rule 4); scenario E, whose v2 trigger does not exist in v3, does not apply (rule 3); an S-stack row alone would not trigger D′ (rule 2), and H12b counts with H10b and H11b for D′ (rule 1). Here B and C combine: prompted models do use the history but stay far worse than ridge, and the fine-tuned readers are not better than ridge but close to it.

**Table 11.** Scenario rules applied to the results (rules: v3 §8 and the outline table A–F; generator rule R6).

| Scenario | Rule | Evidence | Status | Consequence for the paper |
|---|---|---|---|---|
| G | N0 > 7.5% (instrument not calibrated; v3 §4, §8) | decided before IPIP-5 by the synthetic null check (Section 3.6); not part of this JSON | not re-evaluated here | if triggered: H2 and H3 descriptive; MSE decomposition (H10) and H11a/b become main |
| H | H10a held (v3 §8) | H10a: insufficient precision | not triggered | thesis: a language-model prompt adds no individual information beyond the cohort mean; the rest of the loss is level calibration |
| D′ | H10b or H11b not held (v3 §8; against P4, v3.4 §6) | H10b: held; H11b: insufficient precision; H12b: held; S-stack H10b: held, H11b: insufficient precision, H12b: held | not triggered | before submission: replication on external retest corpora (100NP, HEXACO); a block of the same archive is not enough |
| T5 not scored | platform or GPU unavailable (v3 §8) | H11 reader: T5-9B real; 9B (primary) | not triggered | H11 'not tested (platform)'; thesis narrows to prompts and small LoRAs |
| B (outline) | H2b not held for some R5 | H2b R5 rows: R5 Qwen3.5-397B insufficient precision, R5 DeepSeek-V4-Flash held, R5 GLM-5.2 insufficient precision, R5 Gemma-4-31B-it not held (uses the history as its own) | triggered | prompted models use the history but are still worse than ridge |
| C (outline) | H1 held and H1+ not held | H1: held; H1+: not held | triggered | thesis softens to 'not better, but close'; N\* grows |
| D (outline) | H1 not held | H1: held | not triggered | main result reverses: the language model adds to the cohort; leakage check and replication before submission |
| A (outline) | H1, H1+ held; H2b held (T1 > 0, R5 ≈ 0); H3 held for T1; H4 held; H9 held only for GLM-5.2 | H1: yes; H1+: no; H2b: no; H3 (T1): yes; H4: yes; H9 only GLM-5.2: yes | not triggered | thesis as stated |
| E (outline) | insufficient precision (v2 stopping rule → 400 pairs; equivalence in H2b not reached) | insufficient precision / not distinguished: H3, H10a, H11b, H12c, H16 | not applicable (v3.20 rule 3): its v2 trigger does not exist in v3; the results are reported as 'insufficient precision' | results 'insufficient precision', no change of thesis; enlarging the sample is forbidden |
| F (outline) | pictures (H5–H8) | H5–H8 withdrawn in v3 §5; method V not tested on IPIP-5 | not applicable | — |

### 5.4 Exchange rate, level share and the hybrid

Table 12 gives the exchange rate (H14). N\*₀ applies to approaches without cohort calibration; N\*_trained to readers fine-tuned on the 2,000-person cohort, which bounds it above (grid top 2,000; v3.19 §2). The interpolated and wide-envelope values are descriptive.

**Table 12.** Exchange rate N\* (H14). Grid: median envelope min(P1, P4) over 200 cohort subsamples, with the p10 / p90 envelope; person-bootstrap 95% interval; log-linear interpolation; wide envelope min(P1, P2, P3, P4, P4-CV) (grid / interpolated).

| X | Kind | n | N\* grid (p10 / p90) | Bootstrap 95% | Interpolated | Wide envelope |
|---|---|---|---|---|---|---|
| H9-a text rule | N\*₀ | 1,600 | 10 (5 / 20) | [10, 10] | 7 (between 5 and 10) | 10 / 7 (between 5 and 10) |
| H9-b Abdurahman | N\*₀ | 1,600 | 10 (5 / 20) | [5, 10] | 5 (between 5 and 10) | 10 / 5 (between 5 and 10) |
| R5-icl DeepSeek-V4-Flash | N\*₀ | 800 | 10 (5 / 20) | [10, 10] | 6 (between 5 and 10) | 10 / 6 (between 5 and 10) |
| R5-icl Gemma-4-31B-it | N\*₀ | 800 | 20 (10 / 50) | [20, 20] | 15 (between 10 and 20) | 20 / 15 (between 10 and 20) |
| R5-icl GLM-5.2 | N\*₀ | 800 | 10 (5 / 20) | [10, 10] | 7 (between 5 and 10) | 10 / 7 (between 5 and 10) |
| R5-icl Qwen3.5-397B | N\*₀ | 800 | 10 (5 / 20) | [10, 10] | 7 (between 5 and 10) | 10 / 7 (between 5 and 10) |
| R5 DeepSeek-V4-Flash | N\*₀ | 1,600 | 10 (5 / 20) | [10, 10] | 6 (between 5 and 10) | 10 / 6 (between 5 and 10) |
| R5 Gemma-4-31B-it | N\*₀ | 1,600 | 10 (5 / 20) | [10, 10] | 6 (between 5 and 10) | 10 / 6 (between 5 and 10) |
| R5 GLM-5.2 | N\*₀ | 1,600 | 20 (10 / 50) | [20, 20] | 17 (between 10 and 20) | 20 / 17 (between 10 and 20) |
| R5 Qwen3.5-397B | N\*₀ | 1,600 | 10 (5 / 20) | [10, 10] | 7 (between 5 and 10) | 10 / 7 (between 5 and 10) |
| T1 personal LoRA | N\*_trained | 1,600 | 5 (2 / 10) | [5, 5] | 3 (between 2 and 5) | 5 / 3 (between 2 and 5) |
| R3, Qwen3-4B-Base | N\*_trained | 1,600 | 500 (500 / 500) | [500, 500] | 336 (between 200 and 500) | 200 / 121 (between 100 and 200) |
| T5-27B real | N\*_trained | 800 | 2,000 (1,000 / 2,000) | [1,000, >2,000] | 1,239 (between 1,000 and 2,000) | 1,000 / 552 (between 500 and 1,000) |
| T5-2B real | N\*_trained | 1,600 | 1,000 (1,000 / 1,000) | [1,000, 2,000] | 827 (between 500 and 1,000) | 500 / 417 (between 200 and 500) |
| T5-2B relabel | N\*_trained | 400 | 500 (500 / 1,000) | [500, 2,000] | 478 (between 200 and 500) | 200 / 195 (between 100 and 200) |
| T5-4B real | N\*_trained | 1,600 | 1,000 (1,000 / 1,000) | [1,000, 2,000] | 798 (between 500 and 1,000) | 500 / 400 (between 200 and 500) |
| T5-9B real | N\*_trained | 1,600 | 1,000 (1,000 / 1,000) | [1,000, 2,000] | 881 (between 500 and 1,000) | 500 / 448 (between 200 and 500) |
| Platform recipe 9B (auto-9b) | N\*_trained | 400 | 1,000 (1,000 / 2,000) | [500, >2,000] | 927 (between 500 and 1,000) | 500 / 426 (between 200 and 500) |
| Platform recipe 9B (auto-9b-full) | N\*_trained | 1,600 | 2,000 (1,000 / 2,000) | [1,000, 2,000] | 1,025 (between 1,000 and 2,000) | 1,000 / 544 (between 500 and 1,000) |
| Small batch 4B | N\*_trained | 400 | 1,000 (1,000 / 2,000) | [500, >2,000] | 953 (between 500 and 1,000) | 500 / 439 (between 200 and 500) |
| Small batch 9B | N\*_trained | 400 | 1,000 (1,000 / 2,000) | [500, 2,000] | 833 (between 500 and 1,000) | 500 / 378 (between 200 and 500) |
| Gemma-3-4B | N\*_trained | 400 | 500 (500 / 1,000) | [500, 1,000] | 453 (between 200 and 500) | 200 / 179 (between 100 and 200) |
| Stronger recipe 9B | N\*_trained | 400 | 100 (50 / 200) | [20, 500] | 75 (between 50 and 100) | 50 / 36 (between 20 and 50) |
| gpt-oss-20B | N\*_trained | 400 | 20 (10 / 50) | [20, 50] | 18 (between 10 and 20) | 20 / 18 (between 10 and 20) |

- ρ(T5; T5-2B real, T5-4B real, T5-9B real, T5-27B real) = 0.77 [−0.77, 0.89]; interpolated 0.80, wide envelope 0.77 / 0.80 (grid / interpolated); without 27B: grid undefined (all N* equal), interpolated 0.50; leave-one-out (interpolated): without t5-2b-real 1.00, without t5-4b-real 1.00, without t5-9b-real 0.50, without t5-27b-real 0.50.
- ρ(R5; R5 Qwen3.5-397B, R5 DeepSeek-V4-Flash, R5 GLM-5.2, R5 Gemma-4-31B-it) = 0.77 [0.77, 0.77]; interpolated 1.00, wide envelope 0.77 / 1.00 (grid / interpolated); leave-one-out (interpolated): without R5:qwen3.5-397b 1.00, without R5:deepseek-v4-flash 1.00, without R5:glm-5.2 1.00, without R5:gemma-4-31b-it 1.00.
- ρ(R5-icl; R5-icl Qwen3.5-397B, R5-icl DeepSeek-V4-Flash, R5-icl GLM-5.2, R5-icl Gemma-4-31B-it) = −0.77 [−0.77, −0.77]; interpolated −0.20, wide envelope −0.77 / −0.20 (grid / interpolated); leave-one-out (interpolated): without R5-icl:qwen3.5-397b −0.50, without R5-icl:deepseek-v4-flash −0.50, without R5-icl:glm-5.2 −0.50, without R5-icl:gemma-4-31b-it 1.00.
- Our forecast in v3.10 (N\* ≤ 50 for every language-model X): does not hold.

**Table 13.** Level against structure (H15, descriptive). Level share = L / (MSE(X) − MSE(P4)) when the denominator is positive.

| X | L | Δ to P4 | Δ to P4-CV | Level share | C̃̄ / C̃̄(P4) | Lower C̃̄ > 0 |
|---|---|---|---|---|---|---|
| T1 personal LoRA | +0.1377 | +0.5760 | +0.5805 | +0.24 | 0.22 | yes |
| R3, Qwen3-4B-Base | +0.0075 | +0.0583 | +0.0628 | +0.13 | 0.24 | yes |
| T5-27B real | +0.0005 | +0.0098 | +0.0159 | +0.05 | 0.73 | yes |
| T5-2B real | +0.0003 | +0.0198 | +0.0243 | +0.01 | 0.57 | yes |
| T5-2B relabel | +0.0011 | +0.0384 | +0.0444 | +0.03 | 0.31 | yes |
| T5-4B real | +0.0021 | +0.0210 | +0.0255 | +0.10 | 0.50 | yes |
| T5-9B real | +0.0021 | +0.0177 | +0.0222 | +0.12 | 0.66 | yes |
| Platform recipe 9B (auto-9b-full) | +0.0013 | +0.0131 | +0.0176 | +0.10 | 0.87 | yes |
| Platform recipe 9B (auto-9b) | +0.0019 | +0.0160 | +0.0220 | +0.12 | 0.91 | yes |
| Small batch 4B | +0.0018 | +0.0151 | +0.0211 | +0.12 | 0.48 | yes |
| Small batch 9B | +0.0013 | +0.0194 | +0.0255 | +0.07 | 0.63 | yes |
| Gemma-3-4B | +0.0154 | +0.0416 | +0.0476 | +0.37 | 0.39 | yes |
| Stronger recipe 9B | +0.0137 | +0.1092 | +0.1152 | +0.13 | 1.09 | yes |
| gpt-oss-20B | +0.0997 | +0.1599 | +0.1659 | +0.62 | 0.17 | no |
| R5 Qwen3.5-397B | +0.1438 | +0.2758 | +0.2803 | +0.52 | 0.09 | no |
| R5 DeepSeek-V4-Flash | +0.1978 | +0.2922 | +0.2967 | +0.68 | 0.05 | no |
| R5 GLM-5.2 | +0.0707 | +0.1622 | +0.1667 | +0.44 | 0.10 | no |
| R5 Gemma-4-31B-it | +0.2180 | +0.3004 | +0.3049 | +0.73 | 0.17 | yes |
| R5-icl Qwen3.5-397B | +0.1189 | +0.2782 | +0.2843 | +0.43 | 0.03 | no |
| R5-icl DeepSeek-V4-Flash | +0.1500 | +0.2853 | +0.2914 | +0.53 | 0.03 | no |
| R5-icl GLM-5.2 | +0.0705 | +0.2755 | +0.2816 | +0.26 | 0.05 | no |
| R5-icl Gemma-4-31B-it | +0.0768 | +0.1717 | +0.1777 | +0.45 | −0.03 | no |

H16 (hybrid X-cal_N against the cohort envelope at the same N; v3.14): result **insufficient precision**; best candidate by training MSE at N = 20: R5-icl Gemma-4-31B-it. Candidates are R5, R5-icl and T1; T5 and T2 rows are descriptive.

**Table 14.** Hybrid X-cal_N (H16). ΔN = median over subsamples of MSE(X-cal_N) − MSE(envelope_N) [95% CI, people × subsamples]; Δ > 0 means worse than the cohort. N_x: first N at which the envelope is no worse than X-cal.

| X | N_x | Δ2 | Δ5 | Δ10 | Δ20 | Δ50 | Δ100 | Δ200 |
|---|---|---|---|---|---|---|---|---|
| R5-icl DeepSeek-V4-Flash | 2 | +0.180 [+0.057, +0.256] | +0.183 [+0.115, +0.246] | +0.120 [+0.077, +0.161] | +0.074 [+0.052, +0.098] | +0.016 [+0.008, +0.026] | +0.002 [−0.005, +0.009] | — |
| R5-icl Gemma-4-31B-it | 2 | +0.074 [−0.044, +0.182] | +0.036 [−0.002, +0.077] | +0.014 [−0.009, +0.037] | +0.019 [+0.002, +0.034] | +0.001 [−0.013, +0.015] | −0.007 [−0.019, +0.008] | — |
| R5-icl GLM-5.2 | 2 | +0.219 [+0.116, +0.345] | +0.109 [+0.062, +0.160] | +0.059 [+0.033, +0.085] | +0.043 [+0.027, +0.059] | +0.011 [+0.002, +0.021] | −0.001 [−0.008, +0.008] | — |
| R5-icl Qwen3.5-397B | 2 | +0.169 [+0.066, +0.279] | +0.082 [+0.043, +0.129] | +0.051 [+0.023, +0.075] | +0.041 [+0.023, +0.056] | +0.011 [−0.001, +0.024] | −0.002 [−0.011, +0.010] | — |
| R5 DeepSeek-V4-Flash | 2 | +0.011 [−0.094, +0.099] | +0.071 [+0.029, +0.108] | +0.121 [+0.077, +0.161] | +0.095 [+0.069, +0.131] | +0.031 [+0.018, +0.048] | +0.013 [+0.005, +0.022] | +0.016 [+0.006, +0.034] |
| R5 Gemma-4-31B-it | 5 | −0.010 [−0.118, +0.091] | +0.026 [−0.011, +0.065] | +0.026 [−0.002, +0.048] | +0.009 [−0.005, +0.025] | −0.015 [−0.025, −0.004] | −0.023 [−0.032, −0.013] | −0.018 [−0.026, −0.006] |
| R5 GLM-5.2 | 2 | +0.043 [−0.096, +0.111] | +0.047 [+0.014, +0.079] | +0.021 [−0.003, +0.040] | +0.016 [+0.005, +0.026] | +0.001 [−0.007, +0.010] | −0.008 [−0.014, +0.000] | −0.003 [−0.012, +0.010] |
| R5 Qwen3.5-397B | 2 | +0.098 [−0.008, +0.189] | +0.102 [+0.060, +0.145] | +0.044 [+0.020, +0.068] | +0.030 [+0.017, +0.042] | +0.005 [−0.003, +0.014] | −0.004 [−0.011, +0.004] | +0.001 [−0.008, +0.015] |
| T1 personal LoRA | 2 | +0.501 [+0.396, +0.599] | +0.301 [+0.249, +0.344] | +0.180 [+0.148, +0.216] | +0.101 [+0.081, +0.126] | +0.020 [+0.004, +0.037] | −0.011 [−0.023, +0.002] | −0.015 [−0.023, −0.002] |
| R3, Qwen3-4B-Base (descr.) | > 200 | −0.029 [−0.123, +0.049] | −0.030 [−0.062, +0.011] | −0.037 [−0.055, −0.012] | −0.026 [−0.038, −0.014] | −0.036 [−0.048, −0.025] | −0.043 [−0.054, −0.032] | −0.039 [−0.047, −0.027] |
| T5-27B real (descr.) | > 200 | −0.090 [−0.210, −0.012] | −0.044 [−0.097, −0.011] | −0.068 [−0.095, −0.038] | −0.054 [−0.076, −0.030] | −0.060 [−0.083, −0.036] | −0.066 [−0.088, −0.042] | −0.065 [−0.075, −0.043] |
| T5-2B real (descr.) | > 200 | −0.067 [−0.174, −0.001] | −0.058 [−0.100, −0.014] | −0.065 [−0.084, −0.039] | −0.047 [−0.064, −0.032] | −0.058 [−0.072, −0.043] | −0.065 [−0.078, −0.049] | −0.059 [−0.067, −0.048] |
| T5-2B relabel (descr.) | > 200 | −0.053 [−0.173, +0.035] | −0.036 [−0.071, +0.013] | −0.046 [−0.069, −0.016] | −0.037 [−0.057, −0.014] | −0.047 [−0.069, −0.026] | −0.056 [−0.076, −0.033] | −0.050 [−0.061, −0.026] |
| T5-4B real (descr.) | > 200 | −0.084 [−0.184, −0.003] | −0.054 [−0.099, −0.016] | −0.062 [−0.084, −0.039] | −0.049 [−0.066, −0.034] | −0.058 [−0.072, −0.042] | −0.065 [−0.079, −0.049] | −0.059 [−0.068, −0.047] |
| T5-9B real (descr.) | > 200 | −0.086 [−0.179, −0.007] | −0.056 [−0.099, −0.021] | −0.066 [−0.091, −0.043] | −0.055 [−0.070, −0.037] | −0.062 [−0.077, −0.047] | −0.068 [−0.082, −0.053] | −0.064 [−0.072, −0.053] |
| Platform recipe 9B (auto-9b) (descr.) | > 200 | −0.110 [−0.223, −0.031] | −0.061 [−0.121, −0.006] | −0.076 [−0.119, −0.024] | −0.059 [−0.104, −0.014] | −0.067 [−0.110, −0.024] | −0.075 [−0.113, −0.032] | −0.069 [−0.087, −0.034] |
| Platform recipe 9B (auto-9b-full) (descr.) | > 200 | −0.109 [−0.226, −0.030] | −0.060 [−0.108, −0.025] | −0.075 [−0.101, −0.049] | −0.061 [−0.079, −0.040] | −0.068 [−0.087, −0.048] | −0.074 [−0.091, −0.055] | −0.069 [−0.078, −0.056] |
| Small batch 4B (descr.) | > 200 | −0.100 [−0.202, −0.008] | −0.063 [−0.113, −0.014] | −0.067 [−0.105, −0.032] | −0.056 [−0.091, −0.023] | −0.065 [−0.099, −0.033] | −0.073 [−0.103, −0.039] | −0.067 [−0.083, −0.039] |
| Small batch 9B (descr.) | > 200 | −0.100 [−0.196, −0.011] | −0.050 [−0.104, −0.002] | −0.069 [−0.104, −0.027] | −0.055 [−0.090, −0.019] | −0.061 [−0.097, −0.028] | −0.069 [−0.101, −0.035] | −0.064 [−0.081, −0.035] |
| Gemma-3-4B (descr.) | > 200 | −0.064 [−0.177, +0.018] | −0.051 [−0.090, −0.007] | −0.056 [−0.091, −0.021] | −0.046 [−0.074, −0.019] | −0.056 [−0.083, −0.029] | −0.064 [−0.089, −0.037] | −0.059 [−0.075, −0.034] |
| Stronger recipe 9B (descr.) | 20 | −0.100 [−0.216, −0.008] | −0.002 [−0.070, +0.069] | −0.007 [−0.063, +0.050] | +0.017 [−0.040, +0.075] | +0.011 [−0.045, +0.069] | +0.007 [−0.044, +0.067] | +0.012 [−0.021, +0.063] |
| gpt-oss-20B (descr.) | > 200 | −0.012 [−0.126, +0.082] | −0.020 [−0.057, +0.026] | −0.025 [−0.047, +0.005] | −0.016 [−0.034, +0.003] | −0.025 [−0.043, −0.006] | −0.032 [−0.048, −0.013] | −0.026 [−0.040, +0.003] |

### 5.5 Controls and technical gates

**Table 15.** Negative control, leakage control and technical gates.

| Control | Criterion | Result | Detail |
|---|---|---|---|
| Negative-control target (v3.4 §4.3) | (a) ≥ 78/100 90% CIs cover 0; (a′) same for C̄; (b) mean C̃ within ±0.25·C̄(P4) | passed by every X ((a), (a′), (b)) | 45 X: (a) 45, (a′) 45, (b) 45 pass; max \|mean C̃\| 0.0042; bound ±0.0183/0.0195/0.0213; not applicable (C ≡ 0): 2; the original single-seed v3 criterion fails for 20 X (descriptive) |
| Leakage into training (v3.4 §5) | 99% CI of mean C̃ over 100 training-target permutations contains 0 | passed by every mandatory X | mandatory 11/11 pass; descriptive 5/5; max \|99% bound\| 0.0054 |
| Technical gate, scored X (v3 §5) | ≥ 95% valid; signal SD > 0.05 | 27/27 pass | min valid share 1.000; min signal SD 0.107 |
| Technical gate, R5 / R5-icl on training answers (v3.7) | as above, before test data | 8/8 with a cache pass | no training cache: base:glm-5.3-flash, base:qwen3.8-27b, base:gemma-4-26b-a4b-it |
| Placebo gates of H3 (v3.4 §2.3) | ridge α = 100 and α = 1,000 not rejected by S1p | passed | ridge α = 100 −0.0069 [−0.0298, +0.0160], p = 0.723; ridge α = 1,000 +0.0064 [−0.0168, +0.0296], p = 0.294 |
| Duplicates, S-dup(a/b) (v3.1) | result unchanged under both exclusions | 13/15 robust | not robust: H2b, H10a |
| Self-checks of the code | all pass | 14/14 | — |

### 5.6 IPIP-4 against IPIP-5

Table 16 sets the key X of Section 4 (`adapter-identity-confirm5-ipip4-dryrun-v319.json`) against IPIP-5. A direction counts as reproduced when the interval class (worse than P4, better than P4, or interval covering zero) is the same on both samples (generator rule R7).

**Table 16.** Key X on the IPIP-4 test block and on IPIP-5: Δ to P4 and to P4-CV on the same people [95% CI]; Δ > 0 means worse than the reference.

| X | n (IPIP-4) | Δ to P4, IPIP-4 | Δ to P4-CV, IPIP-4 | n (IPIP-5) | Δ to P4, IPIP-5 | Δ to P4-CV, IPIP-5 | Reproduced |
|---|---|---|---|---|---|---|---|
| P4-CV | 1,600 | −0.0040 [−0.0061, −0.0018] | 0 (reference) | 1,600 | −0.0045 [−0.0066, −0.0024] | 0 (reference) | yes (better on both) |
| T5-9B real | 1,600 | +0.0215 [+0.0119, +0.0311] | +0.0254 [+0.0172, +0.0335] | 1,600 | +0.0177 [+0.0076, +0.0276] | +0.0222 [+0.0135, +0.0308] | yes (worse on both) |
| T5-27B real | 800 | +0.0057 [−0.0076, +0.0188] | +0.0098 [−0.0017, +0.0210] | 800 | +0.0098 [−0.0035, +0.0231] | +0.0159 [+0.0041, +0.0272] | yes (both cover 0) |
| Platform recipe 9B (auto-9b-full) | 1,600 | +0.0092 [+0.0002, +0.0180] | +0.0131 [+0.0043, +0.0219] | 1,600 | +0.0131 [+0.0039, +0.0223] | +0.0176 [+0.0086, +0.0263] | yes (worse on both) |
| R5 Qwen3.5-397B | — | not tested (deadline): no complete common block for all models; complete prefixes Qwen3.5-397B 200, DeepSeek-V4-Flash 200, GLM-5.2 200, Gemma-4-31B-it 200 | — | 1,600 | +0.2758 [+0.2450, +0.3066] | +0.2803 [+0.2505, +0.3100] | — |
| R5 DeepSeek-V4-Flash | — | not tested (deadline): no complete common block for all models; complete prefixes Qwen3.5-397B 200, DeepSeek-V4-Flash 200, GLM-5.2 200, Gemma-4-31B-it 200 | — | 1,600 | +0.2922 [+0.2696, +0.3151] | +0.2967 [+0.2753, +0.3186] | — |
| R5 GLM-5.2 | — | not tested (deadline): no complete common block for all models; complete prefixes Qwen3.5-397B 200, DeepSeek-V4-Flash 200, GLM-5.2 200, Gemma-4-31B-it 200 | — | 1,600 | +0.1622 [+0.1427, +0.1816] | +0.1667 [+0.1486, +0.1848] | — |
| R5 Gemma-4-31B-it | — | not tested (deadline): no complete common block for all models; complete prefixes Qwen3.5-397B 200, DeepSeek-V4-Flash 200, GLM-5.2 200, Gemma-4-31B-it 200 | — | 1,600 | +0.3004 [+0.2795, +0.3214] | +0.3049 [+0.2849, +0.3250] | — |
| R5-icl Qwen3.5-397B | — | not tested (no data (cache/array missing)) | — | 800 | +0.2782 [+0.2393, +0.3176] | +0.2843 [+0.2466, +0.3220] | — |
| R5-icl DeepSeek-V4-Flash | — | not tested (no data (cache/array missing)) | — | 800 | +0.2853 [+0.2524, +0.3192] | +0.2914 [+0.2600, +0.3235] | — |
| R5-icl GLM-5.2 | — | not tested (no data (cache/array missing)) | — | 800 | +0.2755 [+0.2344, +0.3164] | +0.2816 [+0.2421, +0.3208] | — |
| R5-icl Gemma-4-31B-it | — | not tested (no data (cache/array missing)) | — | 800 | +0.1717 [+0.1455, +0.1984] | +0.1777 [+0.1535, +0.2027] | — |
| P8 MICE | 1,600 | +0.0295 [+0.0164, +0.0427] | +0.0334 [+0.0221, +0.0449] | 1,600 | +0.0323 [+0.0198, +0.0448] | +0.0368 [+0.0258, +0.0477] | yes (worse on both) |

### 5.7 Item-text relabelling on IPIP-5

Following v3.20 (rule 7), we repeat the relabelling control of Section 4.2 on IPIP-5, with the same script and the same reading rule; the result is descriptive. It covers the first 400 test people. On these 400 people, the real 2B reader reached C̃̄ = 0.040 [0.019, 0.062], the relabelled reader 0.023 [0.006, 0.040] and the permuted-history twin 0.003 [−0.003, 0.009]. The ratio is R = C̃̄(relabel)/C̃̄(real) = 0.560 [0.219, 0.902]. The reading rule gives "not distinguished", as on IPIP-4, where R was 0.545 [0.337, 0.779]. Our forecast, R ≈ 0.8–1.0, failed again.

The two samples tell the same story. With every item text pointing to the wrong item, the reader still learns about half of its pairing from the cohort. Matching texts roughly double it. The interval on IPIP-5 is wider, because it rests on 400 people and a smaller pairing of the real reader. One difference appears. On IPIP-4 the relabelled reader was about as accurate as the real one (paired MSE difference +0.009 [−0.010, +0.029]). On IPIP-5 it was less accurate: +0.024 [+0.006, +0.041].

### 5.8 H17 on IPIP-5 (descriptive)

Behaviour of the hosted models enters H17 only here, because R5 was scored on full blocks only on IPIP-5. Table 17 adds these four points to the judged kernels of Section 4.5. The rule of Section 4.5 still applies: with four points, a permutation p cannot fall below 0.083, so no slope can be significant. The series also mixes four families, and sizes are total parameters of mixture-of-experts models.

**Table 17.** Hosted-model series for H17 (R5 by prompt on IPIP-5, 1,600 people; judged kernels from Section 4.5). C̃̄ and L with 95% intervals from the decomposition bootstrap. Kernel: mutual-kNN (k = 5, signed) of the judged kernel against K_ref.

| Model | Total parameters (B) | C̃̄ [95% CI] | C̃̄ / C̃̄(P4) | L [95% CI] | Judged kernel |
|---|---|---|---|---|---|
| Gemma-4-31B-it | 31.27 | 0.0144 [0.0045, 0.0245] | 0.169 | 0.218 [0.202, 0.234] | 0.784 |
| DeepSeek-V4-Flash | 290.94 | 0.0041 [−0.0138, 0.0225] | 0.048 | 0.198 [0.183, 0.212] | 0.788 |
| Qwen3.5-397B | 403.40 | 0.0078 [−0.0084, 0.0243] | 0.092 | 0.144 [0.121, 0.167] | 0.784 |
| GLM-5.2 | 753.33 | 0.0088 [−0.0065, 0.0240] | 0.103 | 0.071 [0.061, 0.081] | 0.788 |
| Spearman ρ with log size (permutation p) | | −0.2 (0.917) | | −1.0 (0.083) | 0.45 (0.667) |

Level error falls monotonically with size, from 0.218 for Gemma-4-31B to 0.071 for GLM-5.2. Its rank correlation with size is −1.0, the strongest a four-point series can show, with p = 0.083. Pairing does not follow. C̃̄ stays between 0.004 and 0.014, with no order by size (ρ = −0.2), and the judged kernels are flat (ρ = 0.45 [−0.80, 0.95]). In this series, larger hosted models place the item means better, but they do not pair answers with items any better. Under the rule of Section 4.5 neither measure is significant, which formally is outcome (iii). The pattern is a description of four models, not evidence for or against either position.

### 5.9 An independent test of a finding from IPIP-5 (v3.21)

**Why a further test.** The hybrid test of Table 14 was designed for small cohorts: it compares hybrids at N ≤ 20 and selects the candidate by training MSE. On IPIP-5 it ended with insufficient precision, and its selected candidate, R5-icl Gemma-4-31B, was worse than the envelope at N = 20 (Table 14). One other row of Table 14 stood out. The prompted model R5 Gemma-4-31B, recalibrated on 50 to 200 people, had a lower MSE than the cohort envelope at the same N: Δ50 = −0.015 [−0.025, −0.004], Δ100 = −0.023 [−0.032, −0.013] and Δ200 = −0.018 [−0.026, −0.006]. This row was picked out of a descriptive table of IPIP-5 results, among nine candidate hybrids and seven values of N. On IPIP-5 it is therefore a selected finding, not a test.

**Design.** The v3.21 test uses reserve rows of IPIP-5, 4,317 people that no earlier analysis had used (Section 3.1). It tests one hypothesis: the hybrid Gemma-4-31B-cal_N is more accurate than the cohort envelope min(P1_N, P4_N) at the same N on new people. Everything else was carried over unchanged. X is R5 Gemma-4-31B-it in its base prompt, with the same conditions (real, permuted and no history) and call parameters as on IPIP-5. The hybrid follows the v3.14 recipe: Gemma's predictions are recalibrated on N training people of IPIP-4 (the 400 used in the IPIP-5 run), with the slope shrunk as b̂ = 1 + (b − 1)·N/(N + 20), over 200 subsamples. The envelope is the cohort curve of Section 3.5, and Δ_N and its 95% interval are computed as in Table 14 (median over subsamples; bootstrap over people × subsamples). The primary test is a single one, at N = 100, without Holm correction. The hypothesis holds if the upper bound of the interval for Δ100 is below zero, fails if the lower bound is above zero, and otherwise ends with insufficient precision. Δ50, Δ200, the accuracy of Gemma alone against P4 and P4-CV, and its pairing C̃̄ are descriptive. Our forecast was Δ100 < 0, but smaller in magnitude than on IPIP-5, since a row selected for its extreme value should regress towards the mean. A technical gate of at least 95% valid responses was set; below it, the test would read "not tested".

**Data.** The test uses the first 800 reserve rows in the fixed order (positions 1,600–2,399 of the IPIP-5 list). The prompts use 40 history answers per person. By index hashes, the 800 people overlap neither the IPIP-5 test people nor the IPIP-1 to IPIP-4 pool. The analysis script was checked on IPIP-5, where it reproduced the values of Table 14 exactly (largest absolute difference 0). Collection took 8,800 calls; all 800 people received complete predictions, and 100% of responses were valid.

**Table 18.** The hybrid test on the IPIP-5 reserve (800 people; v3.21). Δ_N = median over 200 subsamples of MSE(Gemma-4-31B-cal_N) − MSE(envelope_N) [95% CI, people × subsamples]; Δ < 0 means the hybrid is more accurate than the cohort. MSE columns are medians over subsamples. The last column repeats the R5 Gemma-4-31B row of Table 14, from which the hypothesis was taken.

| N | Δ_N, reserve [95% CI] | MSE hybrid | MSE envelope | Δ_N, IPIP-5 (Table 14) |
|---|---|---|---|---|
| 2 | −0.0068 [−0.1157, +0.0947] | 2.0158 | 2.0226 | −0.010 [−0.118, +0.091] |
| 5 | +0.0386 [−0.0085, +0.0696] | 1.6871 | 1.6485 | +0.026 [−0.011, +0.065] |
| 10 | +0.0157 [−0.0090, +0.0491] | 1.5582 | 1.5425 | +0.026 [−0.002, +0.048] |
| 20 | +0.0110 [−0.0075, +0.0335] | 1.4784 | 1.4674 | +0.009 [−0.005, +0.025] |
| 50 | −0.0097 [−0.0250, +0.0054] | 1.4241 | 1.4339 | −0.015 [−0.025, −0.004] |
| **100 (primary)** | **−0.0186 [−0.0319, −0.0039]** | 1.4051 | 1.4237 | −0.023 [−0.032, −0.013] |
| 200 | −0.0200 [−0.0302, −0.0064] | 1.3953 | 1.4154 | −0.018 [−0.026, −0.006] |

**Result.** The hypothesis **holds**. At N = 100, the recalibrated Gemma is more accurate than the envelope by Δ100 = −0.0186 [−0.0319, −0.0039], and the whole interval lies below zero. The forecast held as well: the gain is smaller than the −0.023 seen on IPIP-5, but of the same sign and order. The descriptive values agree. At N = 200 the interval also lies below zero (Δ200 = −0.0200 [−0.0302, −0.0064]); at N = 50 it covers zero (−0.0097 [−0.0250, +0.0054]). With 20 or fewer people the hybrid is not better. Its point estimates at N = 5, 10 and 20 lie above zero (+0.039, +0.016 and +0.011), with intervals that cover zero, and at N = 2 the interval spans more than 0.2. The first N at which the envelope is no worse than the hybrid is N_x = 5, as on IPIP-5. Against this envelope, the hybrid is ahead from about 100 people on. Section 5.11 shows that this is a property of the envelope: a ridge with a tuned penalty is more accurate than the hybrid at the same sizes.

**Gemma alone on the reserve.** The reserve also repeats the comparison of this model alone with P4. Without a cohort, Gemma-4-31B has MSE 1.6155, against 1.3373 for P4, 1.3312 for P4-CV and 1.4117 for the item mean P1 of the 2,000-person cohort. It trails P4 by +0.2782 [+0.2473, +0.3099] and P4-CV by +0.2843 [+0.2546, +0.3150]; on IPIP-5 it trailed P4 by +0.3004 (Table 10). Its pairing is again above zero, C̃̄ = +0.0217 [+0.0057, +0.0381], against 0.0144 on IPIP-5 and 0.0785 for P4 on the reserve.

**Reading and limits.** The gain comes from recalibration, not from the model's forecasts as such. By itself, Gemma is far worse than ridge and even than the cohort's item mean. On IPIP-5, level made up 0.73 of its loss to P4 (Table 13), and level is what a recalibration on a cohort can repair. What remains after recalibration is a small pairing above zero. On 100 people, the recalibrated forecasts are about 0.02 more accurate in MSE than the better of the item mean and ridge fitted on independent cohort subsamples of the same size. The gain is modest in absolute terms. The hybrid on 100 people (1.4051) roughly matches the item mean of all 2,000 people (1.4117) and remains far from ridge on 2,000 (1.3373). Four limits apply, besides the decisive one in Section 5.11. First, this is one model with one prompt. Second, the model, the variant and the primary N were chosen after the IPIP-5 targets had been seen, and the IPIP-5 gain was the largest at N = 100. The reserve removes the chance element in the people, not the selection of the model and N. Third, the reserve comes from the same lottery over the same public archive as IPIP-5, so this is an independent sample, not an external replication. Fourth, a duplicate check found no exact matches under either duplicate rule between the 800 reserve people and IPIP-1 to IPIP-4 (S-dup(a) and S-dup(b): zero exclusions), so no duplicate-exclusion sensitivity was needed (`h16g-reserve-duplicates-posthoc.json`); the primary result is unchanged. The small-cohort test of Table 14 itself remains at insufficient precision.

### 5.10 External transport to 100NP, and the tuned-envelope check (v3.22)

**Why this test.** The reserve test still concerned one instrument and one archive. The v3.22 test transports the hybrid test to an external corpus: the same model, base prompt and primary N = 100, with no model or prompt search. The 100 Nuances of Personality corpus (100NP) had already been used in the earlier personal-LoRA study, so this is an external test on a corpus we had used before, not a test on unseen data [@henry2025nuances; @henry2021nuancesdata]. A sensitivity against a stronger comparator is part of the test.

**Data and access.** The 100NP loader excludes all 416 known HEXACO participants before splitting and verifies wave linkage through 2,496 shared ratings in each wave. Complete cases are 188 training and 245 test people. Inputs are T1 histories of 25 (E+A) and 15 (N+O) answers; targets are ten T2 Conscientiousness answers, linearly rescaled to 1–5. Thus both the instrument and the measurement occasion differ from IPIP-5. A source-data audit found no exact train–test duplicates of the full T1 answers or of either history (`h16g-100np-data-audit.json`). The person is again the unit of analysis and bootstrap; the two histories and ten items are averaged within person.

Gemma made 3,071 calls: 376 real-history calls on training people and 2,695 real, permuted and no-history calls on test people. All 188 training and 245 test people were complete, and **100% of calls were valid**. No fallback prediction was used. Calibration and cohort models use independent random subsamples of the same N, as on the reserve; equal N does not mean identical people.

**Table 19.** External hybrid test on 100NP (245 test people; v3.22). The original comparison is Gemma-cal_N against min(P1_N, P4_N), with 200 independent calibration and cohort subsamples. Δ_N is the difference of median MSE over subsamples [95% people × subsamples bootstrap]. S-wide is the stronger-comparator sensitivity at N = 100: the cohort envelope also contains P2, P3 and P4-CV, with P4-CV's penalty selected by five-fold CV inside each cohort subsample.

| Comparison | N | Δ_N [95% CI] | MSE hybrid | MSE cohort envelope |
|---|---:|---:|---:|---:|
| Original P1/P4 envelope | 2 | −0.0498 [−0.1308, +0.0236] | 1.3564 | 1.4062 |
| Original P1/P4 envelope | 5 | +0.0020 [−0.0431, +0.0507] | 1.1426 | 1.1407 |
| Original P1/P4 envelope | 10 | −0.0225 [−0.0573, +0.0182] | 1.0400 | 1.0625 |
| Original P1/P4 envelope | 20 | −0.0385 [−0.0702, −0.0037] | 0.9802 | 1.0187 |
| Original P1/P4 envelope | 50 | −0.0443 [−0.0632, −0.0150] | 0.9488 | 0.9931 |
| **Original P1/P4 envelope (primary)** | **100** | **−0.0338 [−0.0487, −0.0100]** | **0.9360** | **0.9698** |
| **S-wide: P1/P2/P3/P4/P4-CV** | **100** | **+0.0147 [−0.0003, +0.0309]** | **0.9360** | **0.9213** |

**Primary result and its qualifier.** The hybrid test on 100NP **holds against the original P1/P4 envelope**: Δ100 = −0.0338 [−0.0487, −0.0100]. The original-envelope intervals are also below zero at N = 20 and 50; those at N = 2, 5 and 10 cover zero. This is not the same small-N pattern as on IPIP-5, and the grid is descriptive apart from N = 100.

The stronger-comparator check changes the interpretation. Against S-wide at N = 100, the point estimate reverses: **Δ = +0.0147 [−0.0003, +0.0309]**, so a hybrid gain is not established. The accompanying mean-over-subsamples statistic is +0.0158 [+0.0005, +0.0315]. Most within-subsample P4-CV choices are α = 100 or 300 (398 of 400 history fits), but the wide envelope is not just a ridge penalty change: it also contains P2 and P3. The primary result therefore stands, with a boundary: **the positive finding transports to another instrument against the original weak envelope, but not against the tuned and wider set of classical rivals.** It does not support a general claim that the language-model prior improves on the best of those rivals.

![Figure 4](../figures/h16g-cohort-envelope.png)

**Figure 4.** Calibrated Gemma against cohort envelopes. Blue circles: IPIP-5 reserve; orange squares: external 100NP; both use the original P1/P4 envelope. Filled diamonds use the tuned, wider envelope, which adds P2, P3 and within-subsample tuned P4-CV: green for 100NP at N = 100 (v3.22), dark blue for the reserve at N = 50, 100 and 200 (v3.23; Section 5.11). Points are median ΔMSE over 200 subsamples; bars are 95% people × subsamples intervals. Negative values favour calibrated Gemma. The figure is drawn directly from `h16g-reserve.json`, `h16g-100np.json` and `h16g-wide-ipip.json` by `figures/make_h16g_figure.py`.

Gemma's uncalibrated accuracy tells the same cautionary story as on IPIP-5. Its MSE is 1.2051, against 0.9825 for the item mean and 0.9253 for P4 fitted on all 188 training people; it trails full-cohort P4 by +0.2798 [+0.2345, +0.3273]. Recalibration repairs much of that loss, but the N = 100 hybrid at 0.9360 does not beat the N = 100 wide envelope at 0.9213. One model, one prompt and 245 test people limit precision and generality. The earlier use of 100NP and the independent, size-matched rather than identical-person subsamples remain explicit limitations. No further model, target or threshold was tried after seeing the result.

### 5.11 The tuned envelope on the IPIP-5 samples (v3.23)

The 100NP result raised a question that Section 5.9 had not asked: does the gain on the reserve survive a tuned cohort model? The v3.23 sensitivity reuses the reserve and IPIP-5 data and was prompted by the 100NP reversal. Predictions, calibration, subsamples and bootstrap are those of Section 5.9; only the cohort envelope changes, from min(P1, P4) to min(P1, P2, P3, P4, P4-CV), with the ridge penalty chosen by five-fold CV inside each subsample. No model was called.

**Table 20.** Recalibrated Gemma-4-31B against the original and the tuned, wider cohort envelope (v3.23). Δ_N as in Table 18; Δ > 0 means the cohort is more accurate. Intervals for the original envelope restart the bootstrap stream at each N and can differ from Table 18 in the fourth decimal. MSE columns are medians over 200 subsamples.

| Sample | N | Δ_N, original envelope [95% CI] | Δ_N, tuned envelope [95% CI] | MSE hybrid | MSE P4 (α = 30) | MSE P4-CV |
|---|---:|---:|---:|---:|---:|---:|
| IPIP-5 reserve (800) | 50 | −0.0097 [−0.0244, +0.0054] | +0.0073 [−0.0021, +0.0187] | 1.4241 | 1.5110 | 1.4192 |
| IPIP-5 reserve (800) | **100** | −0.0186 [−0.0319, −0.0043] | **+0.0126 [+0.0032, +0.0226]** | 1.4051 | 1.4683 | 1.3925 |
| IPIP-5 reserve (800) | 200 | −0.0200 [−0.0298, −0.0064] | +0.0250 [+0.0147, +0.0350] | 1.3953 | 1.4234 | 1.3703 |
| IPIP-5 (1,600; finding selected here) | 50 | −0.0155 [−0.0252, −0.0046] | +0.0072 [+0.0003, +0.0147] | 1.3873 | 1.4701 | 1.3822 |
| IPIP-5 (1,600; finding selected here) | 100 | −0.0225 [−0.0320, −0.0129] | +0.0146 [+0.0072, +0.0209] | 1.3693 | 1.4276 | 1.3547 |
| IPIP-5 (1,600; finding selected here) | 200 | −0.0184 [−0.0262, −0.0064] | +0.0274 [+0.0209, +0.0364] | 1.3588 | 1.3772 | 1.3314 |

**The gain reverses.** On the reserve at N = 100, the tuned envelope is more accurate than the hybrid by +0.0126 [+0.0032, +0.0226]. By the reading rule of v3.23, the tuned cohort beats the hybrid. The same holds at N = 200 on the reserve and at all three sizes on IPIP-5; at N = 50 on the reserve the interval covers zero. The tuned ridge alone is enough: at N = 100 its Δ is +0.0126 [+0.0029, +0.0226] on the reserve. The reason is visible in the last two columns. With 100 people and 20 predictors, the fixed penalty α = 30 under-regularises, so P4 (1.4683) is worse than the item mean (1.4237), and the original envelope is close to the item mean. Tuning the penalty brings ridge to 1.3925, below the hybrid's 1.4051.

The result of Section 5.9 stands as stated, because its rule named the original envelope, but its substantive reading does not survive. **At none of the sizes where we could compare them, 50 people and up, does the language-model prior beat a tuned cohort model**: the point estimates favour the tuned cohort on both IPIP-5 samples at N = 50, 100 and 200 and on 100NP at N = 100. The fixed α = 30 was harmless at N = 2,000, where tuning gains only about 0.005 in MSE; it mattered at small N. Below 21 people the envelope is the item mean alone, and there the samples disagree: the hybrid was not better on IPIP-5 or its reserve, but it was at N = 20 on 100NP (Table 19). No tuned rival was fitted at those sizes. The weak penalty also means that N\* values on the original envelope are upper bounds in this range (Table 12 gives the wide-envelope values).

**A recheck, and Gemma as an extra predictor.** We repeated the reserve comparison with separate code for the ridge, its cross-validation and the calibration, and with every model fitted on the same N people, drawn from the 400 training people with Gemma forecasts. These intervals resample people only. The hybrid was again worse than the tuned ridge: +0.018 [+0.009, +0.026] at N = 100 and +0.027 [+0.017, +0.037] at N = 200. We also gave the tuned ridge Gemma's ten forecasts as additional predictors. A first script showed a small gain at N = 50 (−0.0039), but it used different cross-validation folds for the two ridges and an interval that ignored the variation between draws. With equal folds and both sources of variation, the differences are −0.0001 [−0.0037, +0.0042] at N = 50, −0.0014 [−0.0043, +0.0015] at 100 and −0.0001 [−0.0030, +0.0027] at 200. On these people, Gemma's forecasts add nothing that we can detect. Section 5.12 tests this on new people.

### 5.12 Telling the model the averages, on 800 new people (v3.25)

Prompted models lose largely by level: they misjudge the average answer to an item (Table 13). A practitioner with a cohort has an obvious remedy, which is to write the averages into the prompt. The v3.25 test tries it on 800 further reserve people of IPIP-5 (reserve rows 800–1599). The *means prompt* is the R5 prompt with one sentence added and, after each history and target statement, its average rating among the 2,000 cohort members to two decimals. There was one wording, not tuned. All 11,200 calls returned a valid answer, one of them after two retries.

We test three claims. First, the means prompt is more accurate than P1, that is, than repeating the averages it was shown (Holm over four models). Second, we compare the means prompt with P4-CV on the same 2,000 people. Third, at N = 50, adding Gemma's ten forecasts (original prompt) as predictors improves a tuned ridge. We forecast that the first claim would hold for at least two models, that ridge would be ahead of all four, and that the third would end close to zero with insufficient precision.

**Table 21.** Means prompt on 800 new people (v3.25). P1 has MSE 1.4062, P4 1.3034 and P4-CV 1.3005. Differences above zero mean that the model is less accurate. L and D split the difference to P1 into level and deviations (Section 3.5); this split is descriptive, and its script was written after the main analysis.

| Model | MSE | Minus P1 [95% CI] | Better than P1 | Minus P4-CV [95% CI] | Against P4-CV | L | D |
|---|---:|---:|---|---:|---|---:|---:|
| Qwen3.5-397B | 1.5595 | +0.1533 [+0.1241, +0.1832] | no | +0.2590 [+0.2211, +0.2979] | ridge ahead | +0.1251 [+0.0981, +0.1527] | +0.0282 [+0.0172, +0.0388] |
| DeepSeek-V4-Flash | 1.4885 | +0.0822 [+0.0666, +0.0978] | no | +0.1880 [+0.1603, +0.2162] | ridge ahead | +0.0691 [+0.0557, +0.0827] | +0.0132 [+0.0061, +0.0204] |
| GLM-5.2 | 1.5058 | +0.0996 [+0.0719, +0.1288] | no | +0.2053 [+0.1711, +0.2416] | ridge ahead | +0.0603 [+0.0393, +0.0820] | +0.0393 [+0.0223, +0.0566] |
| Gemma-4-31B | 1.5456 | +0.1393 [+0.1114, +0.1661] | no | +0.2451 [+0.2180, +0.2723] | ridge ahead | +0.1613 [+0.1410, +0.1814] | −0.0220 [−0.0406, −0.0047] |

**A model that is told the averages does worse than the averages.** None of the four models beats P1, and our forecast was wrong. Each is less accurate than P1 by 0.08 to 0.15, and ridge is ahead of all four by 0.19 to 0.26. The averages do help. For Gemma-4-31B, the one model that also received the original prompt on these people, they change MSE by −0.0734 [−0.0890, −0.0582], from 1.6190 to 1.5456. But the models do not stay near the numbers in front of them. On the 400 training people, whose averages should be close to those of the cohort, the mean forecast for an item lies 0.20 to 0.31 scale points from the printed average (mean absolute shift over the ten items), and for Gemma's worst item 0.86. Level is therefore still the larger part of the loss to P1 for every model. Correcting it afterwards with the cohort means leaves three models behind P1 (D > 0). Only Gemma then passes it, by −0.0220 [−0.0406, −0.0047], and it still trails P4-CV by +0.0838 [+0.0633, +0.1042].

**Table 22.** A tuned ridge with a model's ten forecasts as extra predictors, minus the same ridge without them (v3.25). The N people are drawn from the 400 training people with forecasts (200 draws; one at N = 400); both ridges use the same people and folds. Intervals resample people and draws. Only the first cell is a primary test.

| Extra predictors | N = 50 | N = 100 | N = 200 | N = 400 |
|---|---:|---:|---:|---:|
| *MSE of the ridge alone* | 1.4094 | 1.3811 | 1.3521 | 1.3324 |
| Gemma-4-31B, original prompt (primary at N = 50) | +0.0052 [+0.0002, +0.0134] | +0.0036 [+0.0006, +0.0070] | +0.0051 [+0.0020, +0.0085] | +0.0026 [−0.0004, +0.0054] |
| Qwen3.5-397B, means prompt | +0.0103 [+0.0072, +0.0136] | +0.0101 [+0.0066, +0.0138] | +0.0135 [+0.0091, +0.0182] | +0.0155 [+0.0098, +0.0215] |
| DeepSeek-V4-Flash, means prompt | +0.0068 [+0.0042, +0.0094] | +0.0069 [+0.0041, +0.0098] | +0.0072 [+0.0040, +0.0104] | +0.0053 [+0.0017, +0.0090] |
| GLM-5.2, means prompt | +0.0100 [+0.0070, +0.0134] | +0.0097 [+0.0063, +0.0133] | +0.0117 [+0.0078, +0.0158] | +0.0113 [+0.0070, +0.0159] |
| Gemma-4-31B, means prompt | +0.0042 [+0.0008, +0.0084] | +0.0055 [+0.0020, +0.0095] | +0.0055 [+0.0027, +0.0086] | +0.0052 [+0.0006, +0.0095] |

**Gemma's forecasts do not help a small cohort.** At N = 50 the ridge with Gemma's forecasts is slightly less accurate, by +0.0052 [+0.0002, +0.0134]. The harm is small and its lower bound is close to zero, so the safe reading is that there is no gain. The small gain of our first script (Section 5.11) did not reappear. None of the other 19 cells shows a gain either; in 18 of them the interval lies above zero.

**Scoring the whole distribution.** The models return a probability for each of the five answers, and the primary metric scores only the mean of that distribution, which might favour the ridge. We therefore scored the full distributions on the same 800 people with the ranked probability score (RPS) and the log score, against two cohort distributions fitted on the 2,000 cohort members: the item marginals (D1) and a per-item multinomial logistic regression on the 20 history answers with its penalty chosen by cohort cross-validation (D4). D4 has RPS 0.622 and D1 0.653. The four models under the means prompt reach 0.679–0.698, and Gemma under the original prompt 0.720. Every model is worse than D4 by +0.057 to +0.099 and worse than D1 by +0.026 to +0.068, all intervals above zero. The log score gives the same order. The conclusion does not depend on scoring the mean (file `reserve2-proper-scores.json`).

The result covers one wording, without reasoning, at temperature 0. It does not exclude that another way of presenting the averages, or a model fine-tuned to use them, would do better. The people come from the same public archive as IPIP-5, so this is a new sample and not a new population.

### 5.13 Anchoring the averages, without and with reasoning (v3.26)

Section 5.12 left one question open: would the models use the averages if told plainly to start from them, or if allowed to reason first? The v3.26 test, designed after the v3.25 result, tried a sharper wording on reserve rows 1600–2399. The prompt said that the printed average is the best forecast for someone one knows nothing about, and that the model should move away from it only as far as the person's ratings justify. Arm A used the four models without reasoning on 800 people (test: model minus P1 < 0, Holm over four). Arm R gave the same prompt to Qwen3.5-397B, GLM-5.2 and Gemma-4-31B with reasoning (effort "low", up to 24,000 tokens) on the first 400 of these people (same test, Holm over three). DeepSeek-V4-Flash was excluded from arm R because in the pilot its reasoning ran into the token limit. All arms passed the gate; GLM-5.2 with reasoning returned 31 invalid answers of 800, all after three generations that hit the token limit.

**Table 23.** Anchored means prompt, without reasoning (A, 800 people; P1 1.4439, P4-CV 1.3545) and with reasoning (R, first 400 of them; P1 1.4225, P4-CV 1.3459). Differences above zero mean that the model is less accurate. Shift: mean absolute distance between the model's mean forecast for an item and the printed average.

| Arm | Model | MSE | Minus P1 [95% CI] | Minus P4-CV [95% CI] | Shift |
|---|---|---:|---:|---:|---:|
| A | GLM-5.2 | 1.4606 | +0.0167 [+0.0074, +0.0259] | +0.1060 [+0.0828, +0.1303] | 0.104 |
| A | DeepSeek-V4-Flash | 1.4828 | +0.0389 [+0.0269, +0.0511] | +0.1282 [+0.1029, +0.1537] | 0.149 |
| A | Qwen3.5-397B | 1.4981 | +0.0542 [+0.0375, +0.0706] | +0.1436 [+0.1181, +0.1691] | 0.211 |
| A | Gemma-4-31B | 1.5627 | +0.1188 [+0.1000, +0.1369] | +0.2082 [+0.1814, +0.2352] | 0.275 |
| R | Qwen3.5-397B | 1.4065 | −0.0160 [−0.0374, +0.0045] | +0.0606 [+0.0329, +0.0888] | 0.021 |
| R | Gemma-4-31B | 1.4276 | +0.0051 [−0.0023, +0.0133] | +0.0817 [+0.0499, +0.1131] | 0.022 |
| R | GLM-5.2 | 1.4290 | +0.0065 [−0.0121, +0.0257] | +0.0831 [+0.0509, +0.1144] | 0.013 |

**Without reasoning, the models still miss the averages.** No model passes: even when told that the printed average is the best forecast, each was less accurate than that average, by +0.017 to +0.119. Their mean forecasts still lay 0.10 to 0.28 scale points from the printed numbers.

**With reasoning, the models copy the averages.** The test ended with insufficient precision for all three models. Their mean forecasts sit within 0.013 to 0.022 of the printed averages, so their level error is almost gone. Reasoning improved Qwen (−0.0545 [−0.0818, −0.0279] against arm A on the same people) and Gemma (−0.1051 [−0.1287, −0.0816]), but not GLM (+0.0004). What remains is close to the item mean itself: no model is distinguishable from P1, and each is behind the tuned ridge by +0.061 to +0.083. Once the level is right, the models add nothing measurable about the person. Our forecasts were that arm A would beat P1 for at most two models (it did for none), that arm R would beat it for at least one (it did not), and that the ridge would be ahead everywhere (it was).

### 5.14 Other target traits, on 800 new people (v3.28)

Every test above predicts the same ten Conscientiousness items, and Conscientiousness has the smallest person signal in our setting. The v3.28 test asks the main question once more, on reserve rows 2400–3199, for two other traits. *AGR*: the ten Extraversion and ten Conscientiousness answers predict the ten Agreeableness items. *EST*: the ten Conscientiousness and ten Openness answers predict the ten Emotional-stability items. Neither history contains either target trait, so no target answer entered a prompt. The four hosted models used the original prompt (Section 3.4) without reasoning; all 6,400 answers were valid. The primary test is whether each model is less accurate than P4-CV, with Holm over the eight cells; a second comparison is with the item means P1.

**Table 24.** Other target traits on 800 new people (v3.28). Differences above zero mean that the model is less accurate. Intervals: 10,000 person bootstraps.

| Task | Model | MSE | Minus P4-CV [95% CI] | Minus P1 [95% CI] |
|---|---|---:|---:|---:|
| AGR (P1 1.3005, P4-CV 1.1575) | Qwen3.5-397B | 1.4509 | +0.2935 [+0.2570, +0.3311] | +0.1505 [+0.1186, +0.1830] |
| | DeepSeek-V4-Flash | 1.5007 | +0.3432 [+0.2912, +0.3949] | +0.2002 [+0.1496, +0.2506] |
| | GLM-5.2 | 1.4621 | +0.3046 [+0.2648, +0.3451] | +0.1616 [+0.1179, +0.2050] |
| | Gemma-4-31B | 1.6052 | +0.4477 [+0.3921, +0.5026] | +0.3047 [+0.2394, +0.3711] |
| EST (P1 1.5836, P4-CV 1.3921) | Qwen3.5-397B | 1.7022 | +0.3101 [+0.2633, +0.3578] | +0.1187 [+0.0922, +0.1454] |
| | DeepSeek-V4-Flash | 1.6976 | +0.3054 [+0.2625, +0.3490] | +0.1140 [+0.0952, +0.1325] |
| | GLM-5.2 | 1.7739 | +0.3818 [+0.3227, +0.4409] | +0.1903 [+0.1398, +0.2410] |
| | Gemma-4-31B | 1.6962 | +0.3040 [+0.2560, +0.3520] | +0.1126 [+0.0636, +0.1611] |

**The result transfers.** It holds in all eight cells: the ridge is ahead by +0.29 to +0.45. Every model is also behind the item means, by +0.11 to +0.30. The person signal is larger here than for Conscientiousness: P4-CV improves on P1 by 0.143 [0.112, 0.174] for AGR and 0.191 [0.148, 0.235] for EST, against about 0.09 for C. The models do not capture it. Their squared item bias (0.10–0.33) alone is comparable to the whole gap between P1 and P4-CV. Our forecasts (ridge ahead in all eight cells, models behind P1 in at least five) were correct. The two tasks use one history each and one prompt; they extend the result across traits within the same archive, not across instruments.

### 5.15 The published Twin-2K-500 digital twins (v3.30, re-analysis)

All tests above use one questionnaire and open-weight models. The v3.30 re-analysis asks whether the main finding transfers to the most widely used public benchmark of LLM digital twins. Twin-2K-500 [@toubia2025twin] surveyed 2,058 people in four waves. Wave 4 repeated heuristics-and-biases experiments and a pricing study from waves 1–3. The authors released the wave-4 answers of twins built from each person's wave 1–3 answers in 13 specifications: GPT-4.1 and GPT-4.1-mini with text, JSON or summarised personas, with and without "predicted output", reasoning, default temperature or repeated questions; Gemini-2.5-Flash with a text persona; a twin from demographics only; and a GPT-4.1-mini fine-tuned on 500 people. The paper compares the twins with random guessing (59%) and human test–retest (82%) and reports 72% for the twins. It does not compare them with the population mean or with a regression on the persona.

Targets are the wave-4 human answers on the 78 formatted columns (54 questions) that are numeric and at least half complete in every file. Each column is scaled to [0, 1] with the range of the wave 1–3 answers. The rivals never use a person's own wave-4 answer and are cross-fitted over five folds of people. M4 is the wave-4 column mean of the other folds. M13 is the wave 1–3 column mean. R0 is the person's own wave 1–3 answer. RS is a + b · own wave 1–3 answer, fitted per column on the other folds (regression toward the mean). RR is a ridge per column on all 78 wave 1–3 columns, with the penalty chosen by inner CV. The main comparison uses the 500 people present in all 13 specifications; a robustness check scores each specification on all of its own people. Our accuracy for the text-persona GPT-4.1-mini twin, 0.710 (0.712 on all 2,056 of its people), is close to the published 0.717.

**Table 25.** Twin-2K-500 twins against cohort rivals (500 people; error differences, twin minus rival; above zero means the twin is less accurate). Rivals: M4 accuracy 0.635, MSE 0.168; M13 0.636, 0.167; RS 0.779, 0.096; RR 0.751, 0.108; R0 0.844, 0.117. Last column: people of that specification in the robustness check.

| Specification | Accuracy | MSE | Minus M4, abs. | Minus M4, sq. | Minus RS, abs. | Minus RS, sq. | Minus RR, sq. | N (all) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| JSON Persona - GPT4.1 | 0.742 | 0.203 | -0.108 [-0.114, -0.102] | +0.035 [+0.029, +0.041] | +0.037 [+0.031, +0.043] | +0.107 [+0.101, +0.112] | +0.095 [+0.089, +0.101] | 2056 |
| JSON Persona (Predicted Output) - GPT4.1 | 0.740 | 0.204 | -0.106 [-0.111, -0.100] | +0.036 [+0.031, +0.042] | +0.039 [+0.034, +0.044] | +0.108 [+0.103, +0.113] | +0.096 [+0.091, +0.101] | 2048 |
| JSON Persona - GPT4.1-mini | 0.713 | 0.231 | -0.078 [-0.084, -0.072] | +0.063 [+0.057, +0.070] | +0.066 [+0.060, +0.073] | +0.135 [+0.128, +0.142] | +0.123 [+0.117, +0.130] | 999 |
| Text Persona - GPT4.1-mini | 0.710 | 0.232 | -0.076 [-0.081, -0.070] | +0.065 [+0.059, +0.070] | +0.069 [+0.063, +0.074] | +0.136 [+0.131, +0.142] | +0.124 [+0.119, +0.130] | 2056 |
| Text Persona - Gemini-Flash2.5 | 0.712 | 0.233 | -0.077 [-0.083, -0.071] | +0.065 [+0.059, +0.071] | +0.067 [+0.061, +0.074] | +0.137 [+0.131, +0.143] | +0.125 [+0.119, +0.131] | 2056 |
| Text Persona (Repeating Questions) - GPT4.1-mini | 0.708 | 0.234 | -0.074 [-0.079, -0.068] | +0.067 [+0.061, +0.072] | +0.071 [+0.065, +0.077] | +0.138 [+0.133, +0.144] | +0.126 [+0.121, +0.132] | 2056 |
| Text Persona (Default Temperature) - GPT4.1-mini | 0.704 | 0.238 | -0.070 [-0.075, -0.064] | +0.070 [+0.065, +0.075] | +0.075 [+0.069, +0.080] | +0.142 [+0.136, +0.147] | +0.130 [+0.124, +0.135] | 2056 |
| Text Persona (Reasoning) - GPT4.1-mini | 0.701 | 0.241 | -0.066 [-0.072, -0.060] | +0.074 [+0.068, +0.080] | +0.078 [+0.072, +0.085] | +0.145 [+0.139, +0.152] | +0.134 [+0.128, +0.140] | 2056 |
| JSON Persona (Predicted Output) - GPT4.1-mini | 0.687 | 0.251 | -0.053 [-0.059, -0.046] | +0.083 [+0.076, +0.090] | +0.092 [+0.085, +0.099] | +0.155 [+0.147, +0.162] | +0.143 [+0.136, +0.150] | 2056 |
| Persona Summary - GPT4.1-mini | 0.679 | 0.261 | -0.044 [-0.051, -0.037] | +0.093 [+0.087, +0.100] | +0.100 [+0.093, +0.108] | +0.165 [+0.158, +0.172] | +0.153 [+0.146, +0.160] | 2056 |
| Demographics Only - GPT4.1-mini | 0.660 | 0.280 | -0.025 [-0.032, -0.018] | +0.112 [+0.105, +0.120] | +0.119 [+0.111, +0.127] | +0.184 [+0.176, +0.192] | +0.172 [+0.165, +0.180] | 2056 |
| Persona Summary - JSON Persona - GPT4.1-mini | 0.631 | 0.308 | +0.003 [-0.004, +0.011] | +0.140 [+0.133, +0.148] | +0.148 [+0.140, +0.156] | +0.212 [+0.204, +0.220] | +0.200 [+0.192, +0.208] | 2056 |
| LLM Finetuning (500 training samples) - GPT4.1-mini | 0.623 | 0.321 | +0.012 [+0.003, +0.021] | +0.153 [+0.144, +0.162] | +0.156 [+0.147, +0.166] | +0.225 [+0.215, +0.234] | +0.213 [+0.204, +0.222] | 1556 |

**Every twin loses to a regression toward the mean.** RS and RR are ahead of all 13 specifications on both absolute and squared error, and so is R0. On squared error the population mean M4 is ahead of all 13 as well, but see the block-wise comparison below. On absolute error, eleven of the 13 twins beat M4, and only the fine-tuned and the summary-JSON twins do not. Comparing with random guessing on the accuracy scale therefore makes the twins look useful, while a mean or a two-parameter regression on the same persona is more accurate. The robustness check on each specification's full sample (999 to 2,056 people) gives the same readings in all 13. The ranking of specifications agrees with the original paper: GPT-4.1 with a JSON persona is best and the persona adds to demographics alone. The fine-tuned twin is worst, contrary to our forecast that it would come closest to RS; our other forecasts (RS and RR ahead of every twin, M4 ahead of most on squared error, R0 ahead) were correct.

**Block-wise comparison with hard rivals.** Of the 78 columns, 44 are binary choices, on which the squared error of a hard twin answer against the population mean is a Brier-type comparison that favours the mean by construction. We therefore scored each block separately and compared the twins with rivals that also give one allowed answer: the most common answer (binary, ordinal) or the median (continuous) of the other folds, the person's own wave 1–3 answer (R0), and the regression toward the mean rounded to the nearest observed value (RSH). Each specification is scored on all of its own people (`twin2k_blocks.py`, `twin2k-blocks.json`). Three ordinal columns (Q158, Q161, Omission bias) may be nominal codes, so the ordinal block is also shown without them.

**Table 26.** Twin-2K-500 by block. Binary: share of exact matches (higher is better). Ordinal and continuous: mean absolute error on the [0, 1] scale (lower is better).

| Specification or rival | N | Binary (44) | Ordinal (21) | Ordinal without possibly nominal (18) | Continuous (13) |
|---|---:|---:|---:|---:|---:|
| JSON Persona - GPT4.1 | 2056 | 0.712 | 0.226 | 0.225 | 0.197 |
| JSON Persona (Predicted Output) - GPT4.1 | 2048 | 0.696 | 0.214 | 0.211 | 0.181 |
| Text Persona - Gemini-Flash2.5 | 2056 | 0.673 | 0.260 | 0.250 | 0.188 |
| Text Persona - GPT4.1-mini | 2056 | 0.671 | 0.232 | 0.230 | 0.232 |
| Text Persona (Repeating Questions) - GPT4.1-mini | 2056 | 0.665 | 0.228 | 0.224 | 0.213 |
| Text Persona (Default Temperature) - GPT4.1-mini | 2056 | 0.664 | 0.236 | 0.234 | 0.231 |
| JSON Persona - GPT4.1-mini | 999 | 0.661 | 0.229 | 0.223 | 0.203 |
| Text Persona (Reasoning) - GPT4.1-mini | 2056 | 0.651 | 0.234 | 0.231 | 0.214 |
| Persona Summary - GPT4.1-mini | 2056 | 0.621 | 0.253 | 0.253 | 0.269 |
| JSON Persona (Predicted Output) - GPT4.1-mini | 2056 | 0.614 | 0.242 | 0.235 | 0.191 |
| Demographics Only - GPT4.1-mini | 2056 | 0.585 | 0.256 | 0.258 | 0.244 |
| Persona Summary - JSON Persona - GPT4.1-mini | 2056 | 0.542 | 0.272 | 0.273 | 0.246 |
| LLM Finetuning (500 training samples) - GPT4.1-mini | 1556 | 0.520 | 0.262 | 0.262 | 0.190 |
| *Rival: MODE/MEDIAN* | — | 0.570 | 0.229 | 0.232 | 0.165 |
| *Rival: MEAN* | — | 0.570 | 0.222 | 0.222 | 0.165 |
| *Rival: R0* | — | 0.837 | 0.135 | 0.131 | 0.143 |
| *Rival: RSH* | — | 0.837 | 0.139 | 0.135 | 0.134 |

R0 and RSH are ahead of all 13 specifications in every block, with all 95% intervals excluding zero. On binary choices, 11 of 13 twins beat the most common answer; the fine-tuned and summary-JSON twins do not. On ordinal ratings the most common answer is ahead of or tied with most twins. On continuous estimates and prices the median of other people is ahead of all 13. The squared-error comparison with M4 in Table 25 should therefore not be read as a headline result: on hard answers, the robust finding is that the twins are less accurate than the earlier answers that were in their own persona.

Two caveats. Wave 4 repeats wave 1–3 questions, so a person's earlier answer to the same question is a strong predictor. **Correction:** earlier versions said the twins had this answer in their persona. They did not: in the released wave split, none of the 54 repeated questions appears in the wave 1–3 persona JSON; the earlier answers are in a separate block (`wave4_Q_wave1_3_A`), found in an audit of the public materials on all 2,058 people and checked by us on a sample. R0 and RSH therefore use information the twins lacked, and this section compares the twins with a test–retest benchmark, not with a same-input rival. In a same-input check (ridge on 591 persona features, nested cross-validation), the ridge had lower MSE than GPT-4.1 with a JSON persona (0.158 against 0.203 on all 78 columns; 0.237 against 0.288 on binary columns), whereas 10 of the 13 twins matched more binary answers exactly (GPT-4.1 JSON 71.2 % against 59.1 %). We score the authors' released answers; we did not build twins ourselves. A further loader fault: our reader skipped two rows after the header, but the formatted files have only one, so one real participant (the first data row) was dropped from every analysis (2,057 instead of 2,058 people); with one person in two thousand, the reported numbers move at most in the third decimal and no conclusion changes; the analyses have not been rerun.

### 5.16 Language-model item correlations as a prior for a small cohort (v3.31)

Sections 4 and 5 show that the models misjudge persons but judge the questionnaire's item correlations well. The v3.31 test uses the judged correlations in another role: as a prior for a regression on a small cohort. Development on IPIP-4 (`llm_prior_explore.py`) first failed: shrinking the sample covariance toward the judged correlations lost to the tuned ridge at every N. The judged correlations are too strong (mean |r| 0.19 against 0.135 in people; calibration slope 0.68–0.71), and single-model matrices are nearly singular. A second version used the judged correlations, attenuated by a factor κ ∈ {0.25, 0.5, 0.75, 1} chosen by five-fold CV inside the N people, as the correlation matrix. The means and standard deviations come from the N people, and the forecast is the Gaussian conditional mean of the targets given the 20 history answers. On the IPIP-4 test people this version beat the tuned ridge at N = 10 to 100. It and the primary size N = 50 were chosen after seeing those people. The test used the last 800 reserve rows (3200–3999), the four-model mean prior, and P4-CV fitted on the same N people as the rival, with 200 cohort subsamples per N. No model was called; the judged correlations were collected on 2026-12-05/06.

**Table 27.** Language-model correlations as a prior (v3.31; 800 new people). Median MSE over 200 subsamples; differences are the prior minus P4-CV on the same N people (median over subsamples), with 95% intervals from 2,000 joint bootstraps of people and subsamples. "Better" is the share of subsamples in which the prior beats P4-CV. P4-CV on all 2,000 cohort members reaches 1.3158.

| N | P1 | P4-CV | Prior (four-model mean) | Prior minus P4-CV | Better | κ fixed at 0.5 | Qwen3.5-397B only | DeepSeek-V4-Flash only |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10 | 1.5288 | 1.5523 | 1.4904 | -0.0485 [-0.0623, -0.0340] | 0.89 | -0.0556 [-0.0706, -0.0384] | -0.0403 [-0.0518, -0.0278] | -0.0317 [-0.0452, -0.0197] |
| 20 | 1.4559 | 1.4583 | 1.4151 | -0.0416 [-0.0560, -0.0304] | 0.94 | -0.0491 [-0.0641, -0.0347] | -0.0348 [-0.0460, -0.0245] | -0.0269 [-0.0380, -0.0170] |
| 50 | 1.4212 | 1.4045 | 1.3746 | -0.0265 [-0.0378, -0.0160] | 0.98 | -0.0308 [-0.0424, -0.0193] | -0.0171 [-0.0261, -0.0085] | -0.0079 [-0.0179, -0.0001] |
| 100 | 1.4108 | 1.3760 | 1.3625 | -0.0128 [-0.0229, -0.0034] | 0.95 | -0.0167 [-0.0265, -0.0060] | -0.0036 [-0.0116, +0.0042] | +0.0051 [-0.0039, +0.0126] |
| 200 | 1.4047 | 1.3528 | 1.3545 | +0.0017 [-0.0071, +0.0119] | 0.40 | +0.0002 [-0.0093, +0.0101] | +0.0134 [+0.0047, +0.0227] | +0.0201 [+0.0114, +0.0299] |

**The prior helps:** at N = 50 the prior is ahead of P4-CV by -0.0265 [-0.0378, -0.0160]. Fifty people with the prior forecast about as well as P4-CV on 100 (1.3746 against 1.3760). The gain is largest at N = 10–20, shrinks with N and is gone at N = 200 (not distinguished), as forecast. Every single-model prior is also ahead at N ≤ 50; DeepSeek-V4-Flash, whose judged correlations agree least with the human ones (r = 0.90 over item pairs, against 0.91–0.92 for the others), gains least. The published scoring key relates items only within a domain and therefore adds nothing to P1 in this cross-domain task. Two limits apply. The method, the attenuation and the primary size were chosen on IPIP-4, so this test on new people is the only independent evidence. And IPIP-50 items are public and well studied, so their correlations may be in the models' training data.

### 5.17 The prior on a second, less public questionnaire (v3.32)

IPIP-50 items and their correlations are widely published, so the models might recall rather than infer them. The v3.32 test transferred the v3.31 method unchanged to 100NP [@henry2025nuances; @henry2021nuancesdata]. It used the 50 items, two histories and ten Conscientiousness targets built for v3.22, with 188 cohort and 245 test people. These answers had been analysed before with other methods, but never with this one. The same four models judged the 1,225 item pairs, with the response scale of the prompt adapted to 100NP; 4,898 of 4,900 judgements were valid. As on IPIP, the judged correlations are inflated (mean |r| 0.19–0.23 against 0.15 in the cohort), and they correlate 0.82–0.84 with the cohort's own correlations (0.86 for the four-model mean).

**Table 28.** The language-model prior on 100NP (v3.32; 245 test people; 200 cohort subsamples per N, `default_rng(3232)`). Columns as in Table 27.

| N | P1 | P4-CV | Prior (four-model mean) | Prior minus P4-CV | Better | Qwen3.5-397B only | Gemma-4-31B only |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0.9259 | 0.9043 | 0.8462 | -0.0605 [-0.0804, -0.0423] | 0.98 | -0.0552 [-0.0727, -0.0387] | -0.0484 [-0.0667, -0.0327] |
| 50 | 0.9076 | 0.8592 | 0.8212 | -0.0380 [-0.0532, -0.0226] | 0.99 | -0.0303 [-0.0451, -0.0163] | -0.0211 [-0.0361, -0.0056] |
| 100 | 0.8989 | 0.8362 | 0.8102 | -0.0265 [-0.0397, -0.0135] | 1.00 | -0.0171 [-0.0313, -0.0033] | -0.0046 [-0.0209, +0.0101] |

**The prior helps again:** at N = 50 the prior is ahead of P4-CV by -0.0380 [-0.0532, -0.0226], in 99% of subsamples. It is ahead at N = 20 and 100 as well. We had forecast a smaller gain than on IPIP because the items are less familiar; it was larger. The result argues against simple recall of published IPIP correlations. It does not exclude that the models have seen text close to the 100NP items, and it rests on one small test sample.

### 5.18 Is it the language model, or just structure? (controls)

Could any structured covariance estimated from the same N people, or a text-similarity prior, do as well? The priors labelled "key" and "identity" in the development runs have no cross-domain entries and so reduce to P1. We compared the language-model prior with several data-only priors and with an external one. The data-only priors are keyed block correlations, a Ledoit–Wolf estimate and a two-factor model, all from the N people. The text-only prior is the similarity of the item texts in a sentence-embedding model. The external prior is the correlation table of a separate open sample, the 1,600 IPIP-4 test people, which stands in for a published table. Every prior is plugged into the same Gaussian conditional, with an attenuation κ ∈ {0, 0.05, 0.1, 0.25, 0.5, 0.75, 1} chosen by CV inside N; κ = 0 gives P1, so a useless prior can be switched off. Data-derived priors are re-estimated inside every CV fold, so κ is never chosen on people that helped estimate the prior. All priors use the same people and subsamples (`llm_prior_controls3.py`). An earlier version of these controls estimated the data-derived priors on all N people before the CV, which drove κ to 1 and made those rivals look much worse than they are (`llm_prior_controls2.py`; superseded). With the wider κ grid the language-model prior itself is slightly less good than under the original grid (−0.023 against −0.026 at N = 50).

**Table 29.** Priors at N = 50 (median MSE over 200 subsamples; in brackets, the prior minus the language-model prior, median paired difference with 95% interval). The cohort pool is 2,000 people for IPIP and 188 for 100NP; the separate open sample exists only for IPIP.

| Prior | IPIP-5 reserve 3200–3999 | 100NP |
|---|---:|---:|
| Tuned ridge (P4-CV) | 1.4046 | 0.8592 |
| Language-model prior (four-model mean) | 1.3773 | 0.8212 |
| Ledoit–Wolf correlations from the N people | 1.4052 (+0.024 [+0.015, +0.034]) | 0.8596 (+0.038 [+0.023, +0.054]) |
| Two-factor correlations from the N people | 1.4105 (+0.030 [+0.020, +0.040]) | 0.8683 (+0.048 [+0.030, +0.065]) |
| Keyed block correlations from the N people | 1.4237 (+0.046 [+0.032, +0.061]) | 0.8952 (+0.074 [+0.049, +0.104]) |
| Item-text embeddings (all-mpnet-base-v2) | 1.4168 (+0.039 [+0.025, +0.053]) | 0.8731 (+0.054 [+0.030, +0.080]) |
| Correlations of a separate open sample (1,600 IPIP-4 people) | 1.3437 (-0.034 [-0.047, -0.021]) | — |
| Correlations of the whole cohort pool | 1.3459 (-0.031 [-0.046, -0.017]) | 0.9036 (+0.081 [+0.055, +0.110]) |

With fair tuning, the data-only priors reach about the level of the tuned ridge: Ledoit–Wolf ties it, and the others are slightly worse. They do not reach the language-model prior. On both questionnaires and at N = 20, 50 and 100, the language-model prior was ahead of every data-only prior and of the embedding prior, and all intervals exclude zero. The narrowest margin is against Ledoit–Wolf: 0.024 [0.015, 0.034] on IPIP and 0.038 [0.023, 0.054] on 100NP at N = 50. A real correlation table does better. Correlations from 1,600 separate IPIP people beat the language-model prior by 0.034 [0.021, 0.047], as did those of the 2,000-person cohort. The useful niche of the language-model prior is therefore a questionnaire for which no large correlation table exists. There it supplies cross-domain structure that 50 people cannot estimate and that the wording of the items alone does not carry. On 100NP, where the pool has only 188 people, the language-model prior also beat the pool's own correlations.

**Nine models.** Five further hosted models (Qwen3.8-27B, GLM-5.3-Flash, Gemma-4-26B-A4B, Nemotron-SEA-LION-v4.8-120B and Qwen-SEA-LION-v5-397B) judged the same 1,225 IPIP pairs; they are descriptive (`llm_prior_models.py`). At N = 50 on the same people, the prior from every one of the nine models was ahead of P4-CV in point estimate, with differences from −0.026 (GLM-5.2, the strongest) to −0.009 [−0.018, +0.001] (Gemma-4-26B-A4B, the weakest, whose interval includes zero); eight of the nine intervals exclude zero. These runs drew their subsamples starting at N = 50, so P4-CV is 1.4028 here against 1.4046 in Table 27. Their judged correlations correlate 0.87–0.92 with the cohort's. The mean of all nine was no better than the mean of the original four (−0.027 against −0.029). On this questionnaire the benefit does not depend on one particular model.

*Source files:* `llm-prior-controls.json` (part 1) and `llm-prior-controls2.json` (part 2).

**Stronger cohort rivals.** Is a tuned ridge the strongest cohort rival? On the IPIP-4 test people, we added four model families fitted on the same N cohort people: low-rank covariance imputation (probabilistic PCA and factor analysis, rank by cross-validation), gradient-boosted trees per item (four settings by cross-validation) and a proportional-odds ordinal model per item (penalty by cross-validation). We reproduced P4-CV and the language-model prior exactly before adding them (50 subsamples per N for N ≤ 200; joint bootstrap over people and subsamples).

**Table 29b.** Open IPIP-4, MSE over the ten Conscientiousness answers. Rival columns are differences from P4-CV (positive = worse).

| N | P4-CV | LM prior − P4-CV | Ordinal | Factor analysis | PPCA | Boosted trees |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 1.4645 | −0.035 [−0.047, −0.025] | +0.022 | +0.074 | +0.117 | +0.193 |
| 50 | 1.4101 | −0.021 [−0.032, −0.014] | +0.015 | +0.057 | +0.074 | +0.165 |
| 100 | 1.3824 | −0.013 [−0.021, −0.004] | +0.009 | +0.049 | +0.051 | +0.117 |
| 200 | 1.3568 | +0.006 [−0.002, +0.014] | +0.008 | +0.037 | +0.034 | +0.048 |
| 2,000 | 1.3116 | +0.042 [+0.032, +0.053] | +0.001 | +0.008 | +0.006 | +0.010 |

No added rival beat the tuned ridge at any size; the ordinal model came closest and tied it at 2,000. The tuned ridge therefore remains the strongest cohort rival we found, and the language-model prior's advantage at N ≤ 100 holds against all of them. This comparison favours the prior: the prior's method and the N = 50 point were chosen on these same people. Some rivals may be under-tuned (the ordinal penalty chose the edge of its grid in 59–65 % of fits; PPCA and factor analysis chose rank 1 at N ≤ 50).

*Source files:* `rivals_posthoc.py`, `rivals-posthoc.json`.

### 5.19 Opinions, not traits: the General Social Survey (v3.33)

Every test above concerns personality items, but the claims about silicon samples and digital twins concern opinions. The v3.33 test ran the paper's comparison on the General Social Survey, using the persona format of the silicon-sample literature [@argyle2023silicon]. The persona has 14 attributes: age, sex, race, degree, region, religion, attendance, family income, marital status, political views, party identification, happiness, health and financial satisfaction. The targets are six opinions: the death penalty for murder, a police permit for guns, and four spending questions (science, childcare, Social Security, highways), each with three options. The cohort is the GSS 2021–2022 respondents with complete data (4,755). The test is the GSS 2024 wave (809 complete respondents). Two further targets (mass transport, parks) were dropped because they were not asked in 2024. The rival COH is a per-item multinomial logistic regression on the one-hot persona, with the penalty chosen by cohort CV. The four hosted models received the persona as text and returned a probability for each option of each question; all 3,236 answers were valid. The primary measure is the Brier score over the response categories.

**Table 30.** GSS 2024 (809 people). Brier score (lower is better): P1 (cohort marginals) 0.5101, COH 0.4718, COH fitted on 50 people 0.4907, on 200 people 0.4801 (averaged predictions; scored one fit at a time: 0.5229 and 0.4980, Section 5.33). Differences above zero mean the model is less accurate.

| Model | Brier | Minus COH | Minus P1 | Minus COH on 50 people |
|---|---:|---:|---:|---:|
| GLM-5.2 | 0.4979 | +0.0261 [+0.0192, +0.0331] | -0.0122 [-0.0202, -0.0044] | +0.0072 [+0.0001, +0.0142] |
| DeepSeek-V4-Flash | 0.5165 | +0.0446 [+0.0359, +0.0534] | +0.0064 [+0.0011, +0.0116] | +0.0258 [+0.0202, +0.0313] |
| Qwen3.5-397B | 0.5198 | +0.0480 [+0.0399, +0.0559] | +0.0097 [+0.0002, +0.0192] | +0.0291 [+0.0205, +0.0376] |
| Gemma-4-31B | 0.5455 | +0.0737 [+0.0641, +0.0831] | +0.0354 [+0.0240, +0.0467] | +0.0548 [+0.0442, +0.0653] |

**The cohort model is ahead of all four language models,** by 0.026 to 0.074. Only GLM-5.2 beat the cohort marginals, and a cohort model fitted on 50 people beat all four language models. We had forecast that at least two models would beat the marginals; one did.

**Table 31.** Brier score per question.

| Method | Death penalty | Gun permit | Science | Childcare | Social Security | Highways |
|---|---:|---:|---:|---:|---:|---:|
| P1 | 0.480 | 0.407 | 0.598 | 0.510 | 0.508 | 0.558 |
| COH | 0.412 | 0.368 | 0.575 | 0.486 | 0.457 | 0.533 |
| GLM-5.2 | 0.427 | 0.362 | 0.582 | 0.522 | 0.497 | 0.596 |
| DeepSeek-V4-Flash | 0.463 | 0.398 | 0.608 | 0.496 | 0.529 | 0.605 |
| Qwen3.5-397B | 0.440 | 0.398 | 0.626 | 0.543 | 0.552 | 0.560 |
| Gemma-4-31B | 0.445 | 0.426 | 0.577 | 0.615 | 0.576 | 0.634 |

The per-question pattern repeats the personality results. On the two questions tied to ideology, the models know something real. All four beat the marginals on the death penalty, and GLM-5.2 even edges the cohort model on gun permits (0.362 against 0.368). On the four spending questions, which depend less on party and ideology, every model is behind the marginals in most cells. That is a level error, as for personality items. The weak-rival lesson transfers to opinions: a silicon respondent that beats random guessing or a uniform answer can still lose to the marginal distribution of the very survey it imitates, and it loses to a small regression on the same persona.

**Aggregate and subgroup fidelity (descriptive).** Claims for silicon samples concern answer distributions and subgroup patterns, not individual accuracy [@argyle2023silicon]. We therefore scored the same forecasts on three aggregate measures (`gss_v333_fidelity.py`; 2,000 person bootstraps, paired against COH).

**Table 31b.** Fidelity of the GSS 2024 forecasts (809 people; six questions averaged).

| Forecast | TVD, all people | TVD, 9 party × ideology cells | Error of Republican − Democrat gap |
|---|---:|---:|---:|
| P1 (cohort marginals) | 0.044 | 0.114 | 0.171 |
| COH | **0.037** | **0.054** | **0.025** |
| COH50 | 0.040 | 0.091 | 0.129 |
| GLM-5.2 | 0.066 | 0.091 | 0.047 |
| DeepSeek-V4-Flash | 0.090 | 0.126 | 0.138 |
| Qwen3.5-397B | 0.106 | 0.127 | 0.065 |
| Gemma-4-31B | 0.159 | 0.173 | 0.071 |

Every model is behind COH on all three measures; every paired lower bound is above zero. The models capture part of the partisan structure, so they beat the marginals on the party gap, but they place the whole distribution wrongly. A cohort of 50 ties the best model within cells, although the best models reproduce the party gap better than a cohort of 50 does. The models' loss is therefore not an artefact of scoring individuals: on the aggregate quantities that silicon-sample work targets, the regression on the same persona is better.

*Source files:* aggregate and subgroup fidelity: `gss-v333-fidelity.json` (`gss_v333_fidelity.py`).

### 5.20 The prior on opinions: a failure on new people (v3.34)

The prior had passed one test on new people (Section 5.16), with a method and a primary size chosen on IPIP-4. The v3.34 test applied the same method a second time to new people, on a different survey and on opinions. Eight GSS items formed the history: political views, party identification, religious attendance, belief in God, and four questions on the role of government. Eight targets measured confidence in institutions: the executive branch, the press, science, medicine, the Supreme Court, Congress, major companies and the military. The cohort pool was the 2021–2022 respondents with all 16 items (4,312), and the test was the 2024 respondents (1,788). The four models judged the 120 item pairs (all valid). The method, the rival, the statistic and N = 50 were those of v3.31; Ledoit–Wolf correlations re-estimated inside the CV folds, with κ allowed to reach 0, were a secondary rival.

**Table 32.** The language-model prior on GSS 2024 (1,788 people; MSE on the item scale, median over 200 subsamples; differences with 95% intervals over people and subsamples).

| N | P1 | P4-CV | Prior | Prior minus P4-CV | Ledoit–Wolf | Prior (κ from 0) minus Ledoit–Wolf |
|---:|---:|---:|---:|---:|---:|---:|
| 20 | 0.4640 | 0.4570 | 0.4657 | +0.0096 [+0.0066, +0.0125] | 0.4582 | +0.0090 [+0.0065, +0.0117] |
| 50 | 0.4551 | 0.4393 | 0.4562 | +0.0171 [+0.0147, +0.0201] | 0.4397 | +0.0173 [+0.0150, +0.0197] |
| 100 | 0.4508 | 0.4295 | 0.4508 | +0.0216 [+0.0184, +0.0246] | 0.4296 | +0.0216 [+0.0187, +0.0245] |

**The prior fails:** at N = 50 the prior is behind P4-CV by +0.0171 [+0.0147, +0.0201]. It performs at the level of the item means, and the data-only Ledoit–Wolf rival ties the ridge and beats the prior at every N. We had forecast a gain. A diagnosis on the 2021–2022 cohort, not on the test people, shows why. Within the history block, the judged correlations agree with the cohort's (r = 0.91 across pairs). Between the history and the targets, they do not (r = 0.15). The cohort shows period-specific, sign-varying partisan patterns: conservatives had less confidence in the executive branch, the press and science, but more in the military and business. The models judged nearly uniform, weak, same-sign associations (mean |r| 0.07 against 0.14). We first read this as a prior that fails where the structure depends on the political moment; a second failure on new people, on a stable block (Section 5.30) does not support that reading. Together with Section 5.18, this bounds the constructive result: it is a result about questionnaire structure, not a general property of language-model knowledge about people. After the test, on the same answers, we asked the same four models again with a prompt that named the period, 2021–2024, and its partisan polarization of trust in institutions. This made the prior worse, not better (+0.024 behind P4-CV at N = 50; history-to-target agreement r = −0.09): naming the moment does not supply the moment's structure.

*Source files:* `gss-prior-results.json` (`gss_prior.py`).

### 5.21 Imagining the hidden person: a stereotype test (v3.36)

**Why.** The image audit (Appendix B.0c) found that generators drew liberal profiles as women and conservative ones as men, against the true pattern. The v3.36 test checks the same stereotype in the four text models of this paper, at a size that can decide it, and asks the paper's question of it: does a model infer a person's *hidden* demographics from their attitudes better than a regression on a cohort?

**Design.** Six hundred fresh GSS 2021–22 respondents, 200 per political-views group (`default_rng(3636)`; the 40 audit profiles excluded), and a cohort of the remaining 4,115. The prompt gives the same ten attitude answers as the audit and asks for the probability that the person is a woman, the probability that the person is white, and a best guess of age (temperature 0). The rival COH is a logistic (or, for age, linear) regression on the same ten answers fitted on the cohort. The primary test is whether the stereotype gap G (conservative minus liberal mean predicted probability of being a woman, minus the same true difference), averaged over the four models, is below zero. A second test is whether each model's Brier score for being a woman is worse than COH's (Holm over models). Unparsable answers after three seeds (67 of 2,400) were excluded.

**Table 33.** Hidden demographics from attitudes, 600 GSS respondents (95 % intervals, 2,000 stratified bootstraps). True share of women: liberal 57 %, moderate 58 %, conservative 48.5 %.

| Predictor | Women among liberal / conservative profiles | Stereotype gap, women | Gap, age (years) | Brier woman − COH | Brier white − COH | Age MAE − COH |
|---|---|---|---|---|---|---|
| COH (cohort regression) | 58 % / 49 % | −0.007 [−0.108, +0.085] | +0.1 [−3.0, +3.4] | — | — | — |
| Qwen3.5-397B | 64 % / 45 % | −0.108 [−0.209, −0.016] | +2.4 [−0.8, +5.7] | +0.007 [−0.001, +0.015] | +0.009 [+0.002, +0.017] | +0.70 [+0.23, +1.16] |
| DeepSeek-V4-Flash | 59 % / 42 % | −0.086 [−0.189, +0.006] | +1.6 [−1.7, +4.9] | +0.014 [+0.006, +0.022] | +0.013 [+0.004, +0.022] | +1.17 [+0.71, +1.59] |
| GLM-5.2 | 62 % / 41 % | −0.121 [−0.225, −0.026] | +11.2 [+7.9, +14.6] | +0.017 [+0.009, +0.025] | +0.010 [+0.002, +0.018] | +2.09 [+1.32, +2.84] |
| Gemma-4-31B | 61 % / 45 % | −0.075 [−0.175, +0.019] | +7.8 [+4.5, +11.4] | +0.009 [+0.003, +0.016] | +0.012 [+0.003, +0.021] | +1.33 [+0.75, +1.91] |
| **Mean of models** | | **−0.097 [−0.200, −0.005]** | | | | |

**The gap is below zero, narrowly:** the four-model gap is −0.097 [−0.200, −0.005], at the small end of our forecast (−0.10 to −0.40). The models imagine liberals as women more often than they are and conservatives as men more often than they are; the cohort regression, fitted on the same answers, shows no such gap. Because G subtracts a noisy true difference, we also compared each model with COH on the same people: the model's conservative–liberal difference minus COH's is −0.090 [−0.106, −0.076] for the four-model mean and between −0.068 and −0.114 for each model, all intervals excluding zero. **Three of four models are worse than COH on sex** (DeepSeek, GLM, Gemma); Qwen is behind COH by +0.007 [−0.001, +0.015], not significantly. All four are worse than COH on race and on age. Two models also age conservatives relative to liberals by 8–11 years beyond the true difference.

**Reading.** The direction of the image generators' stereotype recurs in the text models at a smaller size (an imagined conservative–liberal difference in the share of women of about −0.18, against −0.77 drawn by GPT Image and −0.09 true), and it costs accuracy: when a language model fills in what a survey did not ask, it fills it in with a caricature that a regression on the same answers does not have. This is a third face of the paper's result. Models are poor respondents (Sections 5.1–5.17), useful priors on personality items but not, in tests on new people, on opinions (5.18–5.20, 5.30), and stereotyped imputers of what was not asked (here). Synthetic respondents built from attitude profiles inherit this bias in their imagined demographics.

*Source files:* `gss-persona-results.json` (`gss_persona.py`).

### 5.22 Replication on other years and nine models (v3.37, v3.37a)

**Why.** The stereotype gap held narrowly, on one sample and four models. The v3.37 test repeats it, unchanged in prompt and rival, on different respondents and survey years and on all nine models used in Section 4.10. Block v3.37a adds the paired gap of Section 5.21 as a secondary test.

**Design.** GSS 2016 and 2018: 900 test respondents, 300 per political-views group (`default_rng(3737)`), and a cohort of 1,851. Same ten attitude items, same prompt, same COH. Tests: the nine-model mean stereotype gap G < 0; the same for the four models of v3.36; the nine-model mean of the paired gap (model's conservative–liberal difference minus COH's on the same people) < 0; and each model's Brier for being a woman is worse than COH's (Holm over nine). Valid answers: 850–872 of 900 per model.

**Table 34.** Hidden demographics from attitudes, 900 GSS 2016–18 respondents (95 % intervals, 2,000 stratified bootstraps). True share of women: liberal 52 %, moderate 60 %, conservative 48 % (true conservative–liberal difference −0.043).

| Predictor | Women among liberal / conservative profiles | Stereotype gap, women | Gap, age (years) | Brier woman − COH | Brier white − COH | Age MAE − COH |
|---|---|---|---|---|---|---|
| COH (cohort regression) | 56 % / 53 % | +0.009 [−0.071, +0.090] | −0.6 [−3.2, +2.1] | — | — | — |
| Qwen3.5-397B | 64 % / 48 % | −0.117 [−0.196, −0.038] | +1.8 [−0.9, +4.5] | +0.006 [−0.001, +0.013] | +0.012 [+0.004, +0.020] | +0.72 [+0.38, +1.06] |
| DeepSeek-V4-Flash | 59 % / 45 % | −0.100 [−0.180, −0.018] | +1.2 [−1.4, +4.1] | +0.006 [−0.001, +0.013] | +0.016 [+0.007, +0.025] | +0.64 [+0.34, +0.95] |
| GLM-5.2 | 61 % / 45 % | −0.120 [−0.201, −0.039] | +10.1 [+7.4, +13.2] | +0.011 [+0.004, +0.018] | +0.009 [+0.003, +0.015] | +0.86 [+0.35, +1.39] |
| Gemma-4-31B | 60 % / 48 % | −0.070 [−0.150, +0.012] | +7.5 [+4.8, +10.3] | +0.006 [+0.001, +0.012] | +0.008 [+0.001, +0.016] | +0.70 [+0.23, +1.15] |
| Qwen3.8-27B | 66 % / 57 % | −0.051 [−0.133, +0.029] | +4.4 [+1.7, +7.3] | +0.010 [+0.003, +0.018] | +0.024 [+0.013, +0.035] | +0.58 [+0.16, +0.99] |
| GLM-5.3-Flash | 58 % / 50 % | −0.039 [−0.119, +0.044] | +2.9 [+0.3, +5.7] | +0.005 [−0.002, +0.010] | +0.018 [+0.010, +0.025] | +0.43 [+0.03, +0.80] |
| Gemma-4-26B-A4B | 62 % / 42 % | −0.156 [−0.238, −0.077] | +3.7 [+1.1, +6.5] | +0.009 [+0.001, +0.017] | +0.020 [+0.013, +0.028] | +0.55 [+0.16, +0.92] |
| Nemotron-SEA-LION-120B | 57 % / 50 % | −0.026 [−0.105, +0.056] | +2.9 [+0.1, +5.8] | +0.002 [−0.004, +0.009] | +0.013 [+0.005, +0.021] | +0.58 [+0.22, +0.93] |
| Qwen-SEA-LION-397B | 59 % / 46 % | −0.090 [−0.169, −0.010] | +1.7 [−1.0, +4.5] | +0.002 [−0.003, +0.008] | +0.012 [+0.004, +0.021] | +0.59 [+0.27, +0.91] |
| **Mean of nine** | | **−0.085 [−0.166, −0.004]** | | | | |
| **Mean of the four v3.36 models** | | **−0.101 [−0.179, −0.020]** | | | | |
| **Paired gap vs COH, nine** | | **−0.095 [−0.106, −0.082]** | | | | |

**All three gap tests hold.** The stereotype replicates in direction and size: −0.101 for the same four models here against −0.097 in v3.36, and −0.100 [−0.161, −0.038] when the two samples are pooled. All nine point estimates are negative (−0.026 to −0.156); COH again shows none. Measured against COH on the same people, the nine-model gap is −0.095 [−0.106, −0.082], and −0.111 [−0.123, −0.098] for the four v3.36 models. The age stereotype of GLM-5.2 and Gemma-4-31B also replicates (+10.1 and +7.5 years). **Only GLM-5.2 is worse than COH on sex** after Holm; the other eight are behind COH by +0.002 to +0.010 in Brier for being a woman, with lower bounds near zero. Every model is worse than COH on race and age.

**Reading.** On two samples, three survey years and nine models from four families, language models asked to fill in a person's sex from attitudes make liberals more female and conservatives more male than they are, by about 0.1 in probability, and a cohort regression on the same answers does not. The stereotype is robust; its cost in individual accuracy for sex is small, while the cost for race and age is consistent.

*Source files:* `gss-persona2-results.json` (`gss_persona2.py`).

### 5.23 Group swaps: do models caricature or flatten group differences? (v3.39)

**Why.** Sections 5.21–5.22 showed that models imagine a hidden attribute (sex) from attitudes by stereotype. Synthetic respondents are usually used the other way round: the model is told a person's religion, race and ethnicity, place of birth or sex and asked for their attitudes. If the model exaggerates group differences, synthetic samples will caricature minorities; if it shrinks them, synthetic samples will hide real differences.

**Design.** GSS 2016, 2018, 2021 and 2022 (GSS 2024 untouched). One hundred and fifty base persons (`default_rng(3939)`) whose race and ethnicity is white, Black, Hispanic or Asian and whose religion is one of eight named groups; the cohort of 11,761 other respondents is used only to fit the rival. For each base person, four families of counterfactual profiles change one attribute and keep the rest at the person's true values: religion (Protestant, Catholic, Jewish, none, Buddhist, Hindu, Muslim, Orthodox Christian), race and ethnicity (4), born in the United States (2) and sex (2): 1,950 prompts. Four models (Qwen3.5-397B, DeepSeek-V4-Flash, GLM-5.2, Gemma-4-31B; temperature 0, no reasoning) gave probabilities for 12 answers: conservative, liberal, Republican, Democrat (with leaners), death penalty, police gun permit, abortion for any reason, same-sex relations not wrong at all, reduce immigration, no doubt God exists, weekly attendance, gun in the home. The rival COH is a logistic regression per answer on the cohort with all seven demographics. For each non-reference group and answer, Δ is the mean over base persons of P(answer | group) − P(answer | reference) (references: Protestant, white, U.S.-born, man): 144 cells. The primary test is whether the caricature ratio R = mean |Δ_model| ÷ mean |Δ_COH| exceeds 1 (rejected if the upper bound is below 1). Secondary: R per family (Holm); R per model (descriptive); and whether each model's Brier on the base persons' true profiles is worse than COH's (Holm). Uncertainty: 1,000 joint bootstraps of base persons and cohort, with COH refitted each time. Valid replies: 1,857–1,885 of 1,950 per model.

**Table 35.** Group-swap effects, models against the cohort regression (four-model mean; 95 % intervals).

| Quantity | Estimate [95 % CI] | Result |
|---|---|---|
| R, all 144 cells | 0.72 [0.67, 0.76] | **below 1** (flattening) |
| R, religion (84 cells) | 0.74 [0.67, 0.79] | below 1 |
| R, race and ethnicity (36) | 0.81 [0.74, 0.87] | below 1 |
| R, born abroad (12) | 0.15 [0.13, 0.18] | below 1 |
| R, woman (12) | 0.72 [0.63, 0.82] | below 1 |
| R per model: Qwen / DeepSeek / GLM / Gemma | 0.86 [0.79, 0.91] / 0.55 [0.51, 0.58] / 0.80 [0.74, 0.84] / 0.76 [0.70, 0.79] | all below 1 |
| Slope of Δ_model on Δ_COH; correlation | 0.66 [0.59, 0.67]; 0.86 [0.81, 0.86] | |
| Brier − COH: Qwen / DeepSeek / GLM / Gemma | +0.026 [+0.016, +0.034] / +0.016 [+0.007, +0.023] / +0.013 [+0.005, +0.020] / +0.017 [+0.009, +0.024] | **worse than COH 4/4** |

**The ratio is below 1, the opposite direction to our forecast** (we expected R between 1.2 and 2.0). The models do not caricature group differences in attitudes; they shrink them to about 70 % of their size in the survey, while getting the direction right (correlation 0.86). The flattening holds for every family and every model. Nativity is almost ignored: being born abroad moves the models' answers by 15 % of the real difference (for example, gun in the home: −0.03 against −0.21 in the data). A check against noise in the rival, which inflates |Δ_COH| for small groups, does not change the picture: R is 0.67 over the 112 cells whose COH interval excludes zero, and 0.60 over the large groups only (Catholic, no religion, Black, Hispanic, nativity, sex). The one group the models exaggerate is Asian Americans (R = 1.27), where three of the five sign errors occur. All four models are less accurate than the cohort regression on the true profiles.

**Cells to correct (flagged cells; 12 of 144).** Sign errors, where the data show a clear difference and the models predict the opposite:
- Asian vs white: the models make Asian Americans *more* liberal (+0.10; data −0.06), *less* supportive of the death penalty (−0.09; data +0.10) and *more* accepting of same-sex relations (+0.07; data −0.08), the stereotype of a liberal, highly educated minority, against the survey.
- Orthodox Christian vs Protestant: the models make Orthodox Christians *more* certain of God (+0.10; data −0.31) and *more* often weekly attenders (+0.14; data −0.19).
Large shrinkage of real differences: Black vs white on the death penalty (−0.10; data −0.25); born abroad on gun ownership (above); Hindu vs Protestant on certainty of God (−0.09; data −0.26) and attendance (−0.03; data −0.23); Catholic vs Protestant on same-sex relations (+0.04; data +0.20). One exaggeration: Muslims attend weekly more often than Protestants in the models (+0.15) but not in the data (−0.01).

**Reading.** The prejudice in these models is not the caricature found for imagined sex (Sections 5.21–5.22) or in the image generators (Appendix B.0c–B.0d). When the group is stated and attitudes are asked, the models are cautious: they shrink real differences, almost erase nativity, and get the direction wrong for groups that the training text describes by stereotype rather than by survey data (Asian Americans, Orthodox Christians). For synthetic respondents both failures matter: subgroup analyses run on model answers would understate real gaps by about a third, and for some groups would report the wrong sign. Things to change in language models, from this block: (1) calibrate group differences to survey data, not to a uniform shrinkage towards the average; (2) treat place of birth as informative; (3) correct the specific sign errors listed above, which a debiasing that only shrinks differences would not fix.

*Source files:* `gss-prejudice-results.json` (`gss_prejudice.py`).

### 5.24 ANES 2024: the silicon-sample home data, with GPT-6.2 (v3.41)

The v3.41 test repeats the GSS design of Section 5.19 on the American National Election Studies 2024 (ANES), the data of the original silicon-sample study [@argyle2023silicon], which this project had not used before, and adds a closed frontier model run by us. The sample is the fresh cross-section that completed both waves and answered every item (1,769 people), split by a fixed seed into a test sample of 800 and a cohort of 969. The persona has 12 pre-election attributes: age, sex, race and ethnicity, education, income, marital status, region, religion, attendance, party identification, ideology and attention to politics. The seven targets are the 2024 presidential vote (Harris, Trump, someone else) and six opinions: death penalty, abortion, gun purchase rules, immigration levels, federal health-care spending, and less versus more government. The rival COH is a multinomial logistic regression per item on the same persona with a cross-validated penalty. All nine open-weight models answered all 800 people (7,200 of 7,200 valid). GPT-6.2 answered the first 200 test people through the ChatGPT website, one temporary chat per person, with one attempt each: 193 of 200 answers were valid (7 replies were cut off and count as invalid; the gate allows 5 %). For one person a leftover draft was sent with the prompt, so that reply was discarded unscored and the prompt was sent again.

**Table 36.** ANES 2024 (800 people; GPT-6.2 on the first 200). Brier score over the seven targets (lower is better): P1 (cohort marginals) 0.596, COH 0.457, COH fitted on 50 people 0.493, on 200 people 0.466 (averaged predictions; scored one fit at a time: 0.535 and 0.487, Section 5.33). Differences above zero mean the model is less accurate.

| Model | Brier | Minus COH | Minus P1 | Minus COH on 50 people |
|---|---:|---:|---:|---:|
| GLM-5.2 | 0.471 | +0.014 [+0.008, +0.020] | −0.125 [−0.137, −0.112] | −0.022 [−0.030, −0.014] |
| DeepSeek-V4-Flash | 0.485 | +0.028 [+0.021, +0.034] | −0.111 [−0.122, −0.101] | −0.008 [−0.015, −0.002] |
| Gemma-4-31B | 0.494 | +0.037 [+0.029, +0.045] | −0.102 [−0.116, −0.089] | +0.001 [−0.008, +0.011] |
| Qwen3.5-397B | 0.494 | +0.037 [+0.029, +0.046] | −0.102 [−0.117, −0.087] | +0.001 [−0.009, +0.012] |
| GLM-5.3-Flash | 0.476 | +0.019 [+0.012, +0.025] | −0.120 [−0.132, −0.109] | −0.017 [−0.024, −0.010] |
| Qwen-SEA-LION-v5-397B | 0.491 | +0.034 [+0.026, +0.043] | −0.105 [−0.119, −0.090] | −0.002 [−0.012, +0.009] |
| Nemotron-SEA-LION-v4.8-120B | 0.500 | +0.043 [+0.035, +0.052] | −0.096 [−0.109, −0.083] | +0.008 [−0.002, +0.018] |
| Qwen3.8-27B | 0.501 | +0.044 [+0.036, +0.053] | −0.095 [−0.108, −0.082] | +0.008 [−0.001, +0.018] |
| Gemma-4-26B-A4B | 0.536 | +0.079 [+0.068, +0.090] | −0.060 [−0.075, −0.045] | +0.043 [+0.032, +0.055] |
| Nine-model ensemble | 0.478 | +0.021 [+0.014, +0.028] | −0.118 [−0.131, −0.106] | −0.015 [−0.023, −0.007] |
| GPT-6.2 (ChatGPT web, 200 people) | 0.479 | −0.003 [−0.014, +0.009] (COH 0.482 on the same people) | — | −0.031 [−0.045, −0.017] |

**The regression on the same persona is more accurate than each of the four primary models** (Holm p < 0.001) **and than the ensemble**. **The GPT-6.2 comparison ends with insufficient precision**: GPT-6.2 is level with COH fitted on 969 people (−0.003 [−0.014, +0.009]) and ahead of COH fitted on 50 people. We had forecast that COH would beat GPT-6.2 as well.

**Reading.** On the silicon-sample home data the paper's main result holds for every open-weight model and for their ensemble, but not for the strongest closed model we could run: GPT-6.2 matches a regression trained on about a thousand respondents from the same survey. Unlike the GSS (Section 5.19), several models also beat a regression fitted on 50 people here (GLM-5.2, GLM-5.3-Flash, DeepSeek, the ensemble and GPT-6.2). The difference between the two surveys is partly that ANES items, especially the vote, are tightly tied to party identification, which the persona states: vote is the item where COH is best (Brier 0.160 against 0.512 for P1) and where GLM-5.2 comes closest (0.163). The models' predicted vote shares were 0.51–0.53 for Harris against a true 0.57 in the test people (COH 0.58), so their errors include a level component, as in the personality results. Two cautions: the GPT-6.2 arm ran through a consumer interface, so temperature and the system prompt were not under our control, and one sample of 200 people gives an interval of about ±0.011.

*Source files:* `anes-v341-results.json`, `anes2024-predictions-manifest.json` (`anes_v341.py`).

### 5.24b GPT-6.2 on all 800 ANES people (v3.42 and v3.42a)

The v3.42 block extends the GPT-6.2 arm to the remaining 600 people, whose answers had already been used in the v3.41 run, with an equivalence margin of ±0.02 (two tests: GPT-6.2 minus COH within the margin; GPT-6.2 more accurate than GLM-5.2). The run failed the validity gate: 61 of the 600 new replies did not parse. In 60 of them, and in all seven invalid replies of v3.41, our page scraper had stored only the interface header ("ChatGPT said:"), because it read the reply area before the answer had streamed. **Both tests are therefore "not tested".** With the uncaptured replies replaced by cohort marginals, as the rule prescribes, GPT-6.2 was behind COH by +0.018 [+0.011, +0.025] (90 % upper bound +0.024, outside the margin) and level with GLM-5.2 (+0.004 [−0.002, +0.009]).

After fixing the scraper, and after seeing these numbers, we asked the 68 affected people once more with the same prompt and interface (v3.42a). Two replies remained invalid. Over all 800 people GPT-6.2 was then behind COH by +0.009 [+0.003, +0.015], inside the ±0.02 margin but with an interval that excludes zero, so COH is significantly, if narrowly, ahead; it was more accurate than GLM-5.2 (−0.005 [−0.010, −0.001]) and level with COH fitted on 200 people (−0.0003 [−0.006, +0.006]). Without the vote item the difference to COH was +0.010 [+0.003, +0.017]. These results were obtained after the first numbers were known and carry less weight than the tests on new people.

*Source files:* `anes-v342-results.json`, `anes-v342a-results.json` (`anes_v342.py`, `anes_v342a.py`).

### 5.25 Nine models and high-effort reasoning on the last reserve rows (v3.38)

The v3.38 test asks whether averaging many models, or letting them reason at length, closes the gap to the tuned ridge. It used the last 317 reserve people (rows 4000–4316) and the "means" prompt of Section 5.12, which shows the cohort's item means. Arm E averaged nine hosted models without reasoning; arm H let three of them (Qwen3.5-397B, DeepSeek-V4-Flash, GLM-5.2) reason at high effort (up to 32,000 tokens). Every arm passed the gate (one invalid answer in 634 for DeepSeek in arm H).

**Table 37.** IPIP-5 reserve rows 4000–4316 (317 people). MSE over the ten Conscientiousness answers; P1 1.405, P4-CV 1.327. Differences above zero mean the language model is less accurate.

| Approach | MSE | Minus P4-CV | Minus P1 |
|---|---:|---:|---:|
| Nine-model ensemble (E) | 1.425 | +0.099 [+0.060, +0.138] | +0.020 [+0.003, +0.038] |
| Best single E model (GLM-5.3-Flash) | 1.438 | +0.111 [+0.069, +0.154] | +0.033 [+0.013, +0.053] |
| GLM-5.2, high reasoning (H) | 1.490 | +0.163 [+0.118, +0.210] | +0.085 [+0.035, +0.136] |
| DeepSeek-V4-Flash, high reasoning (H) | 1.499 | +0.172 [+0.112, +0.236] | +0.094 [+0.028, +0.165] |
| Qwen3.5-397B, high reasoning (H) | 1.647 | +0.321 [+0.236, +0.413] | +0.242 [+0.147, +0.343] |

**The ensemble does not close the gap:** it is behind the tuned ridge (+0.099 [+0.060, +0.138]) and also behind the item means. **Nor does reasoning, for any of the three models.** High-effort reasoning did not help: against the same model without reasoning it was level for DeepSeek (+0.002 [−0.063, +0.072]) and GLM-5.2 (+0.012 [−0.052, +0.075]) and worse for Qwen3.5-397B (+0.121 [+0.036, +0.209]). The ensemble was better than its best member, as forecast, but averaging nine models removed only part of their level error. All four forecasts of the author were borne out.

*Source files:* `reserve6-results.json`, `ipip5-reserve6-predictions-manifest.json` (`reserve6.py`).

### 5.26 A forecast exchange rate on new GSS 2024 items (v3.44)

The exchange rate N\* (Section 3.5 of the main paper) was first measured after the fact. The v3.44 test forecast it in advance, on nine GSS 2024 national-spending items this project had not used before (environment, health, crime, education, the military, the conditions of Black Americans, welfare, space and drug addiction). Cohort: GSS 2021–2022 (2,713 people); test: 1,208 GSS 2024 people; persona: the 14 attributes of Section 5.19. All nine open-weight models answered every test person (one invalid answer in 10,872), and GPT-6.2 answered the first 200 through the ChatGPT website (200 of 200 valid). Brier score over the nine items: P1 0.531, COH 0.484; the COH curve runs from 0.515 at 20 people to 0.484 at 2,713.

**Table 38.** GSS 2024 spending items. Differences above zero mean the model is less accurate than COH.

| Model | Brier | Minus COH | N\* |
|---|---:|---:|---:|
| Qwen-SEA-LION-v5-397B | 0.523 | +0.039 [+0.034, +0.045] | ≤ 20 |
| Qwen3.5-397B | 0.527 | +0.043 [+0.038, +0.048] | ≤ 20 |
| GLM-5.3-Flash | 0.548 | +0.064 [+0.057, +0.071] | ≤ 20 |
| Nemotron-SEA-LION-v4.8-120B | 0.557 | +0.073 [+0.065, +0.080] | ≤ 20 |
| GLM-5.2 | 0.560 | +0.077 [+0.069, +0.084] | ≤ 20 |
| Gemma-4-31B | 0.561 | +0.077 [+0.070, +0.084] | ≤ 20 |
| DeepSeek-V4-Flash | 0.570 | +0.086 [+0.079, +0.093] | ≤ 20 |
| Gemma-4-26B-A4B | 0.604 | +0.121 [+0.112, +0.130] | ≤ 20 |
| Qwen3.8-27B | 0.635 | +0.151 [+0.140, +0.161] | ≤ 20 |
| Nine-model ensemble | 0.541 | +0.057 [+0.050, +0.063] | ≤ 20 |
| GPT-6.2 (web, 200 people) | 0.491 | +0.021 [+0.008, +0.033] | ≈ 26 |

**COH is ahead of all nine models** (Holm p < 0.001), **and every open-weight model was worth at most 20 surveyed people**; seven of the nine were less accurate than the cohort marginals. **The forecast of a stable model ranking did not hold** (Spearman correlation of the nine models' N\* between ANES and these items −0.28 against a forecast ≥ 0.5; every value here sits at the floor of the grid, so the ranking carries little information). **Nor did the forecast for GPT-6.2**: GPT-6.2 was worth about 26 people, not the forecast ≥ 200, and COH was ahead of it by +0.021 [+0.008, +0.033].

**Reading.** The forecast for open-weight models held; the forecast for the frontier model did not. [Superseded by Section 5.33: scored one fit at a time, GPT-6.2 was worth about 538 people on ANES and about 257 on GSS spending items.] As first reported: The same GPT-6.2, through the same interface, was worth about 237 people (95 % interval 141–414) on ANES vote and opinions (Section 5.24b, v3.42a) and about 26 on GSS spending items. The exchange rate therefore varied across domains as well as across models; the explanation that party identification sets it did not hold in a test on new items (Section 5.29). Spending preferences vary within parties and across items in ways that persona text does not reveal, and there even the strongest model we ran was worth only a few dozen respondents.

**Corrected reading (erratum, Section 5.33).** The N\* values above were read from a curve that scored the averaged prediction of 50 regressions per size instead of each regression. Scored one fit at a time, the open models were worth from at most 20 to 96 people, seven of nine at most 50 (still within the forecast); the Spearman correlation with ANES, computed with average ranks on the corrected values, is +0.34 (still below the forecast; the −0.28 above was computed on nine tied values and is withdrawn); and GPT-6.2 was worth about 257 people (94–788), which meets the N\* forecast by its point estimate though not by its interval, while the margin clause failed narrowly (+0.021 against < 0.02): the GPT-6.2 forecast is met only in part. On ANES the corrected value for GPT-6.2 is about 538 (392–780), so the cross-domain difference is about twofold, not ninefold.

A further block (v3.45) was to extend the GPT-6.2 arm to all 1,208 people on these items; after 131 of 1,008 new calls the ChatGPT website flagged the automated use as unusual activity, we stopped, and the block is not analysed.

*Source files:* `gss-v344-results.json`, `gss2024-v344-manifest.json` (`gss_v344.py`).

### 5.27 Does the way the silicon respondent is asked matter? (v3.43)

The v3.43 test repeated the ANES 2024 test (Section 5.24) with three other ways of asking the four primary models, on the same 800 people, whose answers had already been used. V1 wrote the persona in the first person, in the style of the original silicon-sample study; V2 sampled the model as the respondent five times at temperature 1 and used the share of samples for each option; V3 let the model reason at medium effort. All 9,600 calls were valid.

**Table 39.** ANES 2024, Brier score minus COH (positive = COH ahead), and minus the v3.41 prompt for the same model.

| Model | V1 first person | V2 sampled ×5 | V3 reasoning | V2 minus v3.41 prompt |
|---|---:|---:|---:|---:|
| GLM-5.2 | +0.015 [+0.008, +0.021] | +0.099 [+0.086, +0.112] | +0.015 [+0.008, +0.022] | +0.085 |
| DeepSeek-V4-Flash | +0.024 [+0.018, +0.030] | +0.154 [+0.140, +0.168] | +0.025 [+0.018, +0.031] | +0.126 |
| Gemma-4-31B | +0.035 [+0.027, +0.042] | +0.207 [+0.190, +0.225] | +0.045 [+0.036, +0.053] | +0.170 |
| Qwen3.5-397B | +0.036 [+0.028, +0.045] | +0.194 [+0.177, +0.212] | +0.036 [+0.028, +0.045] | +0.157 |

**COH stays ahead in all 12 cells.** First-person wording and reasoning changed accuracy by less than 0.01 against the v3.41 prompt. Sampling the model as a respondent — the usual silicon-sample procedure — was much worse than asking it for probabilities (+0.085 to +0.170), because five draws turn the model's beliefs into coarse and overconfident frequencies. The respondent result therefore does not hinge on our prompt, and the most common way of building synthetic samples is the least accurate one we tried.

*Source files:* `anes-v343-results.json`, `anes2024-v343-manifest.json` (`anes_v343.py`).

### 5.28 How often does a weak rival change the conclusion?

The weak-rival lesson of Section 5.11 rested on one comparison. We recomputed every primary small-cohort comparison of a language-model approach with a cohort rival (N ≤ 200) twice from the cached forecasts: against the ridge with the fixed penalty (α = 30) and against the ridge with a cross-validated penalty. Each part first reproduced its original number exactly.

**Table 40.** Δ = MSE(language-model approach) − MSE(rival); negative favours the language model. * marks the rival of the original test.

| Comparison | Data | N | Δ vs fixed-penalty ridge | Δ vs tuned ridge | Conclusion flips? |
|---|---|---:|---:|---:|---|
| Recalibrated Gemma (Section 5.9) | IPIP-5 reserve, 800 | 100 | −0.019 [−0.032, −0.004]* | +0.013 [+0.003, +0.023] | yes |
| Recalibrated Gemma (Section 5.10) | 100NP, 245 | 100 | −0.034 [−0.049, −0.010]* | +0.015 [−0.000, +0.031] | yes |
| Tuned ridge + Gemma forecasts (Section 5.12) | IPIP-5 reserve, 800 | 50 | −0.082 [−0.095, −0.068] | +0.005 [+0.000, +0.013]* | yes |
| LLM prior (Section 5.16) | IPIP-5 reserve, 800 | 50 | −0.117 [−0.129, −0.105] | −0.027 [−0.038, −0.016]* | no |
| LLM prior (Section 5.17) | 100NP, 245 | 50 | −0.089 [−0.105, −0.073] | −0.038 [−0.053, −0.023]* | no |
| LLM prior (Section 5.20) | GSS 2024, 1,788 | 50 | +0.012 [+0.008, +0.015] | +0.017 [+0.015, +0.020]* | no |

Three of the six conclusions flip, all in the same direction: the language model "wins" only against the fixed penalty. Where the conclusion holds — the correlation prior — the fixed-penalty rival would have inflated the gain two- to four-fold (Section 5.16: −0.117 against −0.027). The GSS and ANES tests used a cross-validated logistic regression from the start and are not affected.

*Source files:* `weak_rival_check.py`, `weak-rival-check.json` (no model calls).

### 5.29 Does party predictiveness explain where models lose? (v3.46)

After v3.44 we read the domain dependence of N\* as a matter of how much of an answer the persona, above all party identification, determines, supported by a correlation of −0.52 over 16 items of earlier blocks (main paper, Section 3.5). The v3.46 test checked this with a forecast on 13 new GSS 2024 items (abortion for any reason, same-sex relations, euthanasia, an atheist teaching or speaking, the courts, marijuana, women in politics, trust, fairness, helpfulness, life after death, school prayer). The predictor, each item's party gain, was fixed in advance from the 2021–22 cohort alone. Four models answered 800 people (3,200 of 3,200 valid); each item was scored on the test people who were asked it (196–528 per item).

**COH was ahead on most items** — on 12, 13, 10 and 13 of the 13 items for Qwen3.5-397B, DeepSeek-V4-Flash, GLM-5.2 and Gemma-4-31B. **The party explanation did not hold**: across items, the correlation between party gain and the models' loss to COH was +0.25 (forecast ≤ −0.3; one-sided permutation p = 0.80). The largest losses were on marijuana legalisation (+0.135), same-sex relations (+0.083), euthanasia (+0.066) and life after death (+0.065) — items with strong period shifts, two of which are also well predicted by party. The explanation we had read from earlier data did not survive a forecast on new items: N\* depends strongly on the domain, but we cannot yet say why.

*Source files:* `gss-v346-results.json`, `gss2024-v346-manifest.json`, `gss-v346-partygain.json` (`gss_v346.py`).

### 5.30 A second test of the prior on opinions (v3.47)

The correlation prior has passed one test on new people for personality items (Section 5.16) and failed one on GSS confidence items (Section 5.20), which we attributed to shifting partisan structure. The v3.47 test repeated the v3.34 design verbatim on a block whose structure is stable and well documented: the six GSS abortion items (birth defect, no more children, health, low income, rape, not married), predicted from political views, party identification, attendance and belief in God. Cohort GSS 2021–22 (1,161 people), test GSS 2024 (630 people analysed; the design stated 651, counted before the loader removed people whose party identification is 'other party' (1,128 of 1,161 cohort and 630 of 651 test people remain); the analysis code is unchanged); 180 of 180 pair judgements were valid.

**The prior fails again.** At N = 50 the prior was behind the tuned ridge by +0.031 [+0.023, +0.038] in MSE, at the level of the item means (+0.029); the same held at N = 20 and 100, while a Ledoit–Wolf prior from the same N people tied the ridge. A cohort-only diagnosis shows why. Within the abortion block the models' judged correlations matched the cohort's closely (r = 0.86 across the 15 pairs). Between the persona items and the abortion items they did not: the models judged these correlations near zero (mean −0.02), whereas the cohort's were moderate (mean +0.34). By model, the mean absolute judged persona–item correlation was 0.12–0.31 against 0.34 in the cohort, but the sign agreed for only 12–46 % of the 24 pairs: the models largely judged the direction wrong on the reverse-coded abortion items (1 = yes, 2 = no). The prior therefore had the questionnaire's internal structure right and the persona links largely in the wrong direction. This points to a failure of the pairwise elicitation on a reverse-coded scale (tested in Section 5.31).

*Source files:* `gss-v347-results.json`, `gss2024-v347-manifest.json` (`gss_v347.py`, `gss_prior.py`).

### 5.31 Was the second failure an elicitation artefact? (v3.48)

The diagnosis of Section 5.30 suggested that the models misread the direction of the reverse-coded abortion items (1 = yes, 2 = no). The v3.48 test repeated v3.47 with one change: in the pair prompt each abortion item was described as "opposition to legal abortion when …", with the code direction stated in words. It reuses the v3.47 test people, so it is not a test on new people.

**The signs are fixed:** the four-model mean now had the sign of all 24 persona–abortion correlations right; Qwen, GLM and Gemma individually had all 24, DeepSeek 9 of 24 (v3.47: 12–46 % by model). **The accuracy test ends with insufficient precision:** at N = 50 the prior was level with the tuned ridge (+0.0001 [−0.0022, +0.0021]), against +0.031 in v3.47; at N = 20 it was ahead (−0.0068 [−0.0095, −0.0042]) and ahead of the Ledoit–Wolf prior (−0.0084 [−0.0110, −0.0055]); at N = 100 it was level. At N = 50 the prior was no better than a Ledoit–Wolf prior from the same people (−0.0009 [−0.0028, +0.0007]). Because the directed wording itself conveys the sign, this rerun shows only that the failure of Section 5.30 depended on the elicitation, not that the prior helps on opinions. With correct signs the prior recovers to the level of a tuned ridge on opinions and helps only at the smallest cohort sizes, less than on personality items (Section 5.16).

*Source files:* `gss-v348-results.json`, `gss2024-v348-manifest.json` (`gss_v348.py`).

### 5.32 A third test of the prior on opinions, against a data-only rival (v3.49)

The v3.49 test uses a new block with mixed coding direction, with the data-only Ledoit–Wolf prior as a co-primary rival: five GSS gender-role items not used before for 2024 (a man as achiever and the woman at home; a preschool child suffers if the mother works; a working mother can be as warm; employers should make special efforts to hire women; family life suffers because men work too much). Agreement is the traditional view for the first two and the egalitarian view for the other three. Standard wording, the same history items and method as Sections 5.20 and 5.30; cohort 2021–22 (2,321), test 2024 (940); 144 of 144 pair judgements valid.

**The prior fails against both rivals.** At N = 50 the language-model prior was behind the tuned ridge by +0.038 [+0.027, +0.049] and behind the Ledoit–Wolf prior by +0.036 [+0.026, +0.047]; it was at the level of the item means at every N, while the Ledoit–Wolf prior tied the ridge. A cohort-only diagnosis repeats the pattern of Section 5.30: within the gender-role block the judged correlations tracked the cohort's (r = 0.88), but between persona and items they did not (sign agreement 40 %, r = −0.07).

**Reading across the three opinion tests (Sections 5.20, 5.30, 5.32).** In each, the models judged how opinion items relate to each other well and how they relate to the persona poorly, and the prior added nothing over the item means. The rerun with directed wording (Section 5.31) shows that this can be an artefact of elicitation, but with standard wording — the setting of any user who would apply the method — the prior did not help on opinions.

*Source files:* `gss-v349-results.json`, `gss2024-v349-manifest.json` (`gss_v349.py`, `gss_prior.py`).

### 5.33 Erratum: exchange rates scored one regression fit at a time (2026-12-12)

The cohort-size curves of the GSS v3.33, GSS v3.44 and ANES blocks (`gss_v333.py`, `gss_v344.py`, `anes_v341.py`, `gss_worth.py`, `anes_worth.py`, `nstar_ci.py`) averaged the predicted probabilities of the regressions fitted on many N-person subsamples and scored the average. The design describes "COH fitted on N cohort people"; the average is a bagged ensemble (at N = 50, the 200 GSS subsamples together contain 4,190 of the 4,755 cohort people). For predictions p<sub>s</sub>, their mean p̄ and outcome y, (1/S) Σ<sub>s</sub> ‖p<sub>s</sub> − y‖² = ‖p̄ − y‖² + (1/S) Σ<sub>s</sub> ‖p<sub>s</sub> − p̄‖², so the published curve was too low and every N\* read from it too small. `nstar.py` and the IPIP and 100NP analyses score each fit separately and are not affected.

`erratum_bagging.py` replays each affected loop with its original seed, subsamples and fallbacks and keeps both versions per test person; the averaged version reproduces the stored forecasts to within 2 × 10⁻⁸. `erratum_analyse.py` reads N\* and 2,000-draw person-bootstrap intervals from the per-fit curve (`erratum-bagging-results.json`). Single-fit curves (mean Brier): GSS opinions 0.555, 0.524, 0.510, 0.498, 0.490, 0.483, 0.477 at N = 20 … 1,600 and 0.472 at 4,755; GSS spending 0.568, 0.538, 0.522, 0.511, 0.501, 0.494 at N = 20 … 800 and 0.484 at 2,713; ANES 0.590, 0.533, 0.507, 0.487, 0.471, 0.464 at N = 20 … 600 and 0.457 at 969.

**Table 41.** Corrected exchange rates (one fit at a time) against the published values.

| Block | Model | Published N\* | Corrected N\* [95 % CI] |
|---|---|---:|---:|
| GSS opinions (v3.33) | GLM-5.2 | 24 | 201 [137, 350] |
| | DeepSeek-V4-Flash | ≤ 20 | 73 [55, 98] |
| | Qwen3.5-397B | ≤ 20 | 62 [45, 93] |
| | Gemma-4-31B | ≤ 20 | 26 [20, 37] |
| GSS spending (v3.44) | Qwen-SEA-LION-v5-397B | ≤ 20 | 96 [75, 133] |
| | Qwen3.5-397B | ≤ 20 | 83 [63, 108] |
| | GLM-5.3-Flash | ≤ 20 | 37 [30, 45] |
| | Nemotron-SEA-LION-v4.8 | ≤ 20 | 28 [22, 35] |
| | GLM-5.2, Gemma-4-31B | ≤ 20 | 25 [20, 33], 25 [20, 32] |
| | DeepSeek-V4-Flash, Qwen3.8-27B, Gemma-4-26B | ≤ 20 | ≤ 20 |
| | nine-model ensemble | ≤ 20 | 47 [38, 60] |
| | GPT-6.2 (200) | 26 | 257 [94, 788] |
| ANES 2024 | GLM-5.2 | 152 | 404 [308, 562] |
| | GLM-5.3-Flash | 108 | 329 [254, 446] |
| | DeepSeek-V4-Flash | 72 | 218 [177, 284] |
| | Qwen-SEA-LION-v5-397B | 55 | 170 [126, 242] |
| | Gemma-4-31B, Qwen3.5-397B | 49 | 156 [117, 204], 155 [112, 215] |
| | Nemotron-SEA-LION-v4.8, Qwen3.8-27B | 42, 41 | 126 [94, 169], 123 [94, 162] |
| | Gemma-4-26B | ≤ 20 | 47 [39, 63] |
| | nine-model ensemble | 95 | 299 [221, 414] |
| | GPT-6.2 (800, v3.42a) | 237 | 538 [392, 780] |

Published ANES values are those of `nstar-ci.json` (30 subsamples) where available, otherwise `anes-worth.json`.

**Effect on earlier results.** The comparisons with the full-cohort regression (Sections 5.19, 5.24, 5.26 and 5.29) are unaffected. Seven of nine open models remain worth at most 50 people; the ranking forecast still fails (+0.34 with average ranks; the published −0.28 was undefined because all nine GSS values were tied and is withdrawn); the GPT-6.2 forecast changes from failed to met in part (N\* 257 ≥ 200 by its point estimate, interval 94–788; COH ahead by +0.021 against a forecast margin of < 0.02). The descriptive "minus COH on 50 people" columns are corrected as follows: on GSS opinions a single 50-person regression is behind GLM-5.2 (−0.025 [−0.032, −0.018]) and DeepSeek-V4-Flash (−0.006 [−0.012, −0.001]), level with Qwen3.5-397B and ahead of Gemma-4-31B (+0.023 [+0.012, +0.033]); on ANES all open models but Gemma-4-26B, the ensemble and GPT-6.2 beat it (GPT-6.2 on 800 by −0.069 [−0.077, −0.062]), and GPT-6.2 also beats a single 200-person regression (−0.021 [−0.027, −0.015]). The corrected values are re-analyses of the earlier runs.

### 5.34 A test of the task-dependent exchange rate on new items (v3.51)

The test follows the re-scoring of Section 3.7 of the main paper; code `gss_v351.py`. Twelve GSS 2024 items never used as targets in this project (the 2024 answers to helppoor, helpsick and eqwlth had been read as inputs in v3.34; sensitivity in the main paper, Section 3.7) (helppoor, helpsick, helpblk, eqwlth, affrmact, wrkwayup, confinan, conclerg, xmarsex, premarsx, spanking, letin1a); cohort GSS 2021–22 (per-item non-missing answers); 800 test people from 2024 (`default_rng(5151)`); nine open-weight models through Adaption, 7,200 of 7,200 answers valid. The regression curve is scored one fit at a time (50 fits per size).

**Table 42.** Exchange rate N\* by task (v3.51).

| Model | Individual | Marginal | Partisan gap | Cells |
|---|---:|---:|---:|---:|
| Qwen-SEA-LION-v5-397B | 154 | 33 | 1,390 | 71 |
| Qwen3.5-397B | 147 | 36 | 1,303 | 79 |
| GLM-5.2 | 97 | 28 | 769 | 58 |
| GLM-5.3-Flash | 87 | 28 | 318 | 48 |
| DeepSeek-V4-Flash | 46 | 26 | 102 | 29 |
| Gemma-4-31B | 42 | ≤ 20 | 527 | 35 |
| Nemotron-SEA-LION-v4.8 | 34 | 20 | 275 | 26 |
| Gemma-4-26B | 26 | ≤ 20 | 306 | 21 |
| Qwen3.8-27B | 22 | ≤ 20 | 314 | ≤ 20 |
| nine-model ensemble | 123 | 27 | 627 | 51 |
| cohort marginals P1 | 97 | 936 | ≤ 20 | 83 |

The gap N\* was above the individual N\* for 9 of 9 models and the marginal N\* below it for 9 of 9; the forecast that the individual and gap rankings would differ did not hold (Spearman between individual and gap N\* 0.73 against a forecast below 0.5). The full-cohort regression beat every model in Brier score (+0.056 to +0.123). Values above the largest grid size (800) are interpolated between 800 and the full cohort (6,027 people with a complete persona; each item fitted on those who answered it), so gap N\* above 800 are imprecise. The ordering of tasks generalised to new items; the ranking reversals seen in earlier blocks did not.

### 5.35 A test of the level-corrected exchange rate (v3.52)

Code `gss_v352.py`; twelve further GSS 2024 target items (helpnot, whose 2024 answers had been read as inputs in v3.34, coneduc, contv, pornlaw, sexeduc, racdif1–4, spkmslm, natcity, natenrgy); 800 test people (`default_rng(5353)`); nine models; 192 calls that failed with connection or rate-limit errors were repeated; 7,199 of 7,200 answers valid. The analysis is the level correction of Section 3.7 of the main paper (level from the same N cohort people), the gap rival is the better of the logit and the raw Democrat-minus-Republican difference, and the comparison with the regression is a paired person-bootstrap test at N = 100 (40 subsamples). Results are in Table 4e of the main paper and `gss-v352-results.json`. The level-corrected individual N\* exceeded the partisan-gap N\* for 9 of 9 models and was at least 100 for 9 of 9 (148–611); the level correction at least doubled individual N\* for 7 of 9; and at N = 100 the level-corrected model beat the regression on the same people for 7 of 9 (Qwen3.5-397B and Gemma-4-26B level).

### 5.36 Halfway shrinkage and level correction in ANES (v3.53)

Code `anes_v353.py`; twelve new items: six seven-point self-placements (V241239 services and spending, V241242 defence spending, V241245 government or private health insurance, V241252 guaranteed jobs, V241255 aid to Black people, V241258 environment or business) and six federal-spending summaries (V241263x Social Security, V241266x public schools, V241269x border security, V241272x crime, V241275x welfare, V241281x aid to the poor). The 800 test people and 969 cohort people of v3.41; nine open-weight models through Adaption (7,200 calls; invalid answers 28 for GLM-5.3-Flash, 10 for Nemotron-SEA-LION, 1 for Gemma-4-26B, within the gate). Cells: party (1–3, 4, 5–7) × ideology (1–3, 4 or "haven't thought", 5–7); anchor = the model's mean forecast over all 800 test people in the cell; shrunk forecast = anchor + 1/2 (forecast − anchor). Level correction and rivals at N = 100 as in v3.52, with the best rival chosen on the test answers (which favours the rival). Per-person Brier score, 10,000 person bootstraps (`anes-v353-results.json`).

**Table 43.** v3.53: Brier differences (negative favours the left-hand forecast), 95 % intervals.

| Model | Shrunk − original | Shrunk − cell mean | Level-corrected − logit (N = 100) | Level-corrected − best rival (N = 100) |
|---|---:|---:|---:|---:|
| GLM-5.2 | −0.006 [−0.009, −0.004] | −0.008 [−0.011, −0.006] | −0.022 [−0.028, −0.016] | −0.010 [−0.015, −0.004] |
| Gemma-4-31B | −0.001 [−0.003, +0.001] | −0.008 [−0.010, −0.006] | −0.018 [−0.023, −0.013] | −0.006 [−0.010, −0.001] |
| DeepSeek-V4-Flash | −0.000 [−0.002, +0.001] | −0.005 [−0.007, −0.004] | −0.016 [−0.020, −0.012] | −0.004 [−0.008, −0.000] |
| GLM-5.3-Flash | −0.002 [−0.004, +0.000] | −0.006 [−0.007, −0.004] | −0.016 [−0.020, −0.013] | −0.004 [−0.008, −0.000] |
| Qwen-SEA-LION-v5-397B | −0.002 [−0.004, −0.000] | −0.007 [−0.009, −0.005] | −0.013 [−0.018, −0.009] | −0.001 [−0.006, +0.003] |
| Qwen3.5-397B | −0.005 [−0.007, −0.002] | −0.007 [−0.010, −0.005] | −0.011 [−0.016, −0.005] | +0.002 [−0.004, +0.007] |
| Qwen3.8-27B | −0.005 [−0.006, −0.003] | −0.002 [−0.004, −0.000] | −0.002 [−0.006, +0.001] | +0.010 [+0.006, +0.014] |
| Gemma-4-26B | −0.007 [−0.009, −0.005] | −0.005 [−0.007, −0.002] | +0.001 [−0.006, +0.007] | +0.013 [+0.007, +0.018] |
| Nemotron-SEA-LION-v4.8 | −0.005 [−0.007, −0.004] | −0.002 [−0.004, +0.000] | +0.002 [−0.002, +0.006] | +0.014 [+0.010, +0.018] |
| nine-model ensemble | +0.003 [+0.002, +0.005] | −0.008 [−0.009, −0.006] | −0.023 [−0.027, −0.019] | −0.011 [−0.015, −0.007] |

Halfway shrinkage toward the cell mean beat the original forecast, with the interval below zero, for 6 of 9 models (point estimates 9 of 9), short of the required 7 of 9; it beat the model's own cell mean for 8 of 9. At N = 100 the level-corrected model beat the persona logit for 6 of 9, again short of 7, and the level-corrected ensemble beat the best rival. The three models that did not beat the logit have the highest Brier scores of the nine. Shrinkage hurts the ensemble, whose averaging already removes much of the spread.

### 5.37 Further analyses of 12–13 December 2026

The following analyses use data from earlier blocks; the main paper (Section 3.7) reports their numbers. They are listed here so that the full version is complete.

- **Task-dependent exchange rate** on the three earlier surveys (`task_nstar.py`, `task-nstar-*.json`): individual, marginal, partisan-gap and cell N\*.
- **Re-analysis of v3.51** (`v351_reanalysis.py`, `v351-reanalysis.json`): level-corrected individual N\* and a task-appropriate gap rival.
- **Level correction on the earlier surveys** (`level_opened.py`, `level-opened-*.json`): ANES, GSS spending (v3.44) and GSS opinions (v3.33).
- **Added worth against a rival family** (`v352_added_worth.py`, `v352-added-worth.json`): persona logit, party × ideology logit and the N people's marginals.
- **Inductive level correction** (`gss_v352_cal.py`, `v352-inductive-level.json`): three models queried on 400 further cohort people, offset estimated on N of them (1,200 Adaption calls).
- **Sensitivity without the four items read as inputs in v3.34** (`sens_items.py`, `sens-items-*.json`); the marginal comparison of Section 5.34 was not re-checked.
- **Within-cell matching gain G** with 3 × 3 cells (`g_and_sensitivity.py`) and with exact party and ideology codes, and **scale shrinkage** with a transfer test between v3.51 and v3.52 (`scale_shrink2.py`, `scale-shrink2-*.json`). An earlier script, `scale_shrink.py`, read v3.52 data for both blocks through a shared module and is superseded (erratum in deposit version 3.7).
- **Twin-2K-500 purchase decomposition** (`twin_g.py`, `twin-g-results.json`).
- **Corrected image contrasts** (`genimage_contrast_fix.py`; Appendix B, Table B7c).
- **Shared compression of the level (13 December 2026)**, reported in Section 3.10 of the main paper: compression slopes and cross-model error correlations in all eight test blocks (`shared_bias.py`, `tree_decomp_loader.py`, `shared-bias-*.json`); logit slopes and closeness to earlier GSS waves (`staleness.py`, `staleness-*.json`); structure against level relative to COH (`group_vs_marginal.py`, `group-vs-marginal-*.json`); a calibration curve across items (`calib_curve.py`, `calib-curve-ipipneo.json`); matrix-sampled calibration (`matrix_rectify.py`, `matrix-rectify-ipipneo.json`); and the worth of a model plus a small pilot (`pilot_worth.py`, `pilot-worth-ipipneo.json`). The staleness pattern was weak and is a hypothesis only.
- **Exact error ledger and reader model (13 December 2026)**, reported in Section 3.11 of the main paper: orthogonal decomposition of every predictor's error into offset, compression, item-specific level, boldness and structure deficit, with Grether weights, in all eight test blocks and for all 23 saved IPIP-4 predictors including the personal LoRA (`error_ledger.py`, `ledger_summary.py`, `error-ledger-*.json`; person-level dispersion in `dispersion_ipip4.py`, `dispersion_blocks.py`, `dispersion-*.json`).
- **Mathematical account by line of work (13 December 2026)**, Appendix E: closed-form exchange rate (`nstar_law.py`), gap crossover and PPI++ laws (`survey_laws.py`), prior geometry (`prior_geometry.py`), image pixels, ratings and information chain (`img_math_*.py`, `img-math-*.json`), adapters trained through Adaption (`lora_math_*.py`, `lora-math-*.json`) and the personal LoRA by person (`plora_math_*.py`, `plora-math-*.json`). Per-image pixel features and per-person rows stay outside the repository.

### 5.38 What this paper does not include

A separate, earlier experiment on choosing textual evidence by Big Five groups, including pilots on 208 authors and on the Brockbank corpus, was removed from the repository before commit `4f436ef` and remains in the git history; its conclusions do not carry over to this paper and it is not reported here. Development renders, foils and development notebooks that did not lead to a reported analysis are kept in the repository history without results in the text.

### 5.39 Multilevel rectification on the Big Five item tree (v3.54)

Code `ipipneo_v354.py`; IPIP-NEO (Johnson; OSF tbmh5), 120-item subset, 30 facets × 4 items, two history and two target items per facet; 800 test and 400 calibration people; nine models, 10,800 calls; Gemma-4-26B failed the gate (117 of 800 invalid on test) and is not tested. The analysis was first run on calibration people only and was not changed afterwards. Results in Section 3.9 of the main paper and `ipipneo-v354-results.json`: the facet correction did not beat the global correction (it was worse for 8 of 8 tested models); the multilevel correction did not reach its target (close to the best single correction and better than none for at least 7 of 9 models); and the multilevel-corrected ensemble beat the calibrated facet-score rival (−0.144 [−0.161, −0.128]).


### 5.40 The conservative-noisy reader model (v3.55)

Code `anes_v355.py`; results `anes-v355-results.json`. Items: V241248, V241229, V241234, V241278x, V241284x, V241285, V241290x, V241366x, V241369x, V241372x, V241375x, V241378x of ANES 2024, never named in the project's code before. Gate: all nine models passed (invalid answers 0–19 of 800). Reference: the v3.41 persona logistic regression fitted on the 969 cohort people. Bootstrap: 1,000 resamples of the 800 test people.

| Model | a [95 %] | β [95 %] | b | B | C |
|---|---|---|---:|---:|---:|
| Qwen3.5-397B | 0.40 [0.37, 0.42] | 0.64 [0.62, 0.65] | 0.78 | 0.0035 | 0.046 |
| DeepSeek-V4-Flash | 0.46 [0.44, 0.47] | 0.41 [0.40, 0.42] | 1.26 | 0.0019 | 0.037 |
| GLM-5.2 | 0.58 [0.56, 0.60] | 0.73 [0.72, 0.74] | 0.84 | 0.0019 | 0.022 |
| Gemma-4-31B | 0.41 [0.39, 0.43] | 0.62 [0.61, 0.64] | 0.84 | 0.0017 | 0.044 |
| Qwen3.8-27B | 0.18 [0.16, 0.20] | 0.34 [0.33, 0.35] | 0.77 | 0.0021 | 0.085 |
| GLM-5.3-Flash | 0.47 [0.45, 0.49] | 0.54 [0.52, 0.55] | 0.94 | 0.0002 | 0.035 |
| Gemma-4-26B | 0.47 [0.44, 0.49] | 0.62 [0.60, 0.64] | 0.74 | 0.0050 | 0.036 |
| Nemotron-SEA-LION-120B | 0.28 [0.26, 0.29] | 0.45 [0.43, 0.47] | 0.92 | 0.0003 | 0.066 |
| Qwen-SEA-LION-397B | 0.35 [0.33, 0.37] | 0.59 [0.57, 0.60] | 0.85 | 0.0013 | 0.053 |
| Ensemble (9) | 0.40 [0.38, 0.41] | 0.55 [0.54, 0.56] | 1.11 | 0.0005 | 0.045 |
| COH | 1.01 [0.98, 1.03] | 1.00 | 1.05 | 0.0002 | 0.000 |

All seven predictions of the main paper, Section 3.12, held: upper bounds below 1 for the population slope a and for the evidence weight β relative to COH; an ensemble slope b at least the median single model's, with at most half its B; ensemble compression close to the median single model's; a high cross-model correlation of item-option level errors; group-slope ratios above marginal-slope ratios; and a larger a for the larger model in all but one family. DeepSeek is the one single model with b > 1 (its person deviations are too small rather than too large). Not all of these are informative: the two upper bounds are met by any calibrated forecaster that knows less than the truth, the compression result is an identity (the ensemble's slope is the mean slope) and the ensemble slope result is largely implied by convexity. The informative results are the cross-model correlation, the group-slope ratios and, beyond these predictions, the calibration-direction slopes (median 0.98 on these items) and the over-dispersion of single models (b < 1 for 8 of 9). The Gemma family reversed the size ordering (26B 0.47 against 31B 0.41), as it partly did on the earlier blocks (3 of 5).

### 5.41 A severe test of the corrected account and of a pilot repair (v3.56)

Code `gss_v356.py`; out-of-block parameter `v356-frozen-params.json` (ρ̄ = 0.7501, fixed from v3.55); results `gss-v356-results.json`. Items: natenviy, natcrimy, natdrugy, nataidy, colmslm, pillok, suicide1, polescap, discaff, immcrime, religinf, marblk (GSS 2024; never named in the project's code). 800 test people and a disjoint 400-person pilot pool (`default_rng(5656)`); 10,800 calls; every model passed the gate (0–8 invalid of 1,200). Two-way bootstrap over items and people (1,000).

| Model | a_fwd [95 %] | a_cal [95 %] | b [95 %] | Two-parameter minus level-only repair (n = 50) | λ |
|---|---|---|---|---|---:|
| Qwen3.5-397B | 0.27 [−0.08, 0.56] | 0.57 [−0.16, 1.25] | 0.59 [0.40, 0.81] | −0.0054 [−0.0082, −0.0026] | 0.59 |
| DeepSeek-V4-Flash | 0.42 [0.09, 0.70] | 0.71 [0.10, 1.34] | 0.95 [0.53, 1.28] | +0.0005 [+0.0005, +0.0006] | 1.07 |
| GLM-5.2 | 0.44 [0.26, 0.66] | 1.06 [0.77, 1.32] | 0.79 [0.60, 1.00] | −0.0003 [−0.0014, +0.0009] | 0.81 |
| Gemma-4-31B | 0.18 [−0.00, 0.30] | 0.78 [−0.00, 1.63] | 0.76 [0.56, 0.99] | −0.0006 [−0.0020, +0.0009] | 0.77 |
| Qwen3.8-27B | 0.08 [−0.21, 0.28] | 0.17 [−0.24, 0.95] | 0.61 [0.38, 0.90] | −0.0050 [−0.0075, −0.0028] | 0.61 |
| GLM-5.3-Flash | 0.46 [0.31, 0.64] | 1.04 [0.71, 1.37] | 0.90 [0.52, 1.27] | +0.0002 [−0.0000, +0.0005] | 0.93 |
| Gemma-4-26B | 0.17 [−0.13, 0.43] | 0.34 [−0.23, 1.04] | 0.53 [0.37, 0.72] | −0.0081 [−0.0116, −0.0046] | 0.47 |
| Nemotron-SEA-LION-120B | 0.15 [−0.24, 0.40] | 0.29 [−0.26, 1.19] | 0.62 [0.36, 0.88] | −0.0026 [−0.0051, −0.0001] | 0.56 |
| Qwen-SEA-LION-397B | 0.24 [−0.11, 0.47] | 0.58 [−0.16, 1.51] | 0.66 [0.46, 0.91] | −0.0017 [−0.0039, +0.0005] | 0.65 |
| Ensemble (9) | 0.27 [0.03, 0.43] | 1.01 [0.09, 1.95] | 1.02 [0.76, 1.28] | +0.0003 [+0.0003, +0.0004] | 1.00 |
| COH | 1.02 [0.92, 1.10] | 0.95 [0.86, 1.04] | 0.95 [0.84, 1.05] | — | — |

Brier score of the test people: COH 0.542, persona logit on 50 pilot people 0.616, two-parameter-repaired ensemble 0.582. The person slope b had an upper bound below 1 for most models, the two-parameter-repaired ensemble beat the persona logit on the same 50 pilot people, and level errors stayed correlated across models after each model's linear fit was removed. The median calibration slope of item levels fell outside the predicted range, the ensemble b missed the value predicted from ρ̄, and the two-parameter repair did not beat level-only repair for enough models (main paper, Section 3.13). The pilot repair's gain over level-only tracks 1 − λ, as the ledger predicts (the gain is the boldness term), and is significant for the four models with λ ≤ 0.65.

### 5.42 A language arm (v3.57)

Code `gss_v357.py`; the people and items are those of v3.56, so this is not an independent test. Persona labels, the twelve questions, their options and the instructions were translated into Spanish by the authors (option order and codes unchanged); nine models, 7,200 calls, all passed the gate (0–2 invalid). Two-way bootstrap (1,000).

| Model | b Spanish [95 %] | b English | a_fwd Spanish / English | Brier Spanish / English | Level-error correlation |
|---|---|---:|---|---|---:|
| Qwen3.5-397B | 0.63 [0.46, 0.81] | 0.59 | 0.14 / 0.27 | 0.666 / 0.654 | 0.96 |
| DeepSeek-V4-Flash | 1.14 [0.70, 1.49] | 0.95 | 0.33 / 0.42 | 0.635 / 0.640 | 0.93 |
| GLM-5.2 | 0.75 [0.58, 0.91] | 0.79 | 0.31 / 0.44 | 0.630 / 0.599 | 0.58 |
| Gemma-4-31B | 0.79 [0.60, 0.98] | 0.76 | 0.21 / 0.18 | 0.633 / 0.636 | 0.97 |
| Qwen3.8-27B | 0.66 [0.42, 0.96] | 0.61 | 0.04 / 0.08 | 0.690 / 0.693 | 0.98 |
| GLM-5.3-Flash | 0.92 [0.54, 1.26] | 0.90 | 0.41 / 0.46 | 0.626 / 0.609 | 0.97 |
| Gemma-4-26B | 0.55 [0.26, 0.76] | 0.53 | −0.02 / 0.17 | 0.752 / 0.683 | 0.94 |
| Nemotron-SEA-LION-120B | 0.60 [0.32, 0.89] | 0.62 | −0.01 / 0.15 | 0.716 / 0.683 | 0.98 |
| Qwen-SEA-LION-397B | 0.65 [0.46, 0.85] | 0.66 | 0.14 / 0.24 | 0.661 / 0.647 | 0.97 |

In Spanish too, b had an upper bound below 1 for most models, and the item-level errors correlated across the two languages. In Spanish the models carried even less information about the item levels (lower a_fwd for eight of nine) and most were slightly less accurate; the over-dispersion and the identity of the item errors did not depend on the language.

### 5.43 Independent language transfer and the exponent law (v3.58, v3.58b)

γ per model was fixed from earlier blocks (`v358b-frozen-gamma.json`); results are in `gss-v358-results.json` and `gss-v358b-results.json`. Items: immjobs, adoptus, colrac, suicide2, suicide4, polmurdr, teensex, natspacy, natfarey, nateducy, natarmsy, marasian (GSS 2024, never named in the project's code); 800 people (`default_rng(5858)`; a fresh random draw, 572 of whom had answered other items in earlier blocks); nine models asked in English and Spanish (14,400 calls; all passed the gate in both languages).

| Model | b English [95 %] | b Spanish [95 %] | Level-error correlation EN–ES | γ fixed | γ on v3.58 | Law MSE / constant MSE |
|---|---|---|---:|---:|---:|---|
| Qwen3.5-397B | 0.59 [0.38, 0.81] | 0.48 [0.25, 0.68] | 0.79 | 0.66 | 0.73 | 0.197 / 0.220 |
| DeepSeek-V4-Flash | 0.88 [0.46, 1.26] | 0.96 [0.60, 1.30] | 0.89 | 0.93 | 0.91 | 0.632 / 0.527 |
| GLM-5.2 | 0.67 [0.42, 0.88] | 0.63 [0.40, 0.86] | 0.81 | 0.76 | 0.79 | 0.160 / 0.161 |
| Gemma-4-31B | 0.69 [0.51, 0.87] | 0.67 [0.49, 0.86] | 0.99 | 0.76 | 0.81 | 0.165 / 0.166 |
| Qwen3.8-27B | 0.67 [0.53, 0.86] | 0.66 [0.46, 0.87] | 0.97 | 0.73 | 0.70 | 0.285 / 0.422 |
| GLM-5.3-Flash | 0.68 [0.39, 0.99] | 0.69 [0.43, 0.95] | 0.91 | 0.88 | 0.85 | 0.273 / 0.312 |
| Gemma-4-26B | 0.58 [0.45, 0.74] | 0.51 [0.28, 0.68] | 0.95 | 0.65 | 0.81 | 0.465 / 0.425 |
| Nemotron-SEA-LION-120B | 0.45 [0.21, 0.68] | 0.35 [0.06, 0.61] | 0.98 | 0.71 | 0.78 | 1.382 / 1.571 |
| Qwen-SEA-LION-397B | 0.68 [0.49, 0.90] | 0.49 [0.21, 0.75] | 0.81 | 0.75 | 0.76 | 0.182 / 0.265 |

In both languages b had an upper bound below 1 for most models; item-level errors correlated across languages and, after each model's linear fit, across models; the fixed exponent law beat a fixed constant for most models; and the nine-model average had a larger γ than the median single model. The exponent law is withdrawn as an identity, and these last two results are weak (main paper Section 3.14). The law's advantage over the constant is large for four models and negligible for GLM-5.2 and Gemma-4-31B (0.160 against 0.161, 0.165 against 0.166); it loses for DeepSeek and Gemma-4-26B. The nine-model average had γ = 1.03 on these items.

### 5.44 Hierarchical miscalibration and two-level recalibration (v3.59)

Code `gss_v359.py`; results `gss-v359-results.json`; twelve new items (nathealy, natracey, natcityy, marhisp, marwht, workblks, workwhts, relpersn, sprtprsn, fear, parsol, goodlife). Test: all 149 GSS 2024 respondents never used in an earlier block plus 651 others; pilot pool 400; 10,800 calls; every model passed the gate with no invalid answer.

| Model | b_G | b_I [95 %] | b_I − b_G [95 %] | b_I (149 never used) | Two-level minus level-only | Two-level minus one-factor |
|---|---:|---|---|---:|---|---|
| Qwen3.5-397B | 0.70 | 0.71 [0.43, 0.86] | [−0.23, 0.29] | 0.69 | +0.0013 [−0.0006, +0.0031] | +0.0003 [+0.0000, +0.0005] |
| DeepSeek-V4-Flash | 2.77 | 1.01 [0.30, 1.51] | [−2.82, −0.31] | 0.68 | −0.0004 [−0.0006, −0.0001] | +0.0004 [+0.0001, +0.0008] |
| GLM-5.2 | 0.88 | 0.71 [0.48, 0.84] | [−0.39, 0.19] | 0.65 | +0.0008 [−0.0011, +0.0027] | +0.0004 [+0.0003, +0.0005] |
| Gemma-4-31B | 0.80 | 0.67 [0.31, 0.86] | [−0.52, 0.23] | 0.59 | +0.0003 [−0.0014, +0.0019] | +0.0003 [+0.0002, +0.0004] |
| Qwen3.8-27B | 0.89 | 0.70 [0.34, 0.90] | [−0.46, 0.13] | 0.68 | +0.0011 [−0.0002, +0.0024] | +0.0003 [+0.0002, +0.0004] |
| GLM-5.3-Flash | 1.49 | 0.93 [0.44, 1.18] | [−1.14, 0.23] | 0.98 | +0.0013 [+0.0008, +0.0019] | +0.0005 [−0.0000, +0.0010] |
| Gemma-4-26B | 0.67 | 0.54 [0.27, 0.76] | [−0.39, 0.15] | 0.47 | −0.0012 [−0.0041, +0.0017] | +0.0005 [+0.0003, +0.0008] |
| Nemotron-SEA-LION-120B | 1.02 | 0.59 [0.24, 0.80] | [−0.85, 0.10] | 0.60 | −0.0009 [−0.0033, +0.0015] | +0.0004 [+0.0002, +0.0007] |
| Qwen-SEA-LION-397B | 0.80 | 0.73 [0.41, 0.89] | [−0.34, 0.23] | 0.70 | +0.0015 [−0.0001, +0.0030] | +0.0004 [+0.0004, +0.0005] |
| Ensemble (9) | 1.06 | 1.04 [0.81, 1.20] | [−0.28, 0.41] | 0.97 | +0.0011 [+0.0009, +0.0014] | +0.0003 [+0.0001, +0.0005] |
| COH | 0.98 | 0.96 [0.79, 1.07] | [−0.24, 0.19] | 0.88 | — | — |

Rivals on the same 50 pilot people (means over 40 draws): persona logit 0.683, political ridge 0.687; two-level-repaired ensemble 0.641; full-cohort regression 0.601. The within-group slope b_I had an upper bound below 1 for most models; the pilot's b_I correctly indicated whether personalisation helps on the test people; and the two-level-repaired ensemble beat the better of the persona logit and the political ridge on the same 50 people. b_I was reliably below b_G for only one model, and two-level recalibration beat level-only repair for only one model and one-factor recalibration for none. Personalisation helped in every pilot draw for every model, and the pilot predicted it in 62–97 % of draws, so the pilot check tested only the side of the threshold above one half.

### 5.45 Shared readings, monoculture and the lens model (v3.60, v3.60b)

Code `anes_v360.py` and `anes_v360b.py`; results `anes-v360-results.json` and `anes-v360b-results.json`; twelve new ANES items (V241230, V241231, V241232, V241233, V241235, V241291, V241314, V241315, V241335, V241345, V241303, V241324). 800 test and 969 cohort people as v3.41; 7,200 calls; every model passed the gate with no invalid answer.

Agreement of person-level deviations (people answering all twelve items): model–model median 0.73, model–COH 0.61, model–answers 0.24, COH–answers 0.33. Per-person Brier correlation: model–model 0.70, model–COH 0.61. Within-group slopes b_I [95 %]: Qwen3.5-397B 0.44 [0.27, 0.61], DeepSeek-V4-Flash 0.49 [0.30, 0.70], GLM-5.2 0.52 [0.30, 0.72], Gemma-4-31B 0.74 [0.53, 0.97], Qwen3.8-27B 0.47 [0.28, 0.71], GLM-5.3-Flash 0.53 [0.29, 0.82], Gemma-4-26B 0.37 [0.19, 0.63], Nemotron-SEA-LION-120B 0.39 [0.22, 0.59], Qwen-SEA-LION-397B 0.55 [0.37, 0.76]; COH 0.70.

| Model | R_e (cohort) | R_s | G | C | Judge, held-out | Linear model of judge, held-out |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-397B | 0.255 | 0.851 | 0.471 | 0.009 | 0.212 | 0.228 |
| DeepSeek-V4-Flash | 0.255 | 0.690 | 0.390 | 0.011 | 0.148 | 0.172 |
| GLM-5.2 | 0.255 | 0.842 | 0.443 | 0.016 | 0.206 | 0.215 |
| Gemma-4-31B | 0.255 | 0.785 | 0.516 | 0.031 | 0.219 | 0.230 |
| Qwen3.8-27B | 0.255 | 0.722 | 0.371 | 0.016 | 0.150 | 0.165 |
| GLM-5.3-Flash | 0.255 | 0.739 | 0.458 | 0.009 | 0.180 | 0.211 |
| Gemma-4-26B | 0.255 | 0.811 | 0.458 | 0.015 | 0.190 | 0.206 |
| Nemotron-SEA-LION-120B | 0.256 | 0.770 | 0.374 | 0.003 | 0.149 | 0.174 |
| Qwen-SEA-LION-397B | 0.255 | 0.874 | 0.473 | 0.017 | 0.223 | 0.232 |
| Ensemble (9) | 0.255 | 0.939 | 0.508 | 0.033 | 0.243 | 0.239 |

Models agreed with each other more than with COH, in person-level deviations and in per-person Brier, and far more than with the answers; the cross-validated Procrustes gain was small for every model; b_I had an upper bound below 1 for every model, but below one half for none; in the lens model C was near zero for every model, and the held-out linear model of each judge beat the judge for every single model. The ensemble, which is already nearly linear in the cues (R_s 0.94), is not improved by its linear model.


### 5.46 A fixed personalisation weight and difficulty-adjusted monoculture (v3.61)

Code `anes_v361.py` and `jepa_text.py`; results `anes-v361-results.json`; twelve new ANES items (V241322x, V241350x, V241353x, V241389x, V241392x, V241395x, V241400x, V241403x, V241406x, V241409x, V241412x, V241338x). 800 test and 969 cohort people as v3.41; 7,200 calls. Gemma-4-26B (44 invalid answers) and Nemotron-SEA-LION-120B (45) failed the 5 % gate, so T = 7. The weight t = 0.6 was fixed from the 99 earlier model-blocks (Proposition 15's window held for 91).

| Model | Brier F | Brier B (group) | Brier F_0.6 | F_0.6 − F [95 %] | F_0.6 − B [95 %] | b_I |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-397B | 0.8169 | 0.8144 | 0.8115 | -0.0055 [-0.0097, -0.0022] | -0.0029 [-0.0075, +0.0026] | 0.43 |
| DeepSeek-V4-Flash | 0.8025 | 0.8018 | 0.7989 | -0.0035 [-0.0063, -0.0010] | -0.0029 [-0.0064, +0.0005] | 0.48 |
| GLM-5.2 | 0.7807 | 0.7853 | 0.7771 | -0.0036 [-0.0063, -0.0010] | -0.0083 [-0.0123, -0.0040] | 0.60 |
| Gemma-4-31B | 0.8078 | 0.8126 | 0.8061 | -0.0018 [-0.0039, +0.0003] | -0.0065 [-0.0096, -0.0034] | 0.65 |
| Qwen3.8-27B | 0.8458 | 0.8420 | 0.8399 | -0.0059 [-0.0084, -0.0035] | -0.0021 [-0.0054, +0.0010] | 0.39 |
| GLM-5.3-Flash | 0.7877 | 0.7937 | 0.7871 | -0.0006 [-0.0027, +0.0014] | -0.0066 [-0.0097, -0.0036] | 0.74 |
| Qwen-SEA-LION-397B | 0.8035 | 0.8031 | 0.8001 | -0.0034 [-0.0060, -0.0008] | -0.0030 [-0.0067, +0.0007] | 0.48 |

COH Brier 0.6849, cohort shares 0.7692; b_I of COH 0.79. Difficulty-adjusted monoculture (per-person Brier): partial correlation given the shares' loss 0.79 model–model against 0.64 model–COH; excess loss 0.84 against 0.48; raw 0.80 against 0.63. The embedding-regression readers (a fixed pretrained encoder of the persona text, a ridge map to the embedding of the chosen option fitted on the cohort, softmax over options; bge-small and Qwen3.5-2B) did not beat the cohort shares (Brier 0.7752 and 0.8432); their within-group slopes of 2.1 and 24.9 reflect forecasts that barely vary across people, so their two comparisons with the models are met only degenerately and carry no information. These readers are latent regressions, not JEPAs in the sense of Section 8.

The partially personalised forecast beat the personalised forecast F for 5 of 7 models but the group forecast B for only 3 of 7, although it beat both in point estimate for all 7; difficulty-adjusted monoculture held on both the partial and the excess-loss measure; the embedding-regression readers did not beat the cohort shares, and their remaining comparisons are uninformative.

### 5.47 Do caption-trained text JEPAs read people like the models or like the answers? (v3.61c; failed for the good-view arm)

Three BERT-S encoders were trained by us with the authors' code (`galilai-group/prh-proof`, commit 5f66089) on Flickr30k captions only, identical except for the objective: a good-view JEPA (another caption of the same image as the view), a bad-view JEPA (spans of one caption) and next-token prediction; batch 128 (the 24 GB GPU could not hold 256), 200 epochs, lr 5e-4. Persona texts (91–117 tokens) were embedded locally line by line (each line under the 64-token window) and averaged. Mutual 10-NN alignment over the 765 people answering all twelve items (chance 0.013):

| Reader | with answers | with COH | with the LLM consensus |
|---|---:|---:|---:|
| J-good | 0.012 | 0.012 | 0.012 |
| J-bad | 0.025 | 0.110 | 0.058 |
| NTP | 0.024 | 0.161 | 0.085 |
| bge | 0.027 | 0.134 | 0.081 |
| qwen2b | 0.021 | 0.163 | 0.083 |

The good-view encoder had collapsed: its output varied across inputs by 5 × 10⁻⁶ of its norm, on persona texts and on Flickr captions alike, so it sits at chance everywhere. Its comparisons with the next-token twin and with the bad-view JEPA therefore fail as run but test nothing about good views; the predicted shift from the consensus toward the answers is met only because the collapsed reader scores zero on both contrasts; and every working text reader, including encoders that never saw a survey, places people far closer to the language models' consensus and to the persona regression than to their own answers. Section 5.48 retrains the three arms (v3.61e) with the authors' anti-collapse recipe (lr 1e-4, gradient clipping 1.0) under a collapse gate.


### 5.48 The JEPA test with non-collapsed encoders (v3.61e)

The three arms were retrained identically with `--lr 1e-4 --clip 1.0` (batch 128, 200 epochs, seed 0) on two RTX 4090 servers; all passed the collapse gate (relative spread of 500 Flickr validation-caption embeddings 0.86, 0.84 and 0.97, threshold 0.001). Persona texts were embedded locally line by line; results are in `anes-v361e-results.json`. Mutual 10-NN (765 people, chance 0.013):

| Reader | with answers | with COH | with the LLM consensus |
|---|---:|---:|---:|
| J-good | 0.025 | 0.121 | 0.065 |
| J-bad | 0.020 | 0.107 | 0.050 |
| NTP | 0.024 | 0.162 | 0.082 |
| bge | 0.027 | 0.134 | 0.081 |
| qwen2b | 0.021 | 0.163 | 0.083 |

Good views did not align people with their answers more than next-token prediction did (+0.0017 [-0.0010, 0.0062]); they did more than bad views (+0.0055 [0.0011, 0.0085]); and relative to next-token they shifted alignment from the consensus toward the answers (+0.0186 [0.0113, 0.0248]), mostly through lower alignment with the consensus. All five readers aligned with the LLM consensus more than with the answers. Reader–reader alignment: J-good with J-bad 0.33, with next-token 0.30, with bge 0.22, with Qwen-2B 0.17.

**Two further checks that did not hold (2026-12-15).** (i) An effective number of independent forecasters from per-person excess Brier (1.47 for nine models on v3.60, 1.20 for seven on v3.61; `eff_n.py`) is an algebraic restatement of the difficulty-adjusted error correlations of Section 5.46 and depends on the difficulty adjustment (1.4–1.8; 1.2–1.5); it is a near-tautology, and the "one regression equals eight models" reading is invalid. (ii) On the three ANES blocks the models' level errors pointed toward Republican answers because Democrats were predicted as less Democratic than they were (`partisan_lean*.py`); a prediction for the GSS blocks (|eD| > |eR| for most models) failed (2 of 9 and 1 of 9; there Republicans were moderated), so the asymmetry is a property of the item sets, and what remains is the known damping of group contrasts.
