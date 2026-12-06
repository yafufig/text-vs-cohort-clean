## Appendix A Visual summary of the earlier personal-LoRA study

Before the equal-cohort reader comparisons in the main text, the personal-LoRA line evaluated 3,744 held-out respondents from Twin, HEXACO, disjoint IPIP-50 samples and 100NP. It isolated item–response associations by permuting answers within domain and keying direction while preserving response frequencies. Qwen3-0.6B showed a positive original-minus-permuted pairing effect in both IPIP samples and in the 100NP retest, but its ordinary prediction MSE remained above ridge. Rank-profile effects were often imprecise. The full corpus rules, paired intervals, sensitivity analyses and negative results are reported in `adapter-identity-evidence.md` and the `adapter-identity-*.json` aggregates.

![Figure A1](../adapter-identity-results.png)

**Figure A1.** Earlier personal-LoRA results. Left: original-history minus shuffled-history pairing gain after centering. Middle: the corresponding comparison after rank-profile transformation. Right: ordinary MSE difference between Qwen3-0.6B personal LoRA and ridge; positive values favour ridge. Points and 95% intervals are reproduced from the saved aggregate results. The panels illustrate why a positive pairing contrast cannot be interpreted as lower ordinary prediction error.
