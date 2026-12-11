"""Figure: exchange rate N* (surveyed people a cohort regression needs to match each model), by survey. Post hoc for ANES/GSS; registered grid for IPIP."""
import json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
GRAY, BLUE, ORANGE, INK, MUTED = "#8a8a8a", "#257de0", "#f47230", "#191919", "#666666"
A = json.load(open("anes-worth.json"))["models"]; import sys; sys.path.insert(0, "nstar"); from nstar import exchange_rate
GPTN = round(exchange_rate(json.load(open("anes-v342a-results.json"))["brier_gpt"], {int(k): v["all800"] for k, v in json.load(open("anes-worth.json"))["curve"].items()})[0]); G = json.load(open("gss-worth.json"))["models"]
num = lambda v: (20.0, "≤") if v == "<=20" else (969.0, "≥") if str(v).startswith(">=") else (float(v), "")
V = json.load(open("gss-v344-results.json"))
rows = [("Personality items\n(IPIP, sealed)", [("Qwen3.5-397B", 10, "≤"), ("DeepSeek-V4", 10, "≤"), ("GLM-5.2", 20, ""), ("Gemma-4-31B", 10, "≤")], []),
        ("Opinions\n(GSS 2024, sealed)", [(m, *num(v["N_star"])) for m, v in G.items()], []),
        ("Spending opinions, N* forecast\n(GSS 2024, sealed, v3.44)", [(m, 20.0, "≤") for m in V["models"] if m != "ensemble9"],
         [("Mean of nine", 20.0, "≤", BLUE), ("GPT-6.2 (web, 200 people)", round(V["gpt_web"]["N_star"]), "", ORANGE)]),
        ("Vote and opinions\n(ANES 2024, sealed)", [(m, *num(v["N_star"])) for m, v in A.items() if m not in ("ensemble9", "gpt-web")],
         [("Mean of nine", *num(A["ensemble9"]["N_star"]), BLUE), ("GPT-6.2 (web, 800 people)", GPTN, "", ORANGE)])]
fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
for i, (lab, pts, hi) in enumerate(rows):
    y = len(rows) - 1 - i
    for k, (m, v, c) in enumerate(pts):
        ax.plot(v, y + (k - len(pts) / 2) * 0.035, "o", ms=6, mfc="white" if c == "≤" else GRAY, mec=GRAY, mew=1.5, zorder=3)
    for k, (m, v, c, col) in enumerate(hi):
        yy = y + 0.22 + 0.16 * k
        ax.plot(v, yy, "D" if col == BLUE else "s", ms=8, color=col, mec="white", mew=1.2, zorder=4)
        ax.annotate(f"{m}: {c}{int(v)}", (v, yy), xytext=(8, 0) if v < 40 else (-8, 0), textcoords="offset points", ha="left" if v < 40 else "right", va="center", fontsize=7.5, color=INK)
ax.set_xscale("log"); ax.set_xlim(8, 2500); ax.set_ylim(-0.35, len(rows) - 0.3)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=8, color=INK)
ax.set_xticks([10, 20, 50, 100, 200, 500, 1000, 2000]); ax.set_xticklabels(["10", "20", "50", "100", "200", "500", "1,000", "2,000"], fontsize=8, color=MUTED)
ax.set_xlabel("Exchange rate N*: surveyed people a persona regression needs to match the model (log scale)", fontsize=7.5, color=MUTED)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#cccccc"); ax.tick_params(axis="y", length=0); ax.grid(axis="x", color="#eeeeee", lw=0.8, zorder=0)
fig.tight_layout(); fig.savefig("figures/fig-exchange-rate.png", facecolor="white"); print("ok")
