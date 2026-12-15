#!/usr/bin/env python3
"""Build the complete paper: Part I (core-paper.md), Part II (main-text experiments in full), Part III (full preprint and appendices)."""
import sys
import build_preprint as b
H = b.HERE
b.TITLE = "Knowing More, Predicting Worse: The Limits of Hierarchical Calibration in Language Models as Survey Respondents (complete version)"
b.STATUS = "Preprint — 2026-12-14"
b.STEM = "complete-paper"
b.PARTS = [("file", H / "core-paper.md"), ("file", H / "core-part2.md"), ("file", H / "core-part3-header.md"), ("file", H / "preprint-v3-S1-S2.md"),
           ("file", H / "preprint-v3-S3-design.md"), ("file", H / "preprint-v3-S4-exploratory.md"), ("file", H / "preprint-v3-S5-confirmatory.md"),
           ("file", H / "preprint-v3-S6-discussion.md"), ("refs", None),
           ("file", H / "preprint-v3-appendix-A-lora.md"), ("file", H / "preprint-v3-appendix-B-images.md"), ("file", H / "preprint-v3-appendix-C-direct-english.md"),
           ("file", H / "preprint-v3-appendix-D-ledger.md"), ("file", H / "preprint-v3-appendix-E-math.md"), ("file", H / "preprint-v3-appendix-F-inventory.md")]
sys.exit(b.main())
