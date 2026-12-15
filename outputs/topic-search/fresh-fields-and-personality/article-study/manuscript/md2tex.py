#!/usr/bin/env python3
"""Convert core-paper.md into an arXiv-ready LaTeX article (natbib, author-year) and compile it with tectonic.
Usage: python md2tex.py  -> latex/core-paper.tex, latex/core-paper.pdf"""
import re, shutil, subprocess
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE / "latex"; OUT.mkdir(exist_ok=True)
TITLE = "Knowing More, Predicting Worse: The Limits of Hierarchical Calibration in Language Models as Survey Respondents"
AUTHORS = "Dmitrii Iarochkin \\and Aleksandr Mamleev \\and Matvei Sokolov \\and Egor Yurov"
MATH = {"ρ": r"\rho", "β": r"\beta", "γ": r"\gamma", "λ": r"\lambda", "κ": r"\kappa", "θ": r"\theta", "Σ": r"\Sigma", "σ": r"\sigma", "ε": r"\varepsilon",
        "η": r"\eta", "μ": r"\mu", "≤": r"\le", "≥": r"\ge", "≠": r"\ne", "≈": r"\approx", "×": r"\times", "−": "-", "²": "^2", "√": r"\surd", "‖": r"\|",
        "∈": r"\in", "⟨": r"\langle", "⟩": r"\rangle", "∎": r"\blacksquare", "→": r"\to", "∞": r"\infty", "±": r"\pm", "·": r"\cdot", "ᵀ": r"^{\top}", "₀": "_0"}
SPECIAL = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\^{}"}
def esc_plain(t):
    return "".join(SPECIAL.get(ch, ch) for ch in t)
def inline(t):
    parts = re.split(r"(`[^`]+`)", t); out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`"):
            out.append(r"\texttt{" + esc_plain(p[1:-1]) + "}"); continue
        cites = []
        def ctok(m):
            cites.append(",".join(k.strip()[1:] for k in m.group(1).split(";"))); return f"\x00C{len(cites) - 1}\x00"
        p = re.sub(r"\[(@[^\]]+)\]", ctok, p)
        maths = []
        def mtok(s): maths.append(s); return f"\x00M{len(maths) - 1}\x00"
        p = re.sub(r"\b([A-Za-zρβγλκθσμη])_\{?([A-Za-z0-9]+)\}?", lambda m: mtok(f"{MATH.get(m.group(1), m.group(1))}_{{{m.group(2)}}}"), p)
        p = re.sub("[" + "".join(MATH) + "]", lambda m: mtok(MATH[m.group(0)]), p)
        p = esc_plain(p)
        p = re.sub(r"\*\*(.+?)\*\*", r"\\textbf{\1}", p); p = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\\emph{\1}", p)
        p = p.replace("“", "``").replace("”", "''").replace("…", r"\ldots{}").replace(" — ", "---").replace("—", "---").replace("–", "--")
        p = re.sub("\x00M(\\d+)\x00", lambda m: "$" + maths[int(m.group(1))] + "$", p)
        p = re.sub("\x00C(\\d+)\x00", lambda m: r"\citep{" + cites[int(m.group(1))] + "}", p)
        out.append(p)
    return "".join(out)
def table(lines, caption):
    rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines]
    head, sep, body = rows[0], rows[1], rows[2:]
    spec = "".join(r">{\raggedleft\arraybackslash}X" if s.endswith(":") else r">{\raggedright\arraybackslash}X" for s in sep)
    o = [r"\begin{table}[htbp]\centering\small", r"\begin{tabularx}{\linewidth}{" + spec + "}", r"\toprule", " & ".join(inline(h) for h in head) + r" \\", r"\midrule"]
    o += [" & ".join(inline(c) for c in r) + r" \\" for r in body]
    o += [r"\bottomrule", r"\end{tabularx}"]
    if caption: o.append(r"\caption*{" + inline(caption) + "}")
    o.append(r"\end{table}"); return "\n".join(o)
def convert(md):
    lines = md.splitlines(); out = []; i = 0; abstract = []; in_abs = False
    while i < len(lines):
        l = lines[i]
        if l.startswith("## Abstract"): in_abs = True; i += 1; continue
        if l.startswith("## "):
            if in_abs: out.append(r"\begin{abstract}" + "\n" + "\n\n".join(abstract) + "\n" + r"\end{abstract}"); in_abs = False
            out.append(r"\section{" + inline(re.sub(r"^## \d+\s*", "", l)) + "}"); i += 1; continue
        if l.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"): block.append(lines[i]); i += 1
            while i < len(lines) and not lines[i].strip(): i += 1
            cap = ""
            if i < len(lines) and lines[i].startswith("**Table"): cap = lines[i]; i += 1
            out.append(table(block, cap)); continue
        if l.strip(): (abstract if in_abs else out).append(inline(l))
        i += 1
    return "\n\n".join(out)
md = (HERE / "core-paper.md").read_text()
body = convert(md)
tex = r"""\documentclass[11pt]{article}
\usepackage[margin=1in]{geometry}
\usepackage{fontspec}
\usepackage{amsmath,amssymb}
\usepackage{booktabs,tabularx,array,caption}
\usepackage[round,authoryear]{natbib}
\usepackage[hidelinks]{hyperref}
\setlength{\parskip}{4pt}\setlength{\parindent}{0pt}
\title{""" + TITLE + r"""}
\author{""" + AUTHORS + r"""}
\date{Preprint, 15 December 2026}
\begin{document}
\maketitle
""" + body + r"""
\bibliographystyle{plainnat}
\bibliography{references}
\end{document}
"""
(OUT / "core-paper.tex").write_text(tex); shutil.copy(HERE / "references-preprint-v3.bib", OUT / "references.bib")
r = subprocess.run(["tectonic", "-X", "compile", "core-paper.tex"], cwd=OUT, capture_output=True, text=True)
print(r.stdout[-1500:], r.stderr[-2500:])
