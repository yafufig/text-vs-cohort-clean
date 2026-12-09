"""Figure 1 of the short paper: cohort curves with the frozen and the tuned ridge penalty against recalibrated Gemma (v3.23)."""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

H = Path(__file__).resolve().parent; D = json.loads((H.parent / "h16g-wide-ipip.json").read_text())
S = [("P4", "Ridge, frozen penalty", "#f2a600", "s", "--"), ("P1", "Item mean", "#00b894", "^", "--"),
     ("Gemma-cal", "Recalibrated Gemma-4-31B", "#f47230", "o", "-"), ("P4-CV", "Ridge, tuned penalty", "#257de0", "D", "-")]
plt.rcParams.update({"font.family": "Helvetica", "font.size": 9, "axes.edgecolor": "#999999", "text.color": "#191919", "xtick.color": "#666666", "ytick.color": "#666666"})
fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.5), sharey=True); N = ["50", "100", "200"]
for a, (k, t) in zip(ax, (("reserve", "Reserve sample, 800 people"), ("ipip5-all", "First sealed sample, 1,600 people"))):
    for key, lab, col, mk, ls in S:
        a.plot(range(3), [D[k]["N"][n]["median_mse"][key] for n in N], color=col, marker=mk, ms=6.5, lw=2, ls=ls, label=lab, mec="white", mew=1, clip_on=False)
    a.set_xticks(range(3), N); a.set_title(t, loc="left", fontsize=9.5, color="#191919"); a.set_xlabel("People in the cohort (N)", color="#666666")
    a.grid(axis="y", color="#e7e7e7", lw=.8); a.set_axisbelow(True); a.spines[["top", "right", "left"]].set_visible(False); a.tick_params(length=0); a.margins(x=.08)
ax[0].set_ylabel("Mean squared error (lower is better)", color="#666666")
h, l = ax[0].get_legend_handles_labels(); fig.legend(h, l, loc="upper center", ncol=4, frameon=False, fontsize=8.5, handlelength=2.6)
fig.tight_layout(rect=(0, 0, 1, .92)); fig.savefig(H / "short-fig1-weak-rival.png", dpi=220); print("ok")
