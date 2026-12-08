<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# T5 / R3: adapters on test IPIP‑4 — exploration

> **Exploration on the open test IPIP‑4; H11 verdicts — only on IPIP‑5.** The IPIP‑4 test has been open since R2–R7, so the numbers below are not confirmation and do not change thresholds. Negative results are preserved. Predictions for IPIP‑5 from the same files are only hashed (IPIP‑5 targets were not loaded).

Script: `adapter_identity_t5_analyze.py` (sha256 `af47dff6f56f4925…`). Generated 2026-12-06 01:23:34. Protocol T5 v1.0, plan v3 §3, v3.2, v3.4 (DRAFT), v3.5.

## Pipeline checks

| Check | Expected | Obtained | OK |
|---|---|---|---|
| history_cols_match_load_ipip | true | True | yes |
| statements_match | true | True | yes |
| test4_real_equals_test_all50 | true | True | yes |
| train_real_equals_train0_399_all50 | true | True | yes |
| test4_perms_equal_r7_rng1974 | true | True | yes |
| test4_perms_nonhistory_cols_untouched | true | True | yes |
| P4 = audit.predict (max |Δ|) | 0 | 0.00e+00 | yes |
| α P4‑CV by CV on training people | 300 / 300 | 300 / 300 | yes |
| MSE(P4), 1,600 people | 1.3155 (R6/R7) | 1.315537 | yes |
| C(P4), partition 8149 | 0.0902 (R6/R7) | 0.090238 | yes |
| C̄(P4), 50 partitions | 0.0936 (v3.4) | 0.093621 | yes |
| MSE(P4‑CV) | 1.3116 (v3.4/R7) | 1.311583 | yes |
| S1(P4), registered | −0.0372 (v3.4) | -0.037233 | yes |
| S1c_LOO(P4), calibration | −0.0002 (v3.4) | -0.000156 | yes |
| L/D(P4) as in R7 | -1.16e-05 / -0.08607 | -1.16e-05 / -0.08607 | yes |
| r profile (P4) as in R7 | 0.32949 | 0.32949 | yes |
| Δ(P4‑CV − P4) | −0.0040 [−0.0061; −0.0018] | -0.0040 [-0.0061, -0.0018] | yes |
| r3-4b-base: sha256 probs = scorer record | true | True | yes |
| r3-4b-base: inputs sha256 = scorer record | true | True | yes |
| r3-4b-base: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 4.8e-08 | yes |
| r3-4b-base: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| r3-4b-base: C̃ directly − k·C (A3) | ≈ 0 | 0.0e+00 | yes |
| r3-4b-base: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| r3-4b-base: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-27b-perm: sha256 probs = scorer record | true | True | yes |
| t5-27b-perm: inputs sha256 = scorer record | true | True | yes |
| t5-27b-perm: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 4.8e-08 | yes |
| t5-27b-perm: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-27b-perm: C̃ directly − k·C (A3) | ≈ 0 | 3.5e-18 | yes |
| t5-27b-perm: L + D − (MSE − MSE(P1)) | ≈ 0 | 8.9e-16 | yes |
| t5-27b-perm: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-27b-real: sha256 probs = scorer record | true | True | yes |
| t5-27b-real: inputs sha256 = scorer log | true | True | yes |
| t5-27b-real: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 4.8e-08 | yes |
| t5-27b-real: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-27b-real: C̃ directly − k·C (A3) | ≈ 0 | 0.0e+00 | yes |
| t5-27b-real: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-27b-real: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-2b-perm: sha256 probs = scorer log | true | True | yes |
| t5-2b-perm: inputs sha256 = scorer log | true | True | yes |
| t5-2b-perm: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-2b-perm: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-2b-perm: C̃ directly − k·C (A3) | ≈ 0 | 6.1e-18 | yes |
| t5-2b-perm: L + D − (MSE − MSE(P1)) | ≈ 0 | 8.9e-16 | yes |
| t5-2b-perm: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-2b-real: sha256 probs = scorer log | true | True | yes |
| t5-2b-real: inputs sha256 = scorer log | true | True | yes |
| t5-2b-real: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-2b-real: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-2b-real: C̃ directly − k·C (A3) | ≈ 0 | 1.4e-17 | yes |
| t5-2b-real: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-2b-real: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-4b-perm: sha256 probs = scorer log | true | True | yes |
| t5-4b-perm: inputs sha256 = scorer log | true | True | yes |
| t5-4b-perm: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-4b-perm: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-4b-perm: C̃ directly − k·C (A3) | ≈ 0 | 1.6e-19 | yes |
| t5-4b-perm: L + D − (MSE − MSE(P1)) | ≈ 0 | 8.9e-16 | yes |
| t5-4b-perm: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-4b-real: sha256 probs = scorer log | true | True | yes |
| t5-4b-real: inputs sha256 = scorer log | true | True | yes |
| t5-4b-real: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-4b-real: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-4b-real: C̃ directly − k·C (A3) | ≈ 0 | 1.4e-17 | yes |
| t5-4b-real: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-4b-real: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-9b-perm: sha256 probs = scorer log | true | True | yes |
| t5-9b-perm: inputs sha256 = scorer log | true | True | yes |
| t5-9b-perm: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-9b-perm: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-9b-perm: C̃ directly − k·C (A3) | ≈ 0 | 7.8e-18 | confirmed |
| t5-9b-perm: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | confirmed |
| t5-9b-perm: C(8149) = first of 50 partitions | equal | 0.0e+00 | confirmed |
| t5-9b-real: sha256 probs = scorer record | true | True | confirmed |
| t5-9b-real: inputs sha256 = scorer record | true | True | confirmed |
| t5-9b-real: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | confirmed |
| t5-9b-real: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | confirmed |
| t5-9b-real: C̃ directly − k·C (A3) | ≈ 0 | 3.5e-17 | confirmed |
| t5-9b-real: L + D − (MSE − MSE(P1)) | ≈ 0 | 8.9e-16 | confirmed |
| t5-9b-real: C(8149) = first of 50 partitions | equal | 0.0e+00 | confirmed |
| t5-9b-rep: sha256 probs = scorer record | true | True | confirmed |
| t5-9b-rep: inputs sha256 = scorer record | true | True | confirmed |
| t5-9b-rep: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | confirmed |
| t5-9b-rep: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | confirmed |
| t5-9b-rep: C̃ directly − k·C (A3) | ≈ 0 | 6.9e-18 | confirmed |
| t5-9b-rep: L + D − (MSE − MSE(P1)) | ≈ 0 | 1.1e-16 | confirmed |
| t5-9b-rep: C(8149) = first of 50 partitions | equal | 0.0e+00 | confirmed |
| t5-auto-9b-full: sha256 probs = scorer record | true | True | confirmed |
| t5-auto-9b-full: inputs sha256 = scorer record | true | True | confirmed |
| t5-auto-9b-full: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | confirmed |
| t5-auto-9b-full: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | confirmed |
| t5-auto-9b-full: C̃ directly − k·C (A3) | ≈ 0 | 1.4e-17 | confirmed |
| t5-auto-9b-full: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | confirmed |
| t5-auto-9b-full: C(8149) = first of 50 partitions | equal | 0.0e+00 | confirmed |
| t5-auto-9b: sha256 probs = scorer record | true | True | confirmed |
| t5-auto-9b: inputs sha256 = scorer record | true | True | confirmed |
| t5-auto-9b: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | confirmed |
| t5-auto-9b: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | confirmed |
| t5-auto-9b: C̃ directly − k·C (A3) | ≈ 0 | 1.4e-17 | confirmed |
| t5-auto-9b: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | confirmed |
| t5-auto-9b: C(8149) = first of 50 partitions | equal | 0.0e+00 | confirmed |
| t5-bs-4b: sha256 probs = scorer record | true | True | confirmed |
| t5-bs-4b: inputs sha256 = scorer record | true | True | confirmed |
| t5-bs-4b: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | confirmed |
| t5-bs-4b: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | confirmed |
| t5-bs-4b: C̃ directly − k·C (A3) | ≈ 0 | 1.4e-17 | confirmed |
| t5-bs-4b: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | confirmed |
| t5-bs-4b: C(8149) = first of 50 partitions | equal | 0.0e+00 | confirmed |
| t5-bs-9b: sha256 probs = scorer record | true | True | yes |
| t5-bs-9b: inputs sha256 = scorer record | true | True | yes |
| t5-bs-9b: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-bs-9b: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-bs-9b: C̃ directly − k·C (A3) | ≈ 0 | 1.4e-17 | yes |
| t5-bs-9b: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-bs-9b: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-g4b: sha256 probs = scorer record | true | True | yes |
| t5-g4b: inputs sha256 = scorer record | true | True | yes |
| t5-g4b: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 4.5e-08 | yes |
| t5-g4b: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-g4b: C̃ directly − k·C (A3) | ≈ 0 | 6.9e-18 | yes |
| t5-g4b: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-g4b: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-hp-9b: sha256 probs = scorer record | true | True | yes |
| t5-hp-9b: inputs sha256 = scorer record | true | True | yes |
| t5-hp-9b: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.0e-08 | yes |
| t5-hp-9b: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-hp-9b: C̃ directly − k·C (A3) | ≈ 0 | 0.0e+00 | yes |
| t5-hp-9b: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-hp-9b: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |
| t5-oss20b: sha256 probs = scorer record | true | True | yes |
| t5-oss20b: inputs sha256 = scorer record | true | True | yes |
| t5-oss20b: probabilities normalized (max |Σp − 1|) | < 1e‑4 | 5.2e-08 | yes |
| t5-oss20b: non-finite expectations (test/train) | 0 / 0 | 0 / 0 | yes |
| t5-oss20b: C̃ directly − k·C (A3) | ≈ 0 | 1.0e-17 | yes |
| t5-oss20b: L + D − (MSE − MSE(P1)) | ≈ 0 | 0.0e+00 | yes |
| t5-oss20b: C(8149) = first of 50 partitions | equal | 0.0e+00 | yes |

