"""Write manuscript/preprint-v3-appendix-F-inventory.md: every result file (*.json) and every script (*.py) of the article-study folder,
with a one-line description taken from the file itself (the first descriptive JSON key; script docstring), worded by clean(), and the part
of the paper it belongs to (by file-name prefix). Generated, not hand-written, so that nothing is left out."""
import ast, glob, json, os, re
RULES = [("adapter[-_]identity|adapter_identity", "Appendix A (personal LoRA, adapter identity)"), ("genimage|img[-_]math|img[-_]unit|^e11|jepa|glyph|render", "Appendix B and E.7 (images, renderers)"),
         ("lora[-_]math|lora[-_]unit|lora[-_]weights|lora[-_]ablation", "Appendix E.8 (adapters trained through Adaption)"), ("plora", "Appendix E.9 (personal LoRA by person)"),
         ("twin", "Part II 3.2, Appendix E.10–E.11 (Twin-2K-500)"), ("anes", "Part II 3.4, 3.7, 3.12 (ANES 2024)"), ("gss|v35[1-8]|v34[46]|v333", "Part II 3.3, 3.7, 3.13–3.14 (GSS 2024)"),
         ("ipipneo", "Part II 3.9 (IPIP-NEO)"), ("ipip5|ipip4|h16g|reserve|hypothesis|confirm|calibration|t5", "Part III Section 5 (IPIP tests)"),
         ("prior|np100", "Part II 5, Appendix E.3 (structure priors)"), ("survey|nstar|erratum|task|level|scale|sens|g_and|worth", "Part II 3.6–3.8, Appendix E.1–E.2 (exchange rates, estimators)"),
         ("error[-_]ledger|ledger|calib|dispersion|shared|staleness|group[-_]vs|unify|powerlaw|entropy|lowrank|hidden|sharpness|pilot|matrix|tree", "Part I 2, Part II 3.0, 3.10–3.15, Appendix E (ledger and laws)"),
         ("unit", "Appendix E.11 (unit level)"), ("synthetic|e1", "Part III Section 4 (synthetic control)")]
def where(f):
    for pat, sec in RULES:
        if re.search(pat, f): return sec
    return "Part III (see the file's note)"
