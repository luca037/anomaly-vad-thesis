"""
Grid of one generated defect per MVTec category from the MIRAGE dataset.

Downloads the first image (`general_0000.png`) of each MVTec object from the
public HuggingFace dataset `visualanom/mirage_mvtec_visa` and arranges the 15
images in a 5 x 3 grid (5 columns, 3 rows): textures first, then objects, as
in the MVTec figure.

Usage:
    uv run python scripts/plot_mirage_grid.py
"""

import os
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

BASE = ("https://huggingface.co/datasets/visualanom/mirage_mvtec_visa/"
        "resolve/main/mvtec")
CACHE = "/tmp/mirage_imgs"
OUT = "img/chap2/mirage_examples.pdf"            # 5 columns x 3 rows
OUT_VERTICAL = "img/chap2/mirage_examples_vertical.pdf"  # 3 columns x 5 rows

textures = ["carpet", "grid", "leather", "tile", "wood"]
objects = ["bottle", "cable", "capsule", "hazelnut", "metal_nut",
           "pill", "screw", "toothbrush", "transistor", "zipper"]
order = textures + objects

os.makedirs(CACHE, exist_ok=True)


def pretty(name):
    return name.replace("_", " ").capitalize()


def fetch(obj):
    path = os.path.join(CACHE, f"{obj}.png")
    if not os.path.exists(path):
        url = f"{BASE}/{obj}/images/general_0000.png"
        print("downloading", url)
        urllib.request.urlretrieve(url, path)
    return path


fig, axes = plt.subplots(3, 5, figsize=(10.0, 6.4))
for obj, ax in zip(order, axes.flat):
    img = Image.open(fetch(obj)).convert("RGB")
    img.thumbnail((400, 400), Image.LANCZOS)
    ax.imshow(np.asarray(img))
    ax.set_title(pretty(obj), fontsize=10)
    ax.axis("off")

fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
print(f"saved {OUT}")
fig.savefig("/tmp/mirage_grid_preview.png", dpi=150, bbox_inches="tight")


# ---------------------------------------------------------------------------
# portrait version: 3 columns x 5 rows
# ---------------------------------------------------------------------------
fig2, axes2 = plt.subplots(5, 3, figsize=(7.0, 11.0))
for obj, ax in zip(order, axes2.flat):
    img = Image.open(fetch(obj)).convert("RGB")
    img.thumbnail((400, 400), Image.LANCZOS)
    ax.imshow(np.asarray(img))
    ax.set_title(pretty(obj), fontsize=11)
    ax.axis("off")

fig2.tight_layout()
fig2.savefig(OUT_VERTICAL, bbox_inches="tight")
print(f"saved {OUT_VERTICAL}")
fig2.savefig("/tmp/mirage_grid_vertical_preview.png", dpi=150, bbox_inches="tight")
