"""
Figure 9.22 -- "One DDPM Step".

Recreates the illustration from *The Welch Labs Illustrated Guide to AI*,
Chapter 9 (Diffusion), page 312.

The book shows a single point taking **one** DDPM generation step over the
model's learned vector field: starting at a random location the point first
follows the model's output (blue step) and then takes a random noise step
(gray step), landing at the red dot.  The background is the model's denoising
field at the noise level of that step, computed analytically from a Gaussian
kernel density estimate of the 100-point spiral dataset (no training needed).

Outputs (in ./output):
    fig9_22.pdf  -- vector illustration
    fig9_22.png  -- raster preview

Run from anywhere with:  uv run python figures/fig_9_22/make_fig_9_22.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

from thesis_figures import style
from thesis_figures.toy_data import denoising_field, swissroll

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

# --- the plot window ------------------------------------------------------- #
X_MIN, X_MAX = -2.00, 0.02        # window (the spiral sits at the origin,
Y_MIN, Y_MAX = 0.00, 2.08         # so the origin is the bottom-right corner)
AXIS_LIM = 1.25                   # axes are drawn as a cross +/- this value;
                                  # only the upper-left quadrant is in view

# --- the model's vector field ---------------------------------------------- #
FIELD_SIGMA = 0.50                # bandwidth of the KDE -> coarse (high t) field
GRID_STEP = 0.10                  # arrows every 0.1 units
ARROW_SCALE = 16.0                # larger -> shorter arrows (length = 1/scale)
ARROW_WIDTH = 0.0024

# --- the single DDPM step --------------------------------------------------- #
START = (-1.60, 1.80)             # the randomly chosen starting point
MODEL_STEP = 0.29                 # length of the blue (model) step
NOISE_STEP = 0.43                 # length of the gray (random) step
NOISE_ANGLE_DEG = -124.0          # direction of the random step (book: down-left)

# --- palette (sampled from the book) --------------------------------------- #
ARROW_COLOR = (0.723, 0.693, 0.585)   # olive/tan vector field
TAN = (0.808, 0.786, 0.720)           # spiral dots / axes / label boxes
GRAY = (0.482, 0.474, 0.472)          # random step
BLUE = (0.054, 0.684, 0.922)          # model step + its label
RED = (0.929, 0.110, 0.141)           # endpoint
BLACK = (0.137, 0.122, 0.125)         # starting point + labels

# --- sizes / widths --------------------------------------------------------- #
BLACK_DOT_SIZE = 150
RED_DOT_SIZE = 150
DOT_SIZE = 68                     # spiral dataset dots
STEP_LW = 2.6                     # blue / gray step arrows
STEP_HEAD = 20                    # step-arrow head size
AXIS_LW = 1.6
HEADER_FS = 11.5
COORD_FS = 11.5

# --- label boxes (centre x, centre y, width, height) in data units ---------- #
START_BOX = (-1.30, 1.85, 0.46, 0.15)
STEP_BOX = (-1.15, 1.69, 0.5, 0.16)
RANDOM_BOX = (-1.29, 1.40, 0.4, 0.09)

BOX_ROUND = 0.035


# --------------------------------------------------------------------------- #
# Drawing helpers
# --------------------------------------------------------------------------- #

def draw_label(ax, box, header, sub, color, fs=HEADER_FS):
    """A rounded tan label box with a bold header and an optional sub-line."""
    cx, cy, w, h = box
    ax.add_patch(FancyBboxPatch(
        (cx - w / 2, cy - h / 2), w, h,
        boxstyle=f"round,pad=0,rounding_size={BOX_ROUND}",
        fc=TAN, ec="none", zorder=7, mutation_aspect=1.0))
    if sub:
        ax.text(cx, cy + h * 0.19, header, ha="center", va="center",
                fontsize=fs, fontweight="bold", color=color, zorder=8)
        ax.text(cx, cy - h * 0.22, sub, ha="center", va="center",
                fontsize=COORD_FS, color=color, zorder=8)
    else:
        ax.text(cx, cy, header, ha="center", va="center",
                fontsize=fs, fontweight="bold", color=color, zorder=8)


def draw_step(ax, p0, p1, color, lw=STEP_LW, zorder=9):
    ax.add_patch(FancyArrowPatch(
        p0, p1, arrowstyle="-|>", mutation_scale=STEP_HEAD, color=color,
        lw=lw, shrinkA=0, shrinkB=0, zorder=zorder,
        joinstyle="miter", capstyle="butt"))


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    data = swissroll()

    fig, ax = plt.subplots(figsize=(7.0, 7.2))

    # --- the model's vector field (unit arrows on a regular grid) ---------- #
    xs = np.arange(X_MIN, X_MAX + 1e-9, GRID_STEP)
    ys = np.arange(Y_MIN, 1.90 + 1e-9, GRID_STEP)
    X, Y = np.meshgrid(xs, ys)
    grid = np.stack([X.ravel(), Y.ravel()], axis=1)
    vec = denoising_field(grid, data, FIELD_SIGMA)
    vec /= np.linalg.norm(vec, axis=1, keepdims=True)
    ax.quiver(grid[:, 0], grid[:, 1], vec[:, 0], vec[:, 1],
              angles="xy", scale_units="xy", scale=ARROW_SCALE,
              color=ARROW_COLOR, width=ARROW_WIDTH,
              headwidth=3.2, headlength=4.0, headaxislength=3.6,
              zorder=2)

    # --- the toy dataset --------------------------------------------------- #
    ax.scatter(data[:, 0], data[:, 1], s=DOT_SIZE, color=TAN,
               zorder=4, linewidths=0)

    # --- coordinate axes (cross through the origin) ------------------------ #
    style.draw_axes(ax, (X_MIN, X_MAX), (Y_MIN, Y_MAX),
                    (-AXIS_LIM, AXIS_LIM), (-AXIS_LIM, AXIS_LIM),
                    color=TAN, lw=AXIS_LW, mutation_scale=14)

    # --- the single DDPM step ---------------------------------------------- #
    start = np.asarray(START, dtype=float)
    field_dir = denoising_field(start[None, :], data, FIELD_SIGMA)[0]
    field_dir /= np.linalg.norm(field_dir)
    vertex = start + MODEL_STEP * field_dir

    theta = np.radians(NOISE_ANGLE_DEG)
    end = vertex + NOISE_STEP * np.array([np.cos(theta), np.sin(theta)])

    draw_step(ax, start, vertex, BLUE)
    draw_step(ax, vertex, end, GRAY)

    ax.scatter([start[0]], [start[1]], s=BLACK_DOT_SIZE, color=BLACK,
               zorder=10, linewidths=0)
    ax.scatter([end[0]], [end[1]], s=RED_DOT_SIZE, color=RED,
               zorder=10, linewidths=0)

    # --- annotations -------------------------------------------------------- #
    draw_label(ax, START_BOX, "STARTING POINT", r"$(-1.6,\,1.8)$", BLACK)
    draw_label(ax, STEP_BOX, "STEP FOLLOWING\nVECTOR FIELD", None, BLUE)
    draw_label(ax, RANDOM_BOX, "RANDOM STEP", None, BLACK)

    ax.set_xlim(X_MIN, X_MAX)
    ax.set_ylim(Y_MIN, Y_MAX)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    fig.savefig(OUT / "fig9_22.pdf")
    fig.savefig(OUT / "fig9_22.png", dpi=200)
    plt.close(fig)


def main():
    make_figure()
    print("Wrote Figure 9.22 to", OUT)


if __name__ == "__main__":
    main()
