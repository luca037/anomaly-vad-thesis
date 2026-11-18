"""
Figure 9.35 -- "Getting stuck" (conditioning only).

Recreation of the illustration from *The Welch Labs Illustrated Guide to AI*,
Chapter 9 (page 325), using the same trained model as Figures 9.38 / 9.39.

This is the conditioning-only twin of Figure 9.38: the grid is 3x2 (steps
0, 8, 16 / 24, 32, 64), but only the **blue cat-conditioned** field is drawn and
only the **blue conditioned trajectory** is shown.  The point starts at the same
noisy cat location and heads for the centre of the spiral; the conditioned field
only flips toward the outer cat arc once the noise is low, which is too late for
the point to reach it -- hence "getting stuck".

All data (fields, trajectory, particle cloud) is computed by the trained
``ConditionalMLP`` in ``figures/fig_9_38/export_cfg_data.py`` and stored in
``figures/fig_9_38/assets/cfg_data.npz``; this script only draws it, so it runs
in the normal project venv.

    /home/luca/.python-venv/bin/python figures/fig_9_38/export_cfg_data.py
    uv run python figures/fig_9_35/make_fig_9_35.py

Outputs (in ./output):
    fig9_35.pdf  -- vector illustration
    fig9_35.png  -- raster preview
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)
DATA = np.load(HERE.parent / "fig_9_38" / "assets" / "cfg_data.npz")

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

XLIM = (-0.10, 1.75)            # visible window (same as Figure 9.38)
YLIM = (-0.10, 1.75)
AXIS_LIM = 1.42                 # brown axes reach +/- this value
NCOLS, NROWS = 3, 2             # 3x2 grid, same as our Figure 9.38

# The single (cat-conditioned) field: unit-length arrows, like the book.
ARROW_SCALE = 10
ALPHA_FIELD = 0.85              # field transparency (0 = invisible, 1 = opaque)
FIELD_COLOR = (0.30, 0.67, 0.89)
FIELD_WIDTH = 0.0050
ARROW_HEADS = dict(headwidth=5, headlength=4.3, headaxislength=3.9)

# Spiral data dots (faded, as in the book).
CLASS_COLORS = {
    0: (0.72, 0.68, 0.86),      # people / purple
    1: (0.99, 0.86, 0.62),      # dogs / yellow
    2: (0.70, 0.87, 0.96),      # cats / blue
}
DOT_SIZE = 38

TRAJ_COLOR = (0.20, 0.52, 0.80)     # conditioned trajectory (blue)
TRAJ_LW = 2.6
TRAJ_DOT = 90

# Background particles (conditioning-only cloud).
SHOW_CLOUD = True
CLOUD_COLOR = (0.55, 0.80, 0.95)
CLOUD_SIZE = 55
CLOUD_ALPHA = 0.30
CLOUD_STRIDE = 1                # draw every Nth particle

AXIS_COLOR = (0.82, 0.80, 0.74)
BORDER_COLOR = (0.70, 0.70, 0.70)
LABEL_COLOR = (0.45, 0.43, 0.36)


# --------------------------------------------------------------------------- #
# Drawing
# --------------------------------------------------------------------------- #

def draw_axes(ax):
    """The book's positive x/y brown axes (origin at the lower-left)."""
    kw = dict(arrowstyle="-|>", color=AXIS_COLOR, lw=1.4, mutation_scale=11,
              shrinkA=0, shrinkB=0, zorder=6)
    ax.add_patch(FancyArrowPatch((0, 0), (AXIS_LIM, 0), **kw))
    ax.add_patch(FancyArrowPatch((0, 0), (0, AXIS_LIM), **kw))


def draw_panel(ax, i):
    step = int(DATA["panel_steps"][i])

    # faded spiral
    data, classes = DATA["data"], DATA["classes"]
    for c in (0, 1, 2):
        p = data[classes == c]
        ax.scatter(p[:, 0], p[:, 1], s=DOT_SIZE, color=CLASS_COLORS[c],
                   zorder=1, linewidths=0)

    # conditioning-only particle cloud
    if SHOW_CLOUD:
        cloud = DATA["cloud_cond"][i][::CLOUD_STRIDE]
        ax.scatter(cloud[:, 0], cloud[:, 1], s=CLOUD_SIZE, color=CLOUD_COLOR,
                   alpha=CLOUD_ALPHA, zorder=2, linewidths=0)

    # the cat-conditioned field, normalised to unit length
    vec = DATA["cond"][i]
    vec = vec / np.maximum(np.linalg.norm(vec, axis=1, keepdims=True), 1e-12)
    ax.quiver(DATA["grid_x"], DATA["grid_y"],
              vec[:, 0].reshape(len(DATA["grid_y"]), len(DATA["grid_x"])),
              vec[:, 1].reshape(len(DATA["grid_y"]), len(DATA["grid_x"])),
              angles="xy", scale_units="xy", scale=ARROW_SCALE,
              color=FIELD_COLOR, width=FIELD_WIDTH, alpha=ALPHA_FIELD,
              zorder=3, **ARROW_HEADS)

    # conditioned trajectory up to this step + current point
    traj = DATA["traj_cond"]
    ax.plot(traj[:step + 1, 0], traj[:step + 1, 1], color=TRAJ_COLOR,
            lw=TRAJ_LW, zorder=5, solid_capstyle="round")
    ax.scatter(*traj[step], s=TRAJ_DOT, color=TRAJ_COLOR, zorder=7,
               linewidths=0)

    # frame, axes and the STEP label
    ax.add_patch(Rectangle((XLIM[0], YLIM[0]), XLIM[1] - XLIM[0],
                           YLIM[1] - YLIM[0], fill=False, ec=BORDER_COLOR,
                           lw=1.0, zorder=8))
    draw_axes(ax)
    ax.text(XLIM[0] + 0.05, YLIM[0] + 0.05, f"STEP={step}", fontsize=13,
            color=LABEL_COLOR, zorder=9, va="bottom",
            bbox=dict(boxstyle="square,pad=0.22", facecolor="white",
                      edgecolor=BORDER_COLOR, linewidth=1.0))

    ax.set_xlim(*XLIM)
    ax.set_ylim(*YLIM)
    ax.set_aspect("equal")
    ax.axis("off")


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    fig, axes = plt.subplots(NROWS, NCOLS, figsize=(5.0 * NCOLS, 5.2 * NROWS))
    for i, ax in enumerate(np.atleast_1d(axes).ravel()):
        draw_panel(ax, i)
    fig.subplots_adjust(left=0.005, right=0.995, top=0.995, bottom=0.005,
                        wspace=0.02, hspace=0.02)
    return fig


def main():
    fig = make_figure()
    fig.savefig(OUT / "fig9_35.pdf")
    fig.savefig(OUT / "fig9_35.png", dpi=200)
    plt.close(fig)
    print("Wrote Figure 9.35 to", OUT)


if __name__ == "__main__":
    main()
