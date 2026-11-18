"""
Figure 9.21 -- "The time evolution of a diffusion model".

Recreates (a compact version of) the two-page illustration from *The Welch Labs
Illustrated Guide to AI*, Chapter 9 (Diffusion).

The book shows twelve panels of the model's learned vector field over the toy
spiral dataset, one for each noise level t (from t = 1.00 down to t = 0.00).
Here we show just three stages side by side:

    t = 1.00  -- coarse field: every arrow points to the centre of the spiral;
    t = 0.55  -- the "phase change": arrows start pointing at the spiral;
    t = 0.09  -- very refined: arrows resolve the individual spiral arms.

The field is the denoising direction ``E[y | x] - x`` of a Gaussian kernel
density estimate of the 100-point spiral dataset; as the noise level drops the
kernel narrows and the field gains finer and finer structure.  Arrows are drawn
at unit length, exactly like the book's normalised quiver plots.

Outputs (in ./output):
    fig9_21.pdf  -- vector illustration
    fig9_21.png  -- raster preview

Run from anywhere with:  uv run python figures/fig_9_21/make_fig_9_21.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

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

# The three stages to show, as (t, sigma) pairs.  sigma is the noise level
# used for the kernel density estimate; smaller sigma -> finer structure.
PANELS = [(1.00, 3.0), (0.55, 0.16), (0.09, 0.035)]

BOUND = 1.5                       # panels show [-1.5, 1.5]^2
AXIS_LIM = 1.42                   # brown axes reach +/- this
GRID_N = 28                       # arrows per side
ARROW_SCALE = 9.5                 # larger -> shorter arrows

ARROW_COLOR = (0.72, 0.70, 0.58)  # olive/tan vector field
SPIRAL_COLOR = (0.62, 0.62, 0.60)
BORDER_COLOR = (0.72, 0.72, 0.72)

SPIRAL_SIZE = 17
LABEL_FS = 14


# --------------------------------------------------------------------------- #
# Drawing
# --------------------------------------------------------------------------- #

def draw_panel(ax, data, t, sigma):
    # vector field on a regular grid, drawn as unit arrows
    xs = np.linspace(-1.45, 1.45, GRID_N)
    X, Y = np.meshgrid(xs, xs)
    grid = np.stack([X.ravel(), Y.ravel()], axis=1)
    vec = denoising_field(grid, data, sigma)
    vec /= np.linalg.norm(vec, axis=1, keepdims=True)
    ax.quiver(grid[:, 0], grid[:, 1], vec[:, 0], vec[:, 1],
              angles="xy", scale_units="xy", scale=ARROW_SCALE,
              color=ARROW_COLOR, width=0.0042,
              headwidth=3.6, headlength=4.4, headaxislength=4.0,
              zorder=2)

    # the toy dataset
    ax.scatter(data[:, 0], data[:, 1], s=SPIRAL_SIZE, color=SPIRAL_COLOR,
               zorder=3, linewidths=0)

    # coordinate axes
    style.draw_axes(ax, (-BOUND, BOUND), (-BOUND, BOUND),
                    (-AXIS_LIM, AXIS_LIM), (-AXIS_LIM, AXIS_LIM),
                    lw=1.4, mutation_scale=10)

    # thin square border
    ax.add_patch(Rectangle((-BOUND, -BOUND), 2 * BOUND, 2 * BOUND,
                           fill=False, ec=BORDER_COLOR, lw=0.9, zorder=6))

    # boxed t label in the bottom-right corner
    label = f"t={t:.2f}"
    ax.text(BOUND - 0.10, -BOUND + 0.06, label, ha="right", va="bottom",
            fontsize=LABEL_FS, color=style.AXIS_COLOR, zorder=7,
            bbox=dict(boxstyle="square,pad=0.28", facecolor="white",
                      edgecolor=BORDER_COLOR, linewidth=0.9))


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    data = swissroll()
    fig, axes = plt.subplots(1, len(PANELS), figsize=(5.0 * len(PANELS), 5.2))
    for ax, (t, sigma) in zip(np.atleast_1d(axes), PANELS):
        draw_panel(ax, data, t, sigma)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01,
                        wspace=0.03)
    fig.savefig(OUT / "fig9_21.pdf")
    fig.savefig(OUT / "fig9_21.png", dpi=200)
    plt.close(fig)


def main():
    make_figure()
    print("Wrote Figure 9.21 to", OUT)


if __name__ == "__main__":
    main()
