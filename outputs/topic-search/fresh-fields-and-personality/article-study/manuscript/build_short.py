#!/usr/bin/env python3
"""Build the short version of the paper (short-paper.md) with the machinery of build_preprint.py."""
import sys
import build_preprint as b

b.TITLE = "Silicon respondents against a fair rival: sealed tests and a re-analysis of published digital twins"
b.STATUS = "Short version of preprint v1.8 — 2026-12-09"
b.STEM = "short-paper"
b.PARTS = [("file", b.HERE / "short-paper.md"), ("refs", None)]
if "@@" in b.PARTS[0][1].read_text():
    sys.exit("placeholders left in short-paper.md")
sys.exit(b.main())
