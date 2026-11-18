"""
Figure 9.32 -- "One more spiral, this time with three parts".

Recreates the illustration from *The Welch Labs Illustrated Guide to AI*,
Chapter 9 (page 323).  The toy spiral dataset is split into three contiguous
classes (people / dogs / cats) and each class is drawn in its own colour, with a
label next to the matching arc.

The three little photos of the classes (and their leader lines) are omitted --
only the spiral, its coloured dots and the three class names are drawn.

Outputs (in ./output):
    fig9_32.pdf  -- vector illustration
    fig9_32.png  -- raster preview

Run from anywhere with:  uv run python figures/fig_9_32/make_fig_9_32.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from thesis_figures import style
from thesis_figures.toy_data import swissroll

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

# The spiral is one contiguous run of points, cut into three classes.
# Indices are the first/last point of each class (out of the 100-point spiral).
# The book uses a slightly lighter tint for the dots than for the label text.
CLASSES = [
    # (name,   first, last, dot colour,           label colour,          label x,y)
    ("PEOPLE",  0,  29, (0.39, 0.33, 0.69), (0.33, 0.26, 0.62), (0.06, -0.17)),
    ("DOGS",   30,  59, (0.97, 0.64, 0.05), (0.97, 0.64, 0.09), (0.28,  0.54)),
    ("CATS",   60,  99, (0.37, 0.73, 0.92), (0.00, 0.68, 0.94), (-0.73, 0.79)),
]

WINDOW_X = (-1.45, 1.45)            # visible data window
WINDOW_Y = (-1.35, 1.40)
AXIS_LIM = 1.28                     # axes are drawn as a cross +/- this value
AXIS_COLOR = (0.855, 0.84, 0.79)    # light tan/grey axes

DOT_SIZE = 42                       # spiral dot area (points^2)
LABEL_FS = 15.5                     # class-name font size
AXIS_LW = 1.6
AXIS_HEAD = 12


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    data = swissroll()
    fig, ax = plt.subplots(figsize=(7.4, 7.0))

    # brown/tan coordinate axes (cross through the origin)
    style.draw_axes(ax, WINDOW_X, WINDOW_Y,
                    (-AXIS_LIM, AXIS_LIM), (-AXIS_LIM, AXIS_LIM),
                    color=AXIS_COLOR, lw=AXIS_LW, mutation_scale=AXIS_HEAD)

    # the three classes, drawn as coloured dots
    for name, i0, i1, dot_color, label_color, (lx, ly) in CLASSES:
        pts = data[i0:i1 + 1]
        ax.scatter(pts[:, 0], pts[:, 1], s=DOT_SIZE, color=dot_color,
                   zorder=3, linewidths=0)
        ax.text(lx, ly, name, color=label_color, fontsize=LABEL_FS,
                fontweight="bold", ha="center", va="center", zorder=4)

    ax.set_xlim(*WINDOW_X)
    ax.set_ylim(*WINDOW_Y)
    ax.set_aspect("equal")
    ax.axis("off")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def main():
    fig = make_figure()
    fig.savefig(OUT / "fig9_32.pdf")
    fig.savefig(OUT / "fig9_32.png", dpi=200)
    plt.close(fig)
    print("Wrote Figure 9.32 to", OUT)


if __name__ == "__main__":
    main()
