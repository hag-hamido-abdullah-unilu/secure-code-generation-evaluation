"""Visualize the recorded bachelor project evaluation results.

This script was added during post-graduation portfolio preparation.
It uses the original reported results without modifying them.
"""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = ROOT / "results" / "method-comparison.csv"
OUTPUT_FILE = ROOT / "figures" / "method-comparison.png"

with CSV_FILE.open(encoding="utf-8-sig", newline="") as file:
    rows = list(csv.DictReader(file))

methods = [row["Method"] for row in rows]

vulnerability = [
    float(row["Vulnerability_Rate"]) * 100 for row in rows
]

pcs_all = [
    float(row["PCS_All"]) * 100 for row in rows
]

pcs_safe = [
    float(row["PCS_Safe_Only"]) * 100 for row in rows
]

x = list(range(len(methods)))
width = 0.24

fig, ax = plt.subplots(figsize=(11, 6))

bars1 = ax.bar(
    [i - width for i in x],
    vulnerability,
    width,
    label="Vulnerability Rate"
)

bars2 = ax.bar(
    x,
    pcs_all,
    width,
    label="PCS All"
)

bars3 = ax.bar(
    [i + width for i in x],
    pcs_safe,
    width,
    label="PCS Safe Only"
)

for bars in (bars1, bars2, bars3):
    ax.bar_label(bars, fmt="%.0f%%", padding=4)

ax.set_title(
    "Secure Code Generation - Method Comparison",
    fontsize=15,
    fontweight="bold",
    pad=20
)

ax.set_ylabel("Score (%)")
ax.set_xticks(x)
ax.set_xticklabels(methods)
ax.set_ylim(0, 110)

ax.legend(loc="upper center", ncol=3)
ax.grid(axis="y", alpha=0.2)
ax.set_axisbelow(True)

ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

fig.text(
    0.5,
    0.04,
    "120 generated outputs | 8 security tasks | 3 experimental setups",
    ha="center",
    fontsize=10
)

fig.text(
    0.5,
    0.015,
    "PCS Safe Only: task-level average with N/A treated as zero.",
    ha="center",
    fontsize=9
)

fig.tight_layout(rect=(0, 0.08, 1, 1))

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

fig.savefig(OUTPUT_FILE, dpi=300, bbox_inches="tight")
plt.close(fig)

print(f"Figure saved to: {OUTPUT_FILE}")
