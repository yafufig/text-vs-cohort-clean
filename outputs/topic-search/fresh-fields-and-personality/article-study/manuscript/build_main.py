#!/usr/bin/env python3
"""Build the main submission version (main-paper.md) with the machinery of build_preprint.py."""
import sys
import build_preprint as b

b.TITLE = "Beat the Regression First: Sealed Tests of Language Models as Survey Respondents and as Priors"
b.STATUS = "Preprint — 2026-12-12"
b.STEM = "main-paper"
b.PARTS = [("file", b.HERE / "main-paper.md"), ("refs", None)]
if "@@" in b.PARTS[0][1].read_text():
    sys.exit("placeholders left in main-paper.md")
sys.exit(b.main())
