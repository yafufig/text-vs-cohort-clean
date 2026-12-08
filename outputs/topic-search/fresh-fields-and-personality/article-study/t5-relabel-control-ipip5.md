<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# T5-2b-relabel: control of relabeling item texts on IPIP-5 (v3.19 §7; v3.20 item 7; descriptive)

People: first 400 test IPIP-5 (for relabel predictions only on them); real and perm truncated to the same people. Statistics code — confirming adapter_identity_confirm5 without changes; overall bootstrap weights of people influence (B = 10,000, rng 42), C̄ over 50 splits, k from training 0–399.

| model | MSE | Δ vs P4 [95 %] | Δ vs P4-CV | C̃̄ [95 %] | k |
|---|---|---|---|---|---|
| t5-2b-real | 1.3423 | +0.0148 [-0.008; +0.037] | +0.0209 | 0.0404 [0.0194; 0.0616] | 1.295 |
| t5-2b-relabel | 1.3659 | +0.0384 [+0.009; +0.068] | +0.0444 | 0.0226 [0.0062; 0.0398] | 2.067 |
| t5-2b-perm | 1.3682 | +0.0407 [+0.009; +0.072] | +0.0468 | 0.0031 [-0.0031; 0.0093] | 1.775 |

P4 on the same people: MSE 1.3275; P4-CV 1.3214; C̄(P4) 0.0733.

**R = C̃̄(relabel)/C̃̄(real) = 0.560 [0.219; 0.902]** (95 % CI, overall bootstrap weights of people influence; 90 %: [0.291; 0.829]).

Reading by rule v3.19 §7 (recorded in advance): **not distinguished**.

Paired difference C̃̄ (relabel − real): -0.0178 [-0.0325; -0.0027] (influence); MSE (relabel − real): +0.0236 [+0.0059; +0.0411].

Self-check: C̃̄(t5-2b-real) on 1,600 = confirming JSON with |Δ| = 0.0e+00 (CI 0.0e+00); C̃̄(relabel) on 400 — |Δ| = 0.0e+00; sha256 of the file and the relabel array match the manifest: True.
