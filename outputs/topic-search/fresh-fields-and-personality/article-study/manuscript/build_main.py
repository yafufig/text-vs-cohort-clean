#!/usr/bin/env python3
"""Build the main submission version (main-paper.md) with the machinery of build_preprint.py."""
import sys
import build_preprint as b

b.TITLE = "Poor respondents, conditional priors: language models against a fair rival in sealed survey tests"
b.STATUS = "Short version of preprint v2.0 — 2026-12-10"
b.STEM = "main-paper"
b.PARTS = [("file", b.HERE / "main-paper.md"), ("refs", None)]
if "@@" in b.PARTS[0][1].read_text():
    sys.exit("placeholders left in main-paper.md")
sys.exit(b.main())