## Models (target C, 2 histories × 10 items)

Δ — MSE(X) − MSE(reference), 95 % CI of paired bootstrap of people (10,000, seed 42). C — partition 8149 (pair bootstrap); C̃ = k·C; C̃̄ = k·C̄ over 50 partitions, 95 % CI of decomposition (v3.4). k = SD(P4, cross-fit, training people 0–399) / SD(X, training people 0–399).

| Model | n | tolerance | MSE | Δ vs P4 [95 % CI] | Δ vs P4‑CV [95 % CI] | C (8149) | k | C̃ (8149) [95 %] | C̃̄ (50) [95 %] |
|---|---|---|---|---|---|---|---|---|---|
| P1_item_mean (n1600) | 1600 | — | 1.4016 | 0.0861 [0.0673; 0.1047] | — | 0 | — | 0 | 0 |
| P4_item_ridge (n1600) | 1600 | — | 1.3155 | 0.0000 [0.0000; 0.0000] | 0.0040 [0.0018; 0.0061] | 0.0902 | 1.000 | 0.0902 [0.0704; 0.1110] | 0.0936 [0.0817; 0.1055] |
| P4CV_ridge (n1600) | 1,600 | — | 1.3116 | -0.0040 [-0.0061; -0.0018] | 0.0000 [0.0000; 0.0000] | 0.0774 | 1.154 | 0.0893 [0.0699; 0.1095] | 0.0923 [0.0808; 0.1038] |
| P1_item_mean (n800) | 800 | — | 1.3864 | 0.0866 [0.0600; 0.1131] | — | 0 | — | 0 | 0 |
| P4_item_ridge (n800) | 800 | — | 1.2997 | 0.0000 [0.0000; 0.0000] | 0.0041 [0.0010; 0.0072] | 0.0952 | 1.000 | 0.0952 [0.0668; 0.1256] | 0.0919 [0.0702; 0.1136] |
| P4CV_ridge (n800) | 800 | — | 1.2957 | -0.0041 [-0.0072; -0.0010] | 0.0000 [0.0000; 0.0000] | 0.0820 | 1.154 | 0.0947 [0.0668; 0.1245] | 0.0916 [0.0701; 0.1131] |
| P1_item_mean (n400) | 400 | — | 1.4150 | 0.0851 [0.0455; 0.1264] | — | 0 | — | 0 | 0 |
| P4_item_ridge (n400) | 400 | — | 1.3298 | 0.0000 [0.0000; 0.0000] | 0.0042 [-0.0005; 0.0088] | 0.0753 | 1.000 | 0.0753 [0.0353; 0.1178] | 0.0966 [0.0691; 0.1242] |
| P4CV_ridge (n400) | 400 | — | 1.3257 | -0.0042 [-0.0088; 0.0005] | 0.0000 [0.0000; 0.0000] | 0.0662 | 1.154 | 0.0764 [0.0371; 0.1183] | 0.0970 [0.0701; 0.1240] |
| **r3-4b-base** | 1,600 | yes | 1.3726 | 0.0571 [0.0429; 0.0710] | 0.0610 [0.0487; 0.0735] | 0.0151 | 1.550 | 0.0234 [0.0172; 0.0297] | 0.0222 [0.0181; 0.0264] |
| **t5-27b-perm** | 800 | yes | 1.3395 | 0.0397 [0.0199; 0.0595] | 0.0438 [0.0265; 0.0613] | 0.0092 | 1.843 | 0.0169 [0.0096; 0.0243] | 0.0167 [0.0115; 0.0220] |
| **t5-27b-real** | 800 | yes | 1.3055 | 0.0057 [-0.0076; 0.0188] | 0.0098 [-0.0017; 0.0210] | 0.0641 | 1.273 | 0.0816 [0.0572; 0.1071] | 0.0800 [0.0602; 0.0999] |
| **t5-2b-perm** | 1,600 | yes | 1.3681 | 0.0525 [0.0380; 0.0671] | 0.0565 [0.0437; 0.0693] | 0.0014 | 1.775 | 0.0026 [-0.0009; 0.0060] | 0.0034 [0.0010; 0.0058] |
| **t5-2b-real** | 1,600 | yes | 1.3390 | 0.0235 [0.0136; 0.0335] | 0.0274 [0.0189; 0.0360] | 0.0425 | 1.295 | 0.0550 [0.0425; 0.0679] | 0.0553 [0.0479; 0.0628] |
| **t5-4b-perm** | 1,600 | yes | 1.3688 | 0.0533 [0.0390; 0.0677] | 0.0572 [0.0446; 0.0699] | 0.0001 | 1.881 | 0.0003 [-0.0043; 0.0049] | -0.0001 [-0.0038; 0.0036] |
| **t5-4b-real** | 1,600 | yes | 1.3412 | 0.0256 [0.0148; 0.0366] | 0.0296 [0.0202; 0.0389] | 0.0319 | 1.435 | 0.0457 [0.0354; 0.0565] | 0.0460 [0.0410; 0.0510] |
| **t5-9b-perm** | 1,600 | yes | 1.3644 | 0.0489 [0.0341; 0.0637] | 0.0529 [0.0399; 0.0659] | 0.0011 | 1.910 | 0.0021 [-0.0026; 0.0067] | 0.0012 [-0.0023; 0.0047] |
| **t5-9b-real** | 1,600 | yes | 1.3370 | 0.0215 [0.0119; 0.0311] | 0.0254 [0.0172; 0.0335] | 0.0450 | 1.297 | 0.0584 [0.0444; 0.0727] | 0.0638 [0.0550; 0.0725] |
| **t5-9b-rep** | 1,600 | yes | 1.3433 | 0.0278 [0.0181; 0.0375] | 0.0317 [0.0231; 0.0402] | 0.0457 | 1.249 | 0.0570 [0.0427; 0.0717] | 0.0613 [0.0529; 0.0697] |
| **t5-auto-9b-full** | 1,600 | yes | 1.3247 | 0.0092 [0.0002; 0.0180] | 0.0131 [0.0043; 0.0219] | 0.0810 | 1.016 | 0.0823 [0.0620; 0.1030] | 0.0872 [0.0746; 0.0998] |
| **t5-auto-9b** | 400 | yes | 1.3270 | -0.0028 [-0.0230; 0.0165] | 0.0013 [-0.0190; 0.0203] | 0.0685 | 1.017 | 0.0697 [0.0292; 0.1122] | 0.0952 [0.0694; 0.1209] |
| **t5-bs-4b** | 400 | yes | 1.3556 | 0.0258 [0.0028; 0.0485] | 0.0299 [0.0088; 0.0502] | 0.0366 | 1.282 | 0.0470 [0.0243; 0.0709] | 0.0490 [0.0328; 0.0651] |
| **t5-bs-9b** | 400 | yes | 1.3427 | 0.0129 [-0.0074; 0.0333] | 0.0170 [-0.0022; 0.0356] | 0.0541 | 1.213 | 0.0656 [0.0353; 0.0972] | 0.0720 [0.0494; 0.0946] |
| **t5-g4b** | 400 | yes | 1.3819 | 0.0521 [0.0261; 0.0779] | 0.0562 [0.0329; 0.0791] | 0.0311 | 1.525 | 0.0475 [0.0288; 0.0675] | 0.0440 [0.0298; 0.0582] |
| **t5-hp-9b** | 400 | yes | 1.4031 | 0.0732 [0.0405; 0.1051] | 0.0774 [0.0428; 0.1110] | 0.0945 | 0.706 | 0.0667 [0.0222; 0.1122] | 0.0960 [0.0620; 0.1300] |
| **t5-oss20b** | 400 | yes | 1.4726 | 0.1428 [0.1041; 0.1807] | 0.1469 [0.1112; 0.1820] | 0.0102 | 2.254 | 0.0230 [0.0076; 0.0386] | 0.0260 [0.0146; 0.0374] |

