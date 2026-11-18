"""
Split the MVTec AD category grid (Figure 2 of the original paper) into three
horizontal strips and downsample them.

The strips are:
  1. textures (Carpet, Grid, Leather, Tile, Wood),
  2. objects, first half (Bottle, Cable, Capsule, Hazelnut, Metal nut),
  3. objects, second half (Pill, Screw, Toothbrush, Transistor, Zipper).

The source is the embedded raster image inside resources/mvtec_ad.pdf.

Usage:
    uv run python scripts/split_mvtec_figure.py
"""

import io

import pymupdf
from PIL import Image

SRC = "resources/mvtec_ad.pdf"
PAGE = 2            # 0-indexed page that contains Figure 2
IMG_INDEX = 0
TARGET_WIDTH = 1200  # source width is 1987 px; downsample to keep the PDF small
# boundaries found from the near-white gaps between the three blocks
SPLITS = [0.0, 0.334, 0.668, 1.0]
OUT = [
    "img/chap2/mvtec_textures.pdf",
    "img/chap2/mvtec_objects_1.pdf",
    "img/chap2/mvtec_objects_2.pdf",
]

doc = pymupdf.open(SRC)
xref = doc[PAGE].get_images(full=True)[IMG_INDEX][0]
img = doc.extract_image(xref)
im = Image.open(io.BytesIO(img["image"])).convert("RGB")
w, h = im.size
print("source image:", w, "x", h)

for i in range(3):
    top = int(SPLITS[i] * h)
    bot = int(SPLITS[i + 1] * h)
    strip = im.crop((0, top, w, bot))
    scale = TARGET_WIDTH / w
    strip = strip.resize((TARGET_WIDTH, round(strip.height * scale)), Image.LANCZOS)
    strip.save(OUT[i], "PDF", resolution=150)
    print("saved", OUT[i], strip.size)

    # raster previews for inspection
    strip.save(f"/tmp/mvtec_strip_{i + 1}.png")
