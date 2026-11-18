"""
Figure 9.9 -- "Image classification out of the box" (CLIP).

Recreates the *upper* part of the Figure 9.9 illustration from *The Welch Labs
Illustrated Guide to AI*, Chapter 9 (page 300): an image and a text caption are
each pushed through their own encoder, producing two vectors, and the cosine
similarity between those two vectors is read off.

The lower half of the book figure (a long "top matches" table) is deliberately
omitted -- only the CLIP inference diagram is drawn.

Outputs (in ./output):
    fig9_9.pdf  -- vector illustration (the cat photo is the only raster part)
    fig9_9.png  -- raster preview

Run from anywhere with:  uv run python figures/fig_9_9/make_fig_9_9.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, PathPatch
from matplotlib.path import Path as MPath
from PIL import Image

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
CAT_IMAGE = HERE / "assets" / "cat.png"

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

# --- palette (sampled from the book) --------------------------------------- #
GREEN = (0.37, 0.55, 0.38)          # image encoder / image vector
GREEN_FILL = (0.87, 0.90, 0.84)
PURPLE = (0.32, 0.26, 0.57)         # text encoder / text vector
PURPLE_FILL = (0.92, 0.89, 0.96)
BROWN = (0.56, 0.52, 0.44)          # arrows, connectors, cosine box border
GRAY = (0.30, 0.30, 0.30)           # caption text
DARK = (0.25, 0.24, 0.23)           # cosine value

# --- layout (in data units; the canvas is CANVAS_W x CANVAS_H) -------------- #
CANVAS_W, CANVAS_H = 14.0, 6.0
FIG_W = 14.0                        # inches; height follows the canvas aspect

IMG_ROW = 4.50                      # y of the image row
TXT_ROW = 1.40                      # y of the text row

CAT_X0, CAT_X1 = 0.70, 2.85         # cat photo
ENC_X0, ENC_X1 = 3.95, 5.45         # both encoder trapezoids
ENC_H = 2.20                        # full (left) height of a trapezoid
ENC_INSET = 0.44                    # how much the right edge shrinks

ARROW_X0 = 3.05                     # gap arrows (tail -> head)
ARROW_X1 = 3.75
ARROW2_X0, ARROW2_X1 = 5.65, 6.35   # encoder -> vector arrows

VEC_X0, VEC_X1 = 6.55, 10.61        # embedding vectors

BOX_X0, BOX_X1 = 12.20, 13.8       # cosine similarity box
BOX_CY = (IMG_ROW + TXT_ROW) / 2
BOX_H = 0.72

IMG_VEC = r"0.21\;\;-0.12\;\;\cdots\;\;0.71"
TXT_VEC = r"0.23\;\;-0.14\;\;\cdots\;\;0.75"
COS_VALUE = "0.2784"

# --- sizes ------------------------------------------------------------------ #
ENC_FS = 15
VEC_FS = 22
COS_FS = 20
COSLABEL_FS = 13
TEXT_FS = 21
ARROW_LW = 5.5
ARROW_HEAD = 30
CONN_LW = 2.4
CONN_HEAD = 20
CORNER = 0.18                       # cat image corner rounding


# --------------------------------------------------------------------------- #
# Drawing helpers
# --------------------------------------------------------------------------- #

def draw_image(ax, path, x0, x1, y0, y1, rounding=CORNER, zorder=2):
    """Show a photo clipped to a rounded rectangle."""
    img = np.asarray(Image.open(path).convert("RGB"))
    extent = (x0, x1, y0, y1)
    artist = ax.imshow(img, extent=extent, aspect="auto", zorder=zorder,
                       interpolation="bilinear")
    clip = FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0,
        boxstyle=f"round,pad=0,rounding_size={rounding}",
        transform=ax.transData, fc="none", ec="none", mutation_aspect=1.0)
    ax.add_patch(clip)
    artist.set_clip_path(clip)


def draw_encoder(ax, x0, x1, cy, height, inset, fill, edge, label):
    """A funnel/trapezoid encoder with a bold two-line label."""
    h = height / 2.0
    verts = [(x0, cy - h), (x1, cy - h + inset), (x1, cy + h - inset),
             (x0, cy + h), (x0, cy - h)]
    ax.add_patch(plt.Polygon(verts, closed=True, facecolor=fill,
                             edgecolor=edge, lw=2.4, zorder=2))
    ax.text((x0 + x1) / 2 - 0.05, cy, label, ha="center", va="center",
            fontsize=ENC_FS, fontweight="bold", color=edge, zorder=3,
            linespacing=1.15)


def draw_arrow(ax, p0, p1, color=BROWN, lw=ARROW_LW, head=ARROW_HEAD, zorder=4):
    ax.add_patch(FancyArrowPatch(
        p0, p1, arrowstyle="-|>", mutation_scale=head, color=color, lw=lw,
        shrinkA=0, shrinkB=0, joinstyle="miter", capstyle="butt", zorder=zorder))


def draw_vector(ax, x0, x1, cy, body, color):
    """A wide bracketed vector, e.g. ``[ 0.21  -0.12  ...  0.71 ]``."""
    ax.text((x0 + x1) / 2, cy, rf"$\left[\;\;{body}\;\;\right]$",
            ha="center", va="center", fontsize=VEC_FS, color=color, zorder=3)


def draw_connector(ax, p0, p1, color=BROWN):
    """A smooth S-curve from a vector to the cosine box (arrow points right)."""
    x0, y0 = p0
    x1, y1 = p1
    dx = x1 - x0
    verts = [(x0, y0), (x0 + 0.55 * dx, y0), (x1 - 0.55 * dx, y1), (x1, y1)]
    path = MPath(verts, [MPath.MOVETO, MPath.CURVE4, MPath.CURVE4, MPath.CURVE4])
    ax.add_patch(FancyArrowPatch(path=path, arrowstyle="-|>",
                                 mutation_scale=CONN_HEAD, color=color,
                                 lw=CONN_LW, shrinkA=0, shrinkB=0, zorder=3))


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    fig, ax = plt.subplots(figsize=(FIG_W, FIG_W * CANVAS_H / CANVAS_W))

    # --- image branch ------------------------------------------------------ #
    draw_image(ax, CAT_IMAGE, CAT_X0, CAT_X1, IMG_ROW - ENC_H / 2,
               IMG_ROW + ENC_H / 2)

    draw_arrow(ax, (ARROW_X0, IMG_ROW), (ARROW_X1, IMG_ROW))
    draw_encoder(ax, ENC_X0, ENC_X1, IMG_ROW, ENC_H, ENC_INSET,
                 GREEN_FILL, GREEN, "IMAGE\nENCODER")
    draw_arrow(ax, (ARROW2_X0, IMG_ROW), (ARROW2_X1, IMG_ROW))
    draw_vector(ax, VEC_X0, VEC_X1, IMG_ROW, IMG_VEC, GREEN)

    # --- text branch ------------------------------------------------------- #
    ax.text((CAT_X0 + CAT_X1) / 2, TXT_ROW,
            r"“A photo of a $\mathbf{cat}$”", ha="center", va="center",
            fontsize=TEXT_FS, color=GRAY, zorder=3)

    draw_arrow(ax, (ARROW_X0 + 0.1, TXT_ROW), (ARROW_X1 + 0.1, TXT_ROW))
    draw_encoder(ax, ENC_X0, ENC_X1, TXT_ROW, ENC_H, ENC_INSET,
                 PURPLE_FILL, PURPLE, "TEXT\nENCODER")
    draw_arrow(ax, (ARROW2_X0, TXT_ROW), (ARROW2_X1, TXT_ROW))
    draw_vector(ax, VEC_X0, VEC_X1, TXT_ROW, TXT_VEC, PURPLE)

    # --- cosine similarity ------------------------------------------------- #
    draw_connector(ax, (VEC_X1 + 0.15, IMG_ROW), (BOX_X0, BOX_CY + 0.16))
    draw_connector(ax, (VEC_X1 + 0.15, TXT_ROW), (BOX_X0, BOX_CY - 0.16))

    ax.add_patch(FancyBboxPatch(
        (BOX_X0, BOX_CY - BOX_H / 2), BOX_X1 - BOX_X0, BOX_H,
        boxstyle="round,pad=0,rounding_size=0.14", fc="white", ec=BROWN,
        lw=2.4, zorder=4))
    ax.text((BOX_X0 + BOX_X1) / 2, BOX_CY, COS_VALUE, ha="center", va="center",
            fontsize=COS_FS, color=DARK, zorder=5)
    ax.text((BOX_X0 + BOX_X1) / 2, BOX_CY - BOX_H / 2 - 0.32,
            "COSINE SIMILARITY", ha="center", va="center",
            fontsize=COSLABEL_FS, fontweight="bold", color=BROWN, zorder=5)

    # --- canvas ------------------------------------------------------------ #
    ax.set_xlim(0, CANVAS_W)
    ax.set_ylim(0, CANVAS_H)
    ax.axis("off")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def main():
    fig = make_figure()
    fig.savefig(OUT / "fig9_9.pdf", dpi=300)
    fig.savefig(OUT / "fig9_9.png", dpi=200)
    plt.close(fig)
    print("Wrote Figure 9.9 to", OUT)


if __name__ == "__main__":
    main()
