<!-- English translation (machine-assisted, numbers and code checked against the source) of the Russian original in originals-ru/. The original is the registered text. -->
# T5-2b-relabel: control of item text relabeling (v3.19 §7; open IPIP-4, exploration)

People: first 400 test IPIP-4. Predictions on IPIP-5 are not analyzed.

| model | MSE | Δ vs P4 [95 %] | Δ vs P4-CV | C̃̄ [95 %] | k |
|---|---|---|---|---|---|
| t5-2b-real | 1.3508 | +0.0210 [+0.000; +0.042] | +0.0251 | 0.0541 [0.0358; 0.0724] | 1.295 |
| t5-2b-relabel | 1.3602 | +0.0304 [-0.001; +0.061] | +0.0346 | 0.0295 [0.0187; 0.0402] | 2.067 |
| t5-2b-perm | 1.3749 | +0.0450 [+0.015; +0.075] | +0.0492 | 0.0031 [-0.0030; 0.0093] | 1.775 |

**R = C̃̄(relabel)/C̃̄(real) = 0.545 [0.337; 0.779]** (overall bootstrap weights of people influence).

Reading per rule v3.19 §7 (recorded in advance): **not distinguished**.

Paired difference C̃̄ (relabel − real): -0.0246 [-0.03694966363370607, -0.012265817265117239]; MSE: {'mean': 0.009424648463590151, 'ci95': [-0.009732374164892942, 0.02859390088300094]}
