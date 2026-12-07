"""Draw Figure C1 from the finished direct-English score manifest only."""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
DATA = json.loads((HERE.parent / "direct-english-scores.json").read_text())
OUTPUT = HERE / "direct-english-four-runs.png"

assert DATA["direct_english_adaptation"] is True
assert DATA["translation_used_for_adapted"] is False
assert DATA["source_sha256"] == "96fc66fa98f471bbc80ffa61d807c8ed2ef2a6b2de3ed1dca28439fdaa7d2f26"
assert len(DATA["runs"]) == 4 and DATA["passed_runs"] == 4
for run in DATA["runs"]:
    assert run["primary"]["valid"] == 100 and run["secondary"]["valid"] == 50
    assert run["primary"]["improvement_decision"] is True

plt.rcParams.update({
    "font.size": 8, "axes.titlesize": 8.5, "axes.labelsize": 8,
    "xtick.labelsize": 7.5, "ytick.labelsize": 7.5, "legend.fontsize": 7.5,
    "savefig.dpi": 300,
})
slots = [f"slot-{run['slot']}" for run in DATA["runs"]]
x = np.arange(len(slots))
original = [run["primary"]["original_primary_mean"] for run in DATA["runs"]]
adapted = [run["primary"]["adapted_primary_mean"] for run in DATA["runs"]]
difference = [run["primary"]["paired_primary_difference"] for run in DATA["runs"]]
intervals = np.array([
    [run["primary"]["paired_primary_difference"] - run["primary"]["paired_primary_ci95_by_item"][0],
     run["primary"]["paired_primary_ci95_by_item"][1] - run["primary"]["paired_primary_difference"]]
    for run in DATA["runs"]
]).T

fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.2))
width = 0.34
axes[0].bar(x - width / 2, original, width, label="Original", color="#8a8a8a")
axes[0].bar(x + width / 2, adapted, width, label="Direct adapted", color="#0072B2")
axes[0].set_xticks(x, slots)
axes[0].set_ylim(0, 5.35)
axes[0].set_ylabel("Primary score / 5")
axes[0].set_title("A. Original and direct adapted English")
axes[0].legend(frameon=False, loc="upper left")
axes[0].grid(axis="y", color="#e8e8e8", lw=0.6)
axes[0].set_axisbelow(True)

axes[1].errorbar(x, difference, yerr=intervals, fmt="o", ms=5, color="#0072B2",
                 ecolor="#1a1a1a", elinewidth=1.1, capsize=4)
for index, value in enumerate(difference):
    axes[1].annotate(f"{value:.3f}", (x[index], value), xytext=(0, 8),
                     textcoords="offset points", ha="center", fontsize=7.5)
axes[1].axhline(0, color="#1a1a1a", lw=0.8)
axes[1].set_xticks(x, slots)
axes[1].set_ylim(0, 4.1)
axes[1].set_ylabel("Adapted − original")
axes[1].set_title("B. Paired difference with 95% CI")
axes[1].grid(axis="y", color="#e8e8e8", lw=0.6)
axes[1].set_axisbelow(True)

for ax in axes:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
fig.suptitle("Four direct English Adaptive Data runs (Qwen judge, 100 holdout pairs per run)", fontsize=9)
fig.tight_layout(rect=(0, 0, 1, 0.95))
fig.savefig(OUTPUT, bbox_inches="tight")
print(OUTPUT)
