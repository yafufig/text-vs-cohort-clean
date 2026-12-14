#!/usr/bin/env python3
"""Build the focused paper (core-paper.md) with the machinery of build_preprint.py."""
import sys
import build_preprint as b

b.TITLE = "Shared Item Errors and Over-Confident Individuals: Sealed Tests of Language Models as Survey Respondents"
b.STATUS = "Preprint — 2026-12-14"
b.STEM = "core-paper"
b.PARTS = [("file", b.HERE / "core-paper.md"), ("refs", None)]
sys.exit(b.main())