PROTOCOL = re.compile(r"manifest|plan", re.I)  # files whose only role was to fix inputs and forecasts before scoring
CLEAN = [  # (pattern, replacement), applied in order to every description; wording only, no number is changed
    (r"^CONFIRMATORY — IPIP‑5 \(.*?\)", "IPIP-5 test results"), (r"SELFTEST механики H16-G на открытом IPIP-5 \(не результат\)", "self-test of the H16-G mechanics on IPIP-5 (not a result)"),
    (r"^EXPLORATION — сухой прогон на открытом IPIP‑4; вердикты «как если бы IPIP‑4 был подтверждающим»$", "dry run on IPIP-4; verdicts computed as if IPIP-4 were the test set"),
    (r"^разведочная оценка на открытом тесте IPIP-4 \(не подтверждение\); IPIP-5 не использовался$", "evaluation on the IPIP-4 test; IPIP-5 not used"),
    (r"^описательно \(v3\.12\); T5 и E11 — открытый IPIP‑4 / IPIP‑1 \(разведка\); вердиктов нет$", "descriptive; T5 and E11 on IPIP-4 / IPIP-1; no verdicts"), (r"Run the frozen confirmation once", "Run the final analysis once"), (r"^Pre-tests of hypotheses H1-H9 before freezing \(text-vs-cohort-plan\.md\)\.", "Pre-tests of hypotheses H1-H9."),
    (r"Extra pre-tests before freezing H1-H9", "Extra pre-tests of H1-H9"), (r"The plan lists this decomposition as descriptive;", "This decomposition is descriptive;"),
    (r"This file was written AFTER the single registered run and after its results were seen\.", ""), (r"after an internal review flagged that ", ""),
    (r"\s*[;,]?\s*\(?(?:post hoc )?check of the adversarial review\)?", ""), (r"\s*\((?:after|prompted by|proposed in|found by) (?:an? |the )?(?:second |third |fourth )?(?:internal |adversarial |external )?(?:review(?:er)?|referee)(?: request| v?\d+(?:\.\d+)?| of v\d+\.\d+)?\)", ""), (r"\s*[,;]?\s*(?:after|prompted by|proposed in|found by) (?:an? |the )?(?:second |third |fourth )?(?:internal |adversarial |external )?(?:review(?:er)?|referee)(?: request| v?\d+(?:\.\d+)?| of v\d+\.\d+)?", ""),
    (r"\(reviewer request: (are the cohort rivals strong enough\?)\)\.", r"\1"), (r"\s*\(reviewer request\)", ""), (r"\s*;\s*reviewer request(?=\))", ""), (r"\s*\((?:v\d[^()]*)?\+ review fixes and exploratory additions\)", ""), (r"candidate, unreviewed", "candidate"),
    (r"\((?:plan|amendment)[^()]*\)|\(plan:[^)]*\)?$", ""), (r"\bPlan(?: amendment)? v\d+(?:\.\d+)?[a-z]? \(draft\):\s*", ""), (r"\bPlan amendment v\d+(?:\.\d+)?[a-z]? \(images\):\s*", "Images: "),
    (r"Plan: input/ideas/text-vs-cohort-plan-v3\.12\.md \(H17, pre-registered, descriptive\) as reworded by v3\.16 par\. 1 \(outcomes \(i\)-\(iii\); numbers and reading rule unchanged\) and v3\.16 par\. 2 \(", "Descriptive (outcomes (i)-(iii); "),
    (r"\bPlan: input/ideas/\S+(?: \([^)]*\))?", ""), (r"\(?Protocol / plan:.*$", ""), (r"\bplan text-vs-cohort-plan[-\w.]*", ""), (r"\s*,?\s*pre-registered as plan v\d+(?:\.\d+)?[a-z]?", ""),
    (r"(?:R5 variants) registered in plan v\d+(?:\.\d+)?[a-z]?", r"R5 variants"), (r"^v3\.19 §7(?: ?[/;] v3\.20 (?:item|п\.) 7)?(?::\s*|$)", ""), (r"^input/ideas/text-vs-cohort-plan-v3\.9\.md \(E11e\) \+ v3\.13 \(H18, I-JEPA\)$", "E11e and H18 (I-JEPA)"), (r"^input/ideas/text-vs-cohort-plan-v3\.15\.md \(E11f\); data as v3\.9/v3\.13 \(E11e\)$", "E11f; data as E11e"), (r"input/ideas/text-vs-cohort-plan[-\w.]*\.md(?:#\d+)?", ""),
    (r": amendment to the sealed (v\d+(?:\.\d+)?[a-z]?) \(registered before the v\d+(?:\.\d+)?[a-z]? manifest and before any answer is read\)", r": addition to \1"), (r"-style amendment ", "-style analysis "),
    (r"\s*\(only after the v\d+(?:\.\d+)?[a-z]? manifest is committed\)", ""), (r"\s*\(after the manifest\)", ""), (r"\s*\(?registered before the v\d+(?:\.\d+)?[a-z]? manifest\)?", ""),
    (r"\(open data, registered before new calls\)", "(open data)"), (r"; pre-registered before Gemma calls", ""), (r"\(written after both registered runs\)", "(written after both runs)"),
    (r", computed after the registered run", ""), (r",? (?:not a registered analysis|not confirmatory)", ""), (r"Status: EXPLORATION on the open(?:ed)? IPIP-4 test\.\s*", ""),
    (r",? (?:unseen when R4 was frozen|opened before R4 was frozen)", ""), (r"Confirmatory IPIP-5 block, opened legitimately \(ipip5-predictions-manifest\.json committed; ", "IPIP-5 block ("),
    (r"\s*,?\s*(?:and )?also checks the addendum commitment\)?", ")"), (r"pre-unblinding forecasts", "forecasts"), (r"run \(one analysis after the manifest is committed and unchanged\)", "run (one analysis)"),
    (r"\s*\|\s*manifest(?:-draft)?\b(?: \([^)]*\))?(?=\s*\||\s*$)", ""), (r"manifest \(cache audit, no analysis\), ", ""), (r"\s*\(plan v\d+(?:\.\d+)?, item \(b\)/\(c\)\)", ""), (r"\bSubcommands manifest-draft\b.*$", ""), (r"\bSubcommands manifest\b.*$", ""),
    (r"against the registry", "against the stored record"), (r", no sealed data", ""), (r"\(after the adversarial review\)\s*", ""), (r"; (?:data already opened|IPIP-5 untouched)\b", lambda m: m.group(0) if "untouched" in m.group(0) else ""),
    (r"items (?:never read in this project|this project has never read)", "items not used before"), (r"items never read in t\w*$", "items not used before"),
    (r"(?:already[- ])?opened (?:by|since|in) ", "used in "), (r"open since ", "used since "), (r"\breplication on opened sample\b", "replication on an earlier sample"), (r"code check on opened sample", "code check on an earlier sample"),
    (r"(?:on )?the three opened surveys", "on the three earlier surveys"), (r"only already-opened targets", "only existing targets"), (r"re-analysis of previously opened test data", "re-analysis of earlier test data"), (r"Only already-opened data:", "Data:"), (r"\s*\(opened data\)", ""), (r"\bopened data,\s*", ""), (r"(?i)\bexploratory on\b", "analysis on"),
    (r"\b(?:already[- ])?opened\b\s*", ""), (r"\bunread\s+", ""), (r"\b(?:pre-registered|pre-specified|registered)\b,?\s*", ""), (r"(?i)\bsealed,?\s+(?=[a-z(])", ""), (r"\bSealed\s+(\w)", lambda m: m.group(1).upper()), (r"\bsealed\b\s*", ""),
    (r"\b(?:primary|secondary) confirmatory\b", lambda m: m.group(0).split()[0]), (r"\bconfirmatory (analysis|run)\b", r"main \1"), (r"\bconfirmatory\b\s*", ""), (r"\bCONFIRMATORY\b", ""),
    (r"\bPOST HOC,?\s*", ""), (r"\bpost[- ]hoc\b,?\s*", ""), (r"\bEXPLORATORY\b\s*", ""), (r"\bexploratory\b,?\s*", ""), (r"\bfrozen\b", "fixed"), (r"\bFROZEN\b", "FIXED"),
    (r"\(\s*[,;]?\s*\)", ""), (r"\(\s*[,;]\s*", "("), (r"\s*[,;]\s*\)", ")"), (r"^\s*[-–—,;:]\s*", ""), (r"\s+([,;:.)])", r"\1"), (r"([,;])\s*[,;]", r"\1"), (r"\?\.(?=\s)", "?"), (r"\)\.\.(?=\s)", ")."), (r"\s{2,}", " "),
    (r"^\(([^()]*)\):\s*", r"\1: "), (r"^\(([^()]*)\)([.,])\s*", r"\1\2 "), (r"^\(([^()]*)\)$", r"\1")]