### MSE decomposition, S1 and descriptive metrics

L/D: main option — level correction using the same 400 training people (X − (m_j(X) − ȳ_j)), P1 — mean over 2,000; for P4/P4‑CV — as in R7 (cross-fit on 2,000). S1 — registered R4; S1p/S1c — v3.4 (DRAFT), 95 % CI of total variance (people + 1.000 bootstraps of training people). Verdict R4 — by S1p.

| Model | L (level) [95 %] | D (deviations) [95 %] | S1 (R4) [95 % people] | S1c (LOO) [95 % total] | S1p [95 % total] | verdict R4 by S1p | option precision | R² de-centered | profile r |
|---|---|---|---|---|---|---|---|---|---|
| P4_item_ridge (n1600) | -0.0000 [-0.0000; 0.0000] | -0.0861 [-0.1047; -0.0673] | -0.0372 [-0.0570; -0.0173] | -0.0002 [-0.0273; 0.0270] | — | not determined (X = P4) | 0.304 | 0.059 | 0.329 |
| P4CV_ridge (n1600) | -0.0000 [-0.0000; 0.0000] | -0.0900 [-0.1070; -0.0731] | -0.0355 [-0.0553; -0.0152] | 0.0016 [-0.0258; 0.0289] | 0.0289 [0.0035; 0.0542] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.300 | 0.062 | 0.328 |
| P4_item_ridge (n800) | 0.0000 [-0.0000; 0.0000] | -0.0866 [-0.1131; -0.0601] | -0.0389 [-0.0680; -0.0092] | -0.0019 [-0.0369; 0.0331] | — | not determined (X = P4) | 0.306 | 0.060 | 0.326 |
| P4CV_ridge (n800) | 0.0000 [-0.0000; 0.0000] | -0.0907 [-0.1146; -0.0669] | -0.0362 [-0.0657; -0.0060] | 0.0007 [-0.0342; 0.0355] | 0.0398 [0.0057; 0.0738] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.302 | 0.063 | 0.326 |
| P4_item_ridge (n400) | 0.0000 [-0.0000; 0.0001] | -0.0851 [-0.1264; -0.0456] | -0.0503 [-0.0914; -0.0084] | -0.0128 [-0.0596; 0.0340] | — | not defined (X = P4) | 0.299 | 0.057 | 0.306 |
| P4CV_ridge (n400) | 0.0000 [-0.0000; 0.0000] | -0.0893 [-0.1264; -0.0536] | -0.0469 [-0.0887; -0.0048] | -0.0095 [-0.0554; 0.0365] | 0.0490 [0.0027; 0.0952] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.297 | 0.060 | 0.303 |
| **r3-4b-base** | 0.0040 [0.0012; 0.0069] | -0.0330 [-0.0444; -0.0221] | 0.0047 [-0.0092; 0.0186] | 0.0152 [-0.0010; 0.0314] | 0.0171 [0.0034; 0.0308] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.290 | 0.019 | 0.218 |
| **t5-27b-perm** | -0.0015 [-0.0034; 0.0003] | -0.0454 [-0.0635; -0.0286] | 0.0178 [-0.0061; 0.0414] | 0.0241 [-0.0010; 0.0491] | 0.0227 [-0.0012; 0.0466] | insufficient precision: write 'largely overlaps' with estimate | 0.291 | 0.031 | 0.187 |
| **t5-27b-real** | 0.0007 [-0.0012; 0.0025] | -0.0816 [-0.1053; -0.0588] | 0.0158 [-0.0130; 0.0447] | 0.0403 [0.0074; 0.0733] | 0.0544 [0.0276; 0.0812] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.299 | 0.056 | 0.311 |
| **t5-2b-perm** | 0.0044 [0.0021; 0.0067] | -0.0379 [-0.0498; -0.0269] | -0.0012 [-0.0155; 0.0127] | 0.0023 [-0.0130; 0.0176] | 0.0032 [-0.0115; 0.0179] | subset within precision: no own pairing signal beyond ridge detected | 0.291 | 0.022 | 0.177 |
| **t5-2b-real** | 0.0001 [-0.0008; 0.0009] | -0.0627 [-0.0786; -0.0474] | -0.0016 [-0.0196; 0.0169] | 0.0229 [-0.0006; 0.0464] | 0.0335 [0.0166; 0.0504] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.298 | 0.043 | 0.276 |
| **t5-4b-perm** | 0.0028 [0.0009; 0.0047] | -0.0357 [-0.0475; -0.0247] | -0.0032 [-0.0190; 0.0124] | -0.0011 [-0.0181; 0.0159] | -0.0009 [-0.0174; 0.0156] | subset within precision: no own pairing signal beyond ridge detected | 0.290 | 0.021 | 0.178 |
| **t5-4b-real** | 0.0005 [-0.0007; 0.0016] | -0.0609 [-0.0758; -0.0468] | 0.0010 [-0.0169; 0.0192] | 0.0229 [0.0002; 0.0455] | 0.0304 [0.0138; 0.0469] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.294 | 0.041 | 0.273 |
| **t5-9b-perm** | 0.0013 [-0.0001; 0.0026] | -0.0384 [-0.0500; -0.0278] | -0.0019 [-0.0175; 0.0135] | -0.0004 [-0.0173; 0.0166] | 0.0001 [-0.0165; 0.0166] | subset within precision: no own pairing signal beyond ridge detected | 0.289 | 0.024 | 0.176 |
| **t5-9b-real** | 0.0024 [0.0008; 0.0041] | -0.0670 [-0.0833; -0.0516] | -0.0053 [-0.0247; 0.0143] | 0.0192 [-0.0056; 0.0441] | 0.0285 [0.0101; 0.0469] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.297 | 0.044 | 0.283 |
| **t5-9b-rep** | 0.0047 [0.0011; 0.0083] | -0.0630 [-0.0799; -0.0467] | -0.0082 [-0.0276; 0.0116] | 0.0165 [-0.0085; 0.0415] | 0.0240 [0.0053; 0.0427] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.295 | 0.040 | 0.278 |
| **t5-auto-9b-full** | -0.0007 [-0.0027; 0.0014] | -0.0762 [-0.0969; -0.0561] | -0.0028 [-0.0237; 0.0185] | 0.0248 [-0.0022; 0.0517] | 0.0377 [0.0180; 0.0575] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.305 | 0.053 | 0.320 |
| **t5-auto-9b** | -0.0021 [-0.0063; 0.0020] | -0.0859 [-0.1333; -0.0427] | -0.0083 [-0.0524; 0.0369] | 0.0190 [-0.0285; 0.0666] | 0.0446 [0.0059; 0.0833] | own pairing signal of non-negligible size: 'subset' withdrawn | 0.303 | 0.059 | 0.314 |
| **t5-bs-4b** | 0.0005 [-0.0015; 0.0025] | -0.0598 [-0.1007; -0.0239] | -0.0220 [-0.0584; 0.0156] | -0.0000 [-0.0399; 0.0399] | 0.0137 [-0.0177; 0.0451] | insufficient precision: write 'largely overlaps' with estimate | 0.294 | 0.038 | 0.229 |
| **t5-bs-9b** | 0.0040 [-0.0009; 0.0089] | -0.0763 [-0.1181; -0.0388] | -0.0155 [-0.0583; 0.0273] | 0.0098 [-0.0360; 0.0555] | 0.0285 [-0.0073; 0.0643] | insufficient precision: write 'largely overlaps' with estimate | 0.291 | 0.047 | 0.279 |
| **t5-g4b** | 0.0180 [0.0081; 0.0276] | -0.0511 [-0.0847; -0.0218] | -0.0279 [-0.0607; 0.0062] | -0.0086 [-0.0446; 0.0274] | -0.0035 [-0.0344; 0.0273] | insufficient precision: write 'largely overlaps' with estimate | 0.284 | 0.020 | 0.206 |
| **t5-hp-9b** | 0.0069 [-0.0023; 0.0163] | -0.0187 [-0.0801; 0.0389] | -0.0101 [-0.0532; 0.0340] | 0.0157 [-0.0304; 0.0619] | 0.0353 [-0.0036; 0.0741] | insufficient precision: write 'largely overlaps' with estimate | 0.312 | 0.005 | 0.301 |
| **t5-oss20b** | 0.0922 [0.0695; 0.1144] | -0.0346 [-0.0588; -0.0162] | 0.0064 [-0.0196; 0.0326] | 0.0142 [-0.0127; 0.0411] | 0.0169 [-0.0082; 0.0420] | insufficient precision: write 'largely overlaps' with estimate | 0.273 | -0.045 | 0.173 |

Sensitivity (by models): L/D in the literal variant R7 (m_j(X) for 0–399 versus P1 for 2,000), k by P4 in the sample and by test forecasts — in JSON (`L_D.r7_literal_P1_2000`, `k_sensitivity`).

- r3-4b-base: L/D literal = 0.0034 / -0.0324; k: main 1.550, by P4 in the sample 1.523, by test forecasts 1.480; MSE on its own training people 0–399 (in the sample) 1.4055 versus P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.499 versus SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.989. NLL of true digit (test, real) 1.437 versus P1 marginal 1.485; on 200 people of format choice: model 1.427 versus P1 1.475. Share of argmax by digits 1–5: 0.16, 0.23, 0.16, 0.36, 0.09.
- t5-27b-perm: L/D literal = -0.0007 / -0.0462; k: main 1.843, by P4 in the sample 1.810, by test forecasts 1.712; MSE on its own training people 0–399 (in the sample) 1.3853 versus P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.480 versus SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.999. NLL of true digit (test, real) 1.414 versus P1 marginal 1.486; on 200 people of format choice: model 1.411 versus P1 1.475. Share of argmax by digits 1–5: 0.08, 0.26, 0.14, 0.43, 0.09.
- t5-27b-real: L/D literal = 0.0010 / -0.0819; k: main 1.273, by P4 in the sample 1.251, by test forecasts 1.198; MSE on its own training people 0–399 (in the sample) 1.3434 versus P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.486 versus SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.999. NLL of true digit (test, real) 1.400 versus P1 marginal 1.486; on 200 people of format choice: model 1.385 versus P1 1.475. Share of argmax by digits 1–5: 0.14, 0.22, 0.15, 0.40, 0.10.
- t5-2b-perm: L/D literal = 0.0040 / -0.0375; k: main 1.775, by P4 in the sample 1.744, by test forecasts 1.680; MSE on its own training people 0–399 (in the sample) 1.3931 versus P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.524 versus SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.999. NLL of true digit (test, real) 1.421 versus P1 marginal 1.485; on 200 people of format choice: model 1.411 versus P1 1.475. Share of argmax by digits 1–5: 0.12, 0.20, 0.10, 0.45, 0.12.
- t5-2b-real: L/D literally = -0.0006 / -0.0621; k: main 1.295, by P4 in sample 1.272, by test forecasts 1.229; MSE on its own training people 0–399 (in sample) 1.3529 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.506 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 1.000. NLL of true digit (test, real) 1.409 vs P1 marginal 1.485; on 200 people for format choice: model 1.398 vs P1 1.475. Share of argmax by digits 1–5: 0.13, 0.20, 0.17, 0.37, 0.12.
- t5-4b-perm: L/D literally = 0.0023 / -0.0352; k: main 1.881, by P4 in sample 1.848, by test forecasts 1.791; MSE on its own training people 0–399 (in sample) 1.3937 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.494 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.999. NLL of true digit (test, real) 1.424 vs P1 marginal 1.485; on 200 people for format choice: model 1.413 vs P1 1.475. Share of argmax by digits 1–5: 0.14, 0.22, 0.13, 0.44, 0.07.
- t5-4b-real: L/D literally = -0.0001 / -0.0604; k: main 1.435, by P4 in sample 1.410, by test forecasts 1.375; MSE on its own training people 0–399 (in sample) 1.3566 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.474 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.995. NLL of true digit (test, real) 1.412 vs P1 marginal 1.485; on 200 people for format choice: model 1.399 vs P1 1.475. Share of argmax by digits 1–5: 0.14, 0.19, 0.14, 0.42, 0.11.
- t5-9b-perm: L/D literally = 0.0009 / -0.0381; k: main 1.910, by P4 in sample 1.876, by test forecasts 1.816; MSE on its own training people 0–399 (in sample) 1.3877 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.499 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.996. NLL of true digit (test, real) 1.421 vs P1 marginal 1.485; on 200 people for format choice: model 1.413 vs P1 1.475. Share of argmax by digits 1–5: 0.11, 0.25, 0.11, 0.44, 0.10.
- t5-9b-real: L/D literally = 0.0019 / -0.0665; k: main 1.297, by P4 in sample 1.274, by test forecasts 1.230; MSE on its own training people 0–399 (in sample) 1.3547 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
- Item levels: SD of mean forecasts by items 0.500 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.999. NLL of true digit (test, real) 1.410 vs marginal P1 1.485; on 200 people for format selection: model 1.395 vs P1 1.475. Argmax share by digits 1–5: 0.12, 0.23, 0.14, 0.40, 0.11.
- t5-9b-rep: L/D literally = 0.0044 / -0.0626; k: main 1.249, by P4 in sample 1.227, by test forecasts 1.192; MSE on its own training 0–399 (in sample) 1.3556 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.479 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.999. NLL of true digit (test, real) 1.411 vs marginal P1 1.485; on 200 people for format selection: model 1.396 vs P1 1.475. Argmax share by digits 1–5: 0.14, 0.23, 0.14, 0.39, 0.10.
- t5-auto-9b-full: L/D literally = -0.0015 / -0.0754; k: main 1.016, by P4 in sample 0.998, by test forecasts 0.989; MSE on its own training 0–399 (in sample) 1.3100 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.500 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.995. NLL of true digit (test, real) 1.404 vs marginal P1 1.485; on 200 people for format selection: model 1.372 vs P1 1.475. Argmax share by digits 1–5: 0.13, 0.20, 0.15, 0.41, 0.10.
- t5-auto-9b: L/D literally = -0.0043 / -0.0837; k: main 1.017, by P4 in sample 0.999, by test forecasts 0.968; MSE on its own training 0–399 (in sample) 1.3094 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.492 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.996. NLL of true digit (test, real) 1.397 vs marginal P1 1.489; on 200 people for format selection: model 1.371 vs P1 1.475. Argmax share by digits 1–5: 0.14, 0.20, 0.16, 0.40, 0.10.
- t5-bs-4b: L/D literally = -0.0014 / -0.0580; k: main 1.282, by P4 in sample 1.259, by test forecasts 1.190; MSE on its own training 0–399 (in sample) 1.3530 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
- Item levels: SD of mean forecasts by items 0.474 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.998. NLL of true digit (test, real) 1.411 vs marginal P1 1.489; on 200 people for format selection: model 1.400 vs P1 1.475. Argmax share by digits 1–5: 0.13, 0.21, 0.19, 0.35, 0.12.
- t5-bs-9b: L/D literally = 0.0022 / -0.0744; k: main 1.213, by P4 in sample 1.191, by test forecasts 1.132; MSE on its own training people 0–399 (in sample) 1.3480 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.468 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.998. NLL of true digit (test, real) 1.404 vs marginal P1 1.489; on 200 people for format selection: model 1.389 vs P1 1.475. Argmax share by digits 1–5: 0.13, 0.20, 0.16, 0.39, 0.12.
- t5-g4b: L/D literally = 0.0166 / -0.0497; k: main 1.525, by P4 in sample 1.499, by test forecasts 1.416; MSE on its own training people 0–399 (in sample) 1.3944 vs P4 cross-fit 1.3540; reading format `raw_space`, mass on digits (training/test) 0.993 / 0.993.
  - Item levels: SD of mean forecasts by items 0.440 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.991. NLL of true digit (test, real) 1.440 vs marginal P1 1.489; on 200 people for format selection: model 1.431 vs P1 1.475. Argmax share by digits 1–5: 0.20, 0.23, 0.14, 0.30, 0.13.
