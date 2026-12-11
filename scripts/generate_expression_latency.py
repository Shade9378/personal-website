"""Render CPU latency results from expression-game/output/training_results.md."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({"font.family": "Arial", "font.size": 13, "svg.fonttype": "none",
                     "svg.hashsalt": "portfolio-results", "axes.spines.top": False,
                     "axes.spines.right": False, "axes.spines.left": False,
                     "axes.edgecolor": "#cccccc", "text.color": "#111111",
                     "axes.labelcolor": "#383838"})
fig, ax = plt.subplots(figsize=(10, 5))
x = np.arange(3)
groups = [
    ("FP32", [4.01, 1.46, 4.20], [0.90, 0.44, 0.88], "#1f57d6"),
    ("FP16", [7.52, 2.87, 14.84], [1.06, 0.51, 3.26], "#16827b"),
    ("INT8", [12.30, 1.88, 17.39], [6.09, 0.63, 2.27], "#bb6428"),
]
for i, (label, means, deviations, color) in enumerate(groups):
    positions = x + (i - 1) * 0.25
    ax.bar(positions, means, 0.25, yerr=deviations, capsize=4,
           label=label, color=color, error_kw={"elinewidth": 1})
    for position, mean, deviation in zip(positions, means, deviations):
        ax.text(position, mean + deviation + 0.35, f"{mean:.2f}",
                ha="center", fontsize=10)
ax.set_xticks(x, ["ResNet18", "MobileNetV3-Small", "EfficientNet-B0"])
ax.set_ylabel("CPU inference latency (ms)")
ax.set_ylim(0, 24)
ax.set_axisbelow(True)
ax.grid(axis="y", color="#e8e8e8")
ax.tick_params(length=0, pad=9)
ax.legend(ncol=3, frameon=False, loc="upper left")
fig.savefig(Path("public/images/expression-game/cpu-latency.svg"),
            bbox_inches="tight", metadata={"Date": None})
plt.close(fig)