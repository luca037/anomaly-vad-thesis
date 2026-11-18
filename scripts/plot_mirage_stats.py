"""
Per-object statistics of the MVTec split of the MIRAGE dataset.

Reads resources/mvtec_generation_tracking.csv and produces a two-panel
figure (one row per panel, shared x-axis):

  1. number of images per object        (500 for every object);
  2. number of defect groups / unique prompts per object.

The two quantities in the second panel are identical in this dataset: each
defect group has exactly one description, so the number of unique prompts
equals the number of defect groups.

Objects are grouped into textures and objects, as in the MVTec figure.

Usage:
    uv run python scripts/plot_mirage_stats.py
"""

import csv
from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np

CSV = "resources/mvtec_generation_tracking.csv"
OUT = "img/chap2/mirage_statistics.pdf"

textures = ["carpet", "grid", "leather", "tile", "wood"]
objects = ["bottle", "cable", "capsule", "hazelnut", "metal_nut",
           "pill", "screw", "toothbrush", "transistor", "zipper"]
order = textures + objects


def pretty(name):
    return name.replace("_", " ").capitalize()


# ---------------------------------------------------------------------------
# parse the csv
# ---------------------------------------------------------------------------
images = defaultdict(int)
defects = defaultdict(set)
prompts = defaultdict(set)

with open(CSV, newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        obj = row["object"]
        images[obj] += 1
        defect, _, description = row["defect_synonym"].partition(":")
        defects[obj].add(defect.strip())
        prompts[obj].add(description.strip())

n_images = [images[o] for o in order]
n_defects = [len(defects[o]) for o in order]
n_prompts = [len(prompts[o]) for o in order]

assert n_defects == n_prompts, "defect groups and unique prompts differ"

print("object        images  defects  prompts")
for o, a, b, c in zip(order, n_images, n_defects, n_prompts):
    print(f"{o:12} {a:>6} {b:>8} {c:>8}")

# ---------------------------------------------------------------------------
# figure
# ---------------------------------------------------------------------------
x = np.arange(len(order))
sep = len(textures) - 0.5

fig, axes = plt.subplots(
    2, 1, figsize=(8.5, 5.0), sharex=True,
    gridspec_kw={"height_ratios": [1.3, 1.0], "hspace": 0.12},
)

panels = [
    (axes[0], n_images, "#4C72B0", "Number of images", 600),
    (axes[1], n_defects, "#8172B2", "Defect groups / prompts", 12),
]

for ax, values, color, ylabel, ymax in panels:
    ax.bar(x, values, 0.55, color=color)
    for xi, val in zip(x, values):
        ax.text(xi, val + ymax * 0.02, str(val), ha="center", va="bottom",
                fontsize=7)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, ymax)
    ax.grid(axis="y", alpha=0.25, linewidth=0.5)
    ax.set_axisbelow(True)
    ax.axvline(sep, color="0.6", linewidth=0.8, linestyle="--")

axes[-1].set_xticks(x)
axes[-1].set_xticklabels([pretty(o) for o in order], rotation=45, ha="right")

axes[0].text(sep / 2, 1.02, "Textures", transform=axes[0].get_xaxis_transform(),
             ha="center", va="bottom", fontsize=9)
axes[0].text((sep + len(order) - 1) / 2, 1.02, "Objects",
             transform=axes[0].get_xaxis_transform(), ha="center", va="bottom",
             fontsize=9)

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
print(f"saved {OUT}")
fig.savefig("/tmp/mirage_stats_preview.png", dpi=170, bbox_inches="tight")