- t5-hp-9b: L/D literally = 0.0037 / -0.0156; k: main 0.706, by P4 in sample 0.694, by test forecasts 0.680; MSE on its own training people 0–399 (in sample) 1.1622 vs P4 cross-fit 1.3540; reading format `chat`, mass on digits (training/test) 1.000 / 1.000.
  - Item levels: SD of mean forecasts by items 0.494 vs SD of mean P1 0.489; correlation by items of mean forecasts with P1 0.996. NLL of true digit (test, real) 1.438 vs marginal P1 1.489; on 200 people for format selection: model 1.289 vs P1 1.475. Argmax share by digits 1–5: 0.15, 0.14, 0.16, 0.36, 0.19.
- t5-oss20b: L/D literally = 0.0911 / -0.0335; k: main 2.254, by P4 in sample 2.214, by test forecasts 2.042; MSE on its own training people 0–399 (in sample) 1.5297 vs P4 cross-fit 1.3540; reading format `raw_space`, mass on digits (training/test) 0.995 / 0.995.
- Item levels: SD of mean predictions by items 0.217 vs SD of mean P1 0.489; correlation by items of mean predictions with P1 0.886. NLL of true digit (test, real) 1.477 vs marginal P1 1.489; on 200 people for format choice: model 1.495 vs P1 1.475. Proportion of argmax by digits 1–5: 0.06, 0.08, 0.27, 0.49, 0.10.

