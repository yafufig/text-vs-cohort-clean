"""Plot the registered H16-G reserve and external 100NP aggregates without recomputing results."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator

HERE = Path(__file__).resolve().parent
A = HERE.parent
RESERVE = json.loads((A / "h16g-reserve.json").read_text())
NP100 = json.loads((A / "h16g-100np.json").read_text())

WIDE = json.loads((A / "h16g-wide-ipip.json").read_text())["reserve"]["N"]
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#D55E00", "#009E73", "#666666"
plt.rcParams.update({"font.size": 8, "axes.labelsize": 8.5, "axes.titlesize": 9,
                     "legend.fontsize": 8, "xtick.labelsize": 8, "ytick.labelsize": 8})


def series(curve):
    rows = sorted((int(n), row) for n, row in curve.items())
    x = [n for n, _ in rows]
    y = [row["delta"] for _, row in rows]
    low = [row["delta"] - row["ci95"][0] for _, row in rows]
    high = [row["ci95"][1] - row["delta"] for _, row in rows]
    return x, y, [low, high]


fig, ax = plt.subplots(figsize=(7.0, 3.5))
for curve, color, marker, label in (
    (RESERVE["H16G"]["curve"], BLUE, "o", "IPIP-5 reserve, original P1/P4 envelope (800 people)"),
    (NP100["H16G_100NP"]["curve"], ORANGE, "s", "100NP external, original P1/P4 envelope (245 people)"),
):
    x, y, errors = series(curve)
    ax.errorbar(x, y, yerr=errors, color=color, marker=marker, ms=4.5, lw=1.2,
                capsize=2.5, label=label, zorder=3)

wide = NP100["S_wide_100"]
ax.errorbar([100], [wide["delta"]],
            yerr=[[wide["delta"] - wide["ci95"][0]], [wide["ci95"][1] - wide["delta"]]],
            color=GREEN, marker="D", ms=6, lw=1.5, capsize=3,
            label="100NP at N = 100, tuned/wide envelope", zorder=4)
xs = [50, 100, 200]
rw = [WIDE[str(n)]["wide"] for n in xs]
ax.errorbar([n * 1.06 for n in xs], [r["delta"] for r in rw],
            yerr=[[r["delta"] - r["ci95"][0] for r in rw], [r["ci95"][1] - r["delta"] for r in rw]],
            color="#003366", marker="D", ms=5, lw=1.4, capsize=3,
            label="IPIP-5 reserve, tuned/wide envelope (post hoc)", zorder=4)
ax.axhline(0, color=GREY, lw=0.8, ls=(0, (4, 2)), zorder=1)
ax.axvline(100, color="#bbbbbb", lw=0.7, ls=":", zorder=1)
ax.set_xscale("log")
ticks = [2, 5, 10, 20, 50, 100, 200]
ax.xaxis.set_major_locator(FixedLocator(ticks))
ax.xaxis.set_minor_locator(NullLocator())
ax.xaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}"))
ax.set_xlim(1.8, 240)
ax.set_xlabel("Calibration/cohort size N (log scale)")
ax.set_ylabel("ΔMSE: Gemma-cal − cohort envelope")
ax.set_title("Calibrated Gemma: ahead of the untuned cohort, behind the tuned one")
ax.grid(axis="y", color="#e8e8e8", lw=0.6)
ax.set_axisbelow(True)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.legend(loc="upper right", frameon=False)
fig.tight_layout()
out = HERE / "h16g-cohort-envelope.png"
fig.savefig(out, dpi=300, facecolor="white")
plt.close(fig)
print(out)
print("IPIP-5 reserve N=100", RESERVE["H16G"]["delta_100"], RESERVE["H16G"]["ci95_100"])
print("100NP original N=100", NP100["H16G_100NP"]["delta_100"], NP100["H16G_100NP"]["ci95_100"])
print("100NP wide N=100", wide["delta"], wide["ci95"])
