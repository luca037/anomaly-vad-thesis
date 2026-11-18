"""Colours and drawing helpers shared by the Chapter 9 figures."""

from __future__ import annotations

from matplotlib.patches import FancyArrowPatch

# Palette sampled from the book.
AXIS_COLOR = (0.60, 0.55, 0.42)     # brown/tan coordinate axes
WALK_COLOR = (0.63, 0.63, 0.63)     # light grey random walk (Fig 9.15)
TRAJ_COLOR = (0.72, 0.70, 0.58)     # olive/tan trajectories (Fig 9.16)
DOT_COLOR = "black"
ARROW_COLOR = (0.27, 0.45, 0.66)    # steel blue arrows between cat images

# Extra colours used by Figure 9.18.
BLUE = (0.00, 0.68, 0.94)           # x0 dot / blue arrow / dotted connector
SPIRAL_GRAY = (0.79, 0.80, 0.78)    # faded toy dataset
WALK_OLIVE = (0.82, 0.80, 0.73)     # the single diffusing particle
DARK_DOT = (0.14, 0.12, 0.13)       # x100 endpoint
BROWN_DOT = (0.56, 0.52, 0.44)      # x99 endpoint / brown arrow


def draw_axes(ax, xlim, ylim, axis_x, axis_y, color=AXIS_COLOR,
              lw=1.4, mutation_scale=13):
    """Draw the two brown coordinate axes with arrow heads through the origin.

    ``xlim``/``ylim`` are the full plotting window; ``axis_x``/``axis_y`` are the
    (min, max) extents of the drawn arrows.
    """
    arrow_kw = dict(arrowstyle="-|>", color=color, lw=lw,
                    mutation_scale=mutation_scale, shrinkA=0, shrinkB=0)
    ax.add_patch(FancyArrowPatch((axis_x[0], 0), (axis_x[1], 0), **arrow_kw))
    ax.add_patch(FancyArrowPatch((0, axis_y[0]), (0, axis_y[1]), **arrow_kw))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