## Pairs

### H11c-exploration: C̃(real) − C̃(perm) by size

| Size | n | C̃(real) − C̃(perm), 8149 [95 %] | C̃̄(real) − C̃̄(perm), 50 [95 %, source CI] | CI by effect |
|---|---|---|---|---|
| 2b | 1,600 | 0.0524 [0.0402; 0.0652] | 0.0519 [0.0443; 0.0596] (decomposition) | [0.0412; 0.0632] |
| 4b | 1,600 | 0.0455 [0.0351; 0.0561] | 0.0461 [0.0407; 0.0514] (decomposition) | [0.0371; 0.0554] |
| 9b | 1,600 | 0.0563 [0.0426; 0.0704] | 0.0626 [0.0547; 0.0704] (decomposition) | [0.0498; 0.0756] |
| 27b | 800 | 0.0647 [0.0428; 0.0875] | 0.0633 [0.0453; 0.0814] (decomposition) | [0.0440; 0.0835] |

### Recipe noise: real vs rep

| Size | MSE(real) − MSE(rep) [95 %] | |Δ| > 0.02? | C̃̄(real) − C̃̄(rep) [95 %] |
|---|---|---|---|
| 9b | -0.0063 [-0.0102; -0.0025] | no | 0.0025 [0.0000; 0.0049] |