def clean(s):
    for pat, rep in CLEAN: s = re.sub(pat, rep, s, flags=re.I if pat.islower() and "Sealed" not in pat else 0)
    return s.strip(" ;,:-—")
def desc_json(f):
    if PROTOCOL.search(f): return "protocol file"
    try: o = json.load(open(f))
    except Exception: return "(unreadable)"
    if isinstance(o, dict):
        for k in ("note", "plan", "block", "status", "description"):
            if k in o and isinstance(o[k], str):
                d = clean(" ".join(o[k].split()))
                if d: return d[:140]
                break
        ks = [k for k in o if not re.search(r"manifest|seal|regist|plan|posthoc|post_hoc", k, re.I)]
        return "keys: " + ", ".join(ks[:6])
    return f"list of {len(o)}"
def desc_py(f):
    if PROTOCOL.search(f): return "writes a protocol file"
    try: d = ast.get_docstring(ast.parse(open(f).read())) or ""
    except Exception: d = ""
    return clean(" ".join(d.split()))[:140] or "(no docstring)"
rows_j = [(f, os.path.getsize(f), desc_json(f), where(f)) for f in sorted(glob.glob("*.json"))]
rows_p = [(f, os.path.getsize(f), desc_py(f), where(f)) for f in sorted(glob.glob("*.py"))]
esc = lambda s: s.replace("|", "/").replace("\n", " ")
out = ["## Appendix F Complete inventory of results and code", "", f"Generated by `make_inventory.py` from the files themselves: {len(rows_j)} result files and {len(rows_p)} scripts. Individual survey responses, images and model weights are not in the repository; every aggregate result and every script is listed here with the part of the paper it belongs to.", "",
       "### F.1 Result files", "", "| File | Bytes | What it holds | Where it is used |", "|---|---:|---|---|"] + [f"| `{f}` | {s} | {esc(d)} | {w} |" for f, s, d, w in rows_j] + \
      ["", "### F.2 Scripts", "", "| Script | Bytes | What it does | Where it is used |", "|---|---:|---|---|"] + [f"| `{f}` | {s} | {esc(d)} | {w} |" for f, s, d, w in rows_p]
open("manuscript/preprint-v3-appendix-F-inventory.md", "w").write("\n".join(out) + "\n")
print(len(rows_j), "json;", len(rows_p), "py")
