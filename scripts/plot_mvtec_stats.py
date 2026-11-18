"""
Per-category statistics of the MVTec AD dataset.

Reproduces the relevant columns of Table 1 of the MVTec AD paper
(Bergmann et al., CVPR 2019) as a two-panel figure:

  - top panel : grouped bars for # train, # test (good), # test (defective),
                with a logarithmic y-axis;
  - bottom panel : number of defect groups per category.

The two panels share the x-axis. Categories are grouped into textures and
objects, as in the original paper.

Usage:
    uv run python scripts/plot_mvtec_stats.py
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# data (from Table 1 of the MVTec AD paper)
# ---------------------------------------------------------------------------
textures = ["Carpet", "Grid", "Leather", "Tile", "Wood"]
objects = ["Bottle", "Cable", "Capsule", "Hazelnut", "Metal nut",
           "Pill", "Screw", "Toothbrush", "Transistor", "Zipper"]
categories = textures + objects

train = np.array([280, 264, 245, 230, 247,
                  209, 224, 219, 391, 220, 267, 320, 60, 213, 240])
test_good = np.array([28, 21, 32, 33, 19,
                      20, 58, 23, 40, 22, 26, 41, 12, 60, 32])
test_defective = np.array([89, 57, 92, 84, 60,
                           63, 92, 109, 70, 93, 141, 119, 30, 40, 119])
defect_groups = np.array([5, 5, 5, 5, 5,
                          3, 8, 5, 4, 4, 7, 5, 1, 4, 7])

assert train.sum() == 3629
assert test_good.sum() == 467
assert test_defective.sum() == 1258
assert defect_groups.sum() == 73

x = np.arange(len(categories))
width = 0.27
sep = len(textures) - 0.5          # separator between textures and objects

colors = {"train": "#4C72B0", "good": "#55A868", "defective": "#C44E52"}
out = "img/chap2/mvtec_statistics.pdf"

# ---------------------------------------------------------------------------
# figure
# ---------------------------------------------------------------------------
fig, (ax1, ax2) = plt.subplots(
    2, 1, figsize=(9.0, 5.6), sharex=True,
    gridspec_kw={"height_ratios": [2.6, 1.0], "hspace": 0.08},
)

# --- top panel: image counts, log scale ---
ax1.bar(x - width, train, width, label="Train (normal)", color=colors["train"])
ax1.bar(x, test_good, width, label="Test (good)", color=colors["good"])
ax1.bar(x + width, test_defective, width, label="Test (defective)",
        color=colors["defective"])

# exact value on top of every bar
for xi, vals in zip(x, zip(train, test_good, test_defective)):
    for off, val in zip((-width, 0.0, width), vals):
        ax1.text(xi + off, val * 1.07, str(val), ha="center", va="bottom",
                 fontsize=5.2)

ax1.set_yscale("log")
ax1.set_ylim(10, 1000)
ax1.set_ylabel("Number of images (log scale)")
ax1.legend(ncol=3, frameon=False, loc="upper left")
ax1.grid(axis="y", which="both", alpha=0.25, linewidth=0.5)
ax1.set_axisbelow(True)
ax1.axvline(sep, color="0.6", linewidth=0.8, linestyle="--")

# --- bottom panel: defect groups ---
ax2.bar(x, defect_groups, 0.5, color="#8172B2")
for xi, val in zip(x, defect_groups):
    ax2.text(xi, val + 0.15, str(val), ha="center", va="bottom", fontsize=8)
ax2.set_ylim(0, 9.5)
ax2.set_ylabel("Defect groups")
ax2.grid(axis="y", alpha=0.25, linewidth=0.5)
ax2.set_axisbelow(True)
ax2.axvline(sep, color="0.6", linewidth=0.8, linestyle="--")

# --- shared x-axis ---
ax2.set_xticks(x)
ax2.set_xticklabels(categories, rotation=45, ha="right")

# group labels over the two halves
ax1.text((sep) / 2, 1.02, "Textures", transform=ax1.get_xaxis_transform(),
         ha="center", va="bottom", fontsize=9)
ax1.text((sep + len(categories) - 1) / 2, 1.02, "Objects",
         transform=ax1.get_xaxis_transform(), ha="center", va="bottom",
         fontsize=9)

fig.tight_layout()
fig.savefig(out, bbox_inches="tight")
print(f"saved {out}")

# raster preview for inspection
fig.savefig("/tmp/mvtec_stats_preview.png", dpi=170, bbox_inches="tight")