## Series by size (v3.2, descriptive)

Figure: `figures/t5-size-ladder-ipip4.png`.

| Size | Variant | n | MSE [95 % CI] | Δ vs P4 [95 % CI] | Δ vs P4‑CV [95 % CI] | C̃̄ [95 % CI] | S1p [95 % completeness] |
|---|---|---|---|---|---|---|---|
| 2b | real | 1,600 | 1.3390 [1.3024; 1.3766] | 0.0235 [0.0136; 0.0335] | 0.0274 [0.0189; 0.0360] | 0.0553 [0.0479; 0.0628] | 0.0335 [0.0166; 0.0504] |
| 2b | perm | 1,600 | 1.3681 [1.3302; 1.4069] | 0.0525 [0.0380; 0.0671] | 0.0565 [0.0437; 0.0693] | 0.0034 [0.0010; 0.0058] | 0.0032 [-0.0115; 0.0179] |
| 4b | real | 1,600 | 1.3412 [1.3042; 1.3788] | 0.0256 [0.0148; 0.0366] | 0.0296 [0.0202; 0.0389] | 0.0460 [0.0410; 0.0510] | 0.0304 [0.0138; 0.0469] |
| 4b | perm | 1,600 | 1.3688 [1.3317; 1.4075] | 0.0533 [0.0390; 0.0677] | 0.0572 [0.0446; 0.0699] | -0.0001 [-0.0038; 0.0036] | -0.0009 [-0.0174; 0.0156] |
| 9b | real | 1,600 | 1.3370 [1.3006; 1.3744] | 0.0215 [0.0119; 0.0311] | 0.0254 [0.0172; 0.0335] | 0.0638 [0.0550; 0.0725] | 0.0285 [0.0101; 0.0469] |
| 9b | perm | 1,600 | 1.3644 [1.3266; 1.4035] | 0.0489 [0.0341; 0.0637] | 0.0529 [0.0399; 0.0659] | 0.0012 [-0.0023; 0.0047] | 0.0001 [-0.0165; 0.0166] |
| 9b | rep | 1,600 | 1.3433 [1.3070; 1.3808] | 0.0278 [0.0181; 0.0375] | 0.0317 [0.0231; 0.0402] | 0.0613 [0.0529; 0.0697] | 0.0240 [0.0053; 0.0427] |
| 27b | real | 800 | 1.3055 [1.2551; 1.3568] | 0.0057 [-0.0076; 0.0188] | 0.0098 [-0.0017; 0.0210] | 0.0800 [0.0602; 0.0999] | 0.0544 [0.0276; 0.0812] |
| 27b | perm | 800 | 1.3395 [1.2863; 1.3934] | 0.0397 [0.0199; 0.0595] | 0.0438 [0.0265; 0.0613] | 0.0167 [0.0115; 0.0220] | 0.0227 [-0.0012; 0.0466] |

## What is compared with pre-recorded rules (only as a reference; verdict — on IPIP‑5)

- r3-4b-base: Δ vs P4 = 0.0571 [0.0429; 0.0710] — would be read as "confirmed" H11a (lower bound > −0.02); v3.5 prediction "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0222 [0.0181; 0.0264] — lower bound > 0.
- t5-27b-perm: Δ vs P4 = 0.0397 [0.0199; 0.0595] — would be read as "confirmed" H11a (lower bound > −0.02); v3.5 prediction "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0167 [0.0115; 0.0220] — lower bound > 0.
- t5-27b-real: Δ vs P4 = 0.0057 [-0.0076; 0.0188] — would be read as "confirmed" H11a (lower bound > −0.02); v3.5 prediction "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0800 [0.0602; 0.0999] — lower bound > 0.
- t5-2b-perm: Δ vs P4 = 0.0525 [0.0380; 0.0671] — would be read as "confirmed" H11a (lower bound > −0.02); v3.5 prediction "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0034 [0.0010; 0.0058] — lower bound > 0.
- t5-2b-real: Δ to P4 = 0.0235 [0.0136; 0.0335] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0553 [0.0479; 0.0628] — lower bound > 0.
- t5-4b-perm: Δ to P4 = 0.0533 [0.0390; 0.0677] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ -0.0001 [-0.0038; 0.0036] — lower bound ≤ 0.
- t5-4b-real: Δ to P4 = 0.0256 [0.0148; 0.0366] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0460 [0.0410; 0.0510] — lower bound > 0.
- t5-9b-perm: Δ to P4 = 0.0489 [0.0341; 0.0637] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0012 [-0.0023; 0.0047] — lower bound ≤ 0.
- t5-9b-real: Δ to P4 = 0.0215 [0.0119; 0.0311] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0638 [0.0550; 0.0725] — lower bound > 0.
- t5-9b-rep: Δ to P4 = 0.0278 [0.0181; 0.0375] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0613 [0.0529; 0.0697] — lower bound > 0.
- t5-auto-9b-full: Δ to P4 = 0.0092 [0.0002; 0.0180] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0872 [0.0746; 0.0998] — lower bound > 0.
- t5-auto-9b: Δ to P4 = -0.0028 [-0.0230; 0.0165] — would be read as insufficient precision for H11a; forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0952 [0.0694; 0.1209] — lower bound > 0.
- t5-bs-4b: Δ to P4 = 0.0258 [0.0028; 0.0485] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0490 [0.0328; 0.0651] — lower bound > 0.
- t5-bs-9b: Δ to P4 = 0.0129 [-0.0074; 0.0333] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0720 [0.0494; 0.0946] — lower bound > 0.
- t5-g4b: Δ to P4 = 0.0521 [0.0261; 0.0779] — would be read as "confirmation" of H11a (lower bound > −0.02); forecast v3.5 "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0440 [0.0298; 0.0582] — lower bound > 0.
- t5-hp-9b: Δ to P4 = 0.0732 [0.0405; 0.1051] — would be read as "confirmation" of H11a (lower bound > −0.02); v3.5 forecast "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0960 [0.0620; 0.1300] — lower bound > 0.
- t5-oss20b: Δ to P4 = 0.1428 [0.1041; 0.1807] — would be read as "confirmation" of H11a (lower bound > −0.02); v3.5 forecast "upper bound of Δ not below −0.02": fulfilled; C̃̄ 0.0260 [0.0146; 0.0374] — lower bound > 0.
- H11c‑exploration 2b: C̃̄(real) − C̃̄(perm) = 0.0519 [0.0443; 0.0596] — forecast "lower bound > 0" fulfilled.
- H11c‑exploration 4b: C̃̄(real) − C̃̄(perm) = 0.0461 [0.0407; 0.0514] — forecast "lower bound > 0" fulfilled.
- H11c‑exploration 9b: C̃̄(real) − C̃̄(perm) = 0.0626 [0.0547; 0.0704] — forecast "lower bound > 0" fulfilled.
- H11c‑exploration 27b: C̃̄(real) − C̃̄(perm) = 0.0633 [0.0453; 0.0814] — forecast "lower bound > 0" fulfilled.

