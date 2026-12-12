"""Figure: corrected exchange rate N* by survey (one regression fit scored at a time) with 95 % person-bootstrap intervals, from erratum-bagging-results.json; IPIP point values from the registered grid."""
import json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
GRAY, BLUE, ORANGE, INK, MUTED = "#8a8a8a", "#257de0", "#f47230", "#191919", "#666666"
ER = json.load(open("erratum-bagging-results.json"))
num = lambda v: (20.0, "≤") if v == "<=20" else (float(v), "")
def pts(d, skip):
    return [(m, r["single"]["N_star"], "≤" if r["single"]["flag"] == "<=" else "≥" if r["single"]["flag"] == ">=" else "", r["single"]["ci95"]) for m, r in d.items() if m not in skip]
A = {m: dict(r, **r["single"]) for m, r in ER["anes"]["models"].items()}; V = {m: dict(r, **r["single"]) for m, r in ER["gss_v344"]["models"].items()}
rows = [("Personality items\n(IPIP, sealed)", [("q", 10, "≤", None), ("d", 10, "≤", None), ("g", 20, "", None), ("m", 10, "≤", None)], []),
        ("Opinions\n(GSS 2024, sealed)", pts(ER["gss_v333"]["models"], ()), []),
        ("Spending opinions, N* forecast\n(GSS 2024, sealed, v3.44)", pts(ER["gss_v344"]["models"], ("ensemble9", "gpt-6.2 (200)")),
         [("Mean of nine", V["ensemble9"]["N_star"], "", V["ensemble9"]["ci95"], BLUE), ("GPT-6.2 (200)", V["gpt-6.2 (200)"]["N_star"], "", V["gpt-6.2 (200)"]["ci95"], ORANGE)]),
        ("Vote and opinions\n(ANES 2024, sealed)", pts(ER["anes"]["models"], ("ensemble9", "gpt-6.2 (800, v3.42a)", "gpt-6.2 (first 200, v3.41)")),
         [("Mean of nine", A["ensemble9"]["N_star"], "", A["ensemble9"]["ci95"], BLUE), ("GPT-6.2 (800, amended)", A["gpt-6.2 (800, v3.42a)"]["N_star"], "", A["gpt-6.2 (800, v3.42a)"]["ci95"], ORANGE)])]
fig, ax = plt.subplots(figsize=(7.2, 4.0), dpi=200)
for i, (lab, P, H) in enumerate(rows):
    y = len(rows) - 1 - i
    for k, (m, v, c, ci) in enumerate(P):
        yy = y - 0.05 + (k - len(P) / 2) * 0.03
        if ci and ci[1] > ci[0]: ax.plot(ci, [yy, yy], color="#cfcfcf", lw=1, zorder=2)
        ax.plot(v, yy, "o", ms=5.5, mfc="white" if c == "≤" else GRAY, mec=GRAY, mew=1.4, zorder=3)
    for k, (m, v, c, ci, col) in enumerate(H):
        yy = y + 0.24 + 0.17 * k
        if ci[1] > ci[0]: ax.plot(ci, [yy, yy], color=col, lw=1.6, alpha=0.6, zorder=3)
        ax.plot(v, yy, "D" if col == BLUE else "s", ms=7.5, color=col, mec="white", mew=1.1, zorder=4)
        lo, hi = round(ci[0]), round(ci[1])
        txt = f"{m}: {c}{round(v)}" + (f" ({lo}–{hi})" if hi > lo else "")
        if hi > 600: ax.annotate(txt, (min(lo, v), yy), xytext=(-7, 0), textcoords="offset points", ha="right", va="center", fontsize=7.2, color=INK)
        else: ax.annotate(txt, (hi if hi > v else v, yy), xytext=(7, 0), textcoords="offset points", ha="left", va="center", fontsize=7.2, color=INK)
ax.set_xscale("log"); ax.set_xlim(8, 5000); ax.set_ylim(-0.4, len(rows) - 0.25)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows][::-1], fontsize=8, color=INK)
ax.set_xticks([10, 20, 50, 100, 200, 500, 1000, 2000]); ax.set_xticklabels(["10", "20", "50", "100", "200", "500", "1,000", "2,000"], fontsize=8, color=MUTED)
ax.set_xlabel("Exchange rate N*: surveyed people a persona regression needs to match the model (log scale)", fontsize=7.5, color=MUTED)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#cccccc"); ax.tick_params(axis="y", length=0); ax.grid(axis="x", color="#eeeeee", lw=0.8, zorder=0)
fig.tight_layout(); fig.savefig("figures/fig-exchange-rate.png", facecolor="white"); print("ok")