## IPIP‑5 Forecast Hashes (before unsealing; not analyzed)

| Model | sha256 of array `ipip5` | shape |
|---|---|---|
| r3-4b-base | `874d7abf0f6bef3b79ade20f6a1966cc7cbab5c3285a19181ca13e0ef66f8b23` | [1,600, 2, 5, 10, 5] |
| t5-27b-perm | `d06f1f3d0444b7c7924042ea507ac69e05a1a7ee1c3047eafbc75712b17ed9b9` | [800, 2, 5, 10, 5] |
| t5-27b-real | `d75ef41152771936254279dbb2d95972ce45b7bcabc47bc6856c5b254c8391fb` | [800, 2, 5, 10, 5] |
| t5-2b-perm | `ca0cf7322b73f4b81fc6e1b2a5fb5f2f5611904e0771af76d8c8dd3be859b1c4` | [1,600, 2, 5, 10, 5] |
| t5-2b-real | `c69a5fc7ca0740d85eba4d76ea60b93556f7a5f69ec711093efca0a08b79a793` | [1,600, 2, 5, 10, 5] |
| t5-4b-perm | `bce30bf61559d8a501139049235f1cb87445efedae8f44f0745ee2d1e64ef103` | [1,600, 2, 5, 10, 5] |
| t5-4b-real | `25a1ccf665c52a6b94f6c5ae27cd291f97df175efef9e4012278ff550a487522` | [1,600, 2, 5, 10, 5] |
| t5-9b-perm | `6b0688c19cde33bcab571be6d4aae67b976368622e4d107c5086eaca851e3670` | [1,600, 2, 5, 10, 5] |
| t5-9b-real | `d5daf7910e85da1cf16f9d5252efe3ee9734ff2e9e5604c64cb616f9d62e8925` | [1,600, 2, 5, 10, 5] |
| t5-9b-rep | `029c635efb3ecfd720a52a97310566525b5f89c6cb99ed1da74c974b51dadbe9` | [1,600, 2, 5, 10, 5] |
| t5-auto-9b-full | `17ca96a863e90eeeb343af03cc9ae9f24f9ffd1a9aef3cceb731315030f8109d` | [1,600, 2, 5, 10, 5] |
| t5-auto-9b | `87ea149fbbbfd0177d5b9354f201ec4c435822fdf00c7a2ab6043baab6853179` | [400, 2, 5, 10, 5] |
| t5-bs-4b | `01a7a7dd9ed280c8e63d560680e17e29fe70bec994d83bc1900f5f2f357848bf` | [400, 2, 5, 10, 5] |
| t5-bs-9b | `a6c8d47ca5d8455efe894dd02de5ab6a6bc0a3e6da524c5c6c8d47f35d597d7d` | [400, 2, 5, 10, 5] |
| t5-g4b | `093ba6c9d218093da9a933c0274d5feb0328da565dc6c91c044295926f031c61` | [400, 2, 5, 10, 5] |
| t5-hp-9b | `07c89300cdceaf9854d962072a9b32150305543869a9128270ca83753c22b32a` | [400, 2, 5, 10, 5] |
| t5-oss20b | `46edf686cbb696f0e120f6fb567438a91c8c7eb836414436d690b74d6f4674b1` | [400, 2, 5, 10, 5] |

## Not done and caveats

- Exploration on the open test IPIP‑4: the same training people were used in R2–R7 and when selecting tools v3.4. Confirmatory power is zero; verdicts H11a/b/c are issued only on IPIP‑5.
- T5‑stack (H11b) is not counted here: it requires cross-fit β_j on training people 0–399 and was not part of the assignment; the negative control target (R7/v3.4) for T5 was also not counted.
- k for C̃ is taken from training people 0–399, on which the adapter was trained (in-sample predictions). Memorization of training people would have inflated SD(X) and deflated k (C̃ is conservative). For comparison, JSON provides k based on in-sample predictions P4 and on test predictions.
- L/D: R7 computes means X and P1 on the same 2,000 training people; T5 has only 0–399, so the main option is level shift on the same 400 people; the literal R7 option (m_j on 400 versus P1 on 2,000) is in JSON.
- S1p/S1c, C̄ and P4‑CV are tools of PROJECT v3.4 (not registered); alongside them, registered S1 and C/C̃ (8149) are reported.
- CI S1/S1c/S1p of full variance keep T5 predictions fixed: variability of the adapter's own training (seed, recipe) is not included; the real/rep pair partially shows it.
- Models evaluated on the first 800 test people (27B) are compared with baselines recomputed on the same people (pairs redone, same seeds).
