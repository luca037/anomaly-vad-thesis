"""
Figure 9.18 -- "Learning to reverse the whole walk at once is better".

Recreates the illustration from *The Welch Labs Illustrated Guide to AI*,
Chapter 9 (Diffusion).  A single particle diffuses from its starting point x0
(on the grey spiral dataset) to the noisy endpoint x100.  A brown arrow shows
the last step (x100 -> x99) and a blue arrow the total noise (x100 -> x0).

The equation below colour-codes the endpoints to match the picture:

    E[x99 - x100 | x100]  =  E[x0 - x100 | x100] / 100

x99 is brown (like the x99 point / last-step arrow) and x0 is blue (like the
x0 point / total-noise arrow).

The figure is rendered with matplotlib's PGF backend so the LaTeX equation (and
the upright blackboard-bold E) come out correctly, in colour, and fully vector
(Type 1 fonts).  This requires a LaTeX installation with ``amsmath``,
``amssymb`` and ``xcolor``.

Outputs (in ./output):
    fig9_18.pdf  -- vector illustration
    fig9_18.png  -- raster preview (made by rasterising the PDF with poppler)

Run from anywhere with:  uv run python figures/fig_9_18/make_fig_9_18.py
"""

from pathlib import Path
import shutil
import subprocess

import matplotlib

matplotlib.use("pgf")  # must be set before importing pyplot

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

from thesis_figures import style
from thesis_figures.toy_data import nearest_index, random_walk, swissroll

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

# The random walk is the ONLY source of randomness in the figure.  Change
# WALK_SEED to reshape the path (x0, x99, x100 and both arrows all follow
# automatically); WALK_SIGMA controls how far it wanders per step, so a smaller
# value gives a tighter, calmer scribble.
WALK_STEPS = 100
WALK_SIGMA = 0.075
WALK_SEED = 49              # try different integers until the path looks nice
X0_TARGET = (0.55, 0.62)    # x0 is the nearest dataset point to this

# Framing: the origin sits near the lower-left and the first quadrant fills the
# frame (the action -- x0, the walk, x100 -- lives in the upper right).
XMIN, XMAX = -0.45, 2.60
YMIN, YMAX = -0.20, 1.60
AXIS_LIM = 1.35             # brown axes reach +/- this from the origin

EQ_POS = (2.02, 0.30)       # centre of the equation (the free lower-right area)
EQ_FONTSIZE = 19

SPIRAL_SIZE = 46
DOT_SIZE = 120
X99_SIZE = 85

BROWN_RGB = "0.561,0.522,0.443"  # style.BROWN_DOT
BLUE_RGB = "0,0.678,0.937"       # style.BLUE

plt.rcParams.update({
    "pgf.texsystem": "pdflatex",
    "pgf.rcfonts": False,
    "pgf.preamble": r"\usepackage{amsmath,amssymb}\usepackage{xcolor}",
})

EQ_LATEX = (
    r"$\mathbb{E}\,[\textcolor[rgb]{" + BROWN_RGB + r"}{x_{99}}"
    r"-x_{100}\mid x_{100}]\;=\;"
    r"\dfrac{\mathbb{E}\,[\textcolor[rgb]{" + BLUE_RGB + r"}{x_0}"
    r"-x_{100}\mid x_{100}]}{100}$"
)


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def build_figure():
    spiral = swissroll()
    x0 = spiral[nearest_index(spiral, X0_TARGET)]
    walk = random_walk(x0, steps=WALK_STEPS, sigma=WALK_SIGMA, seed=WALK_SEED)
    x100 = walk[-1]
    x99 = walk[-2]

    fig, ax = plt.subplots(figsize=(11.7, 6.9))
    style.draw_axes(ax, (XMIN, XMAX), (YMIN, YMAX),
                    (-0.08, AXIS_LIM), (-0.08, AXIS_LIM), lw=2.0)

    # dataset + trajectory
    ax.scatter(spiral[:, 0], spiral[:, 1], s=SPIRAL_SIZE,
               color=style.SPIRAL_GRAY, zorder=1, linewidths=0)
    ax.plot(walk[:, 0], walk[:, 1], "-", color=style.WALK_OLIVE, lw=1.5,
            solid_capstyle="round", zorder=2)

    # arrows
    ax.add_patch(FancyArrowPatch(x100, x99, arrowstyle="-|>",
                                 mutation_scale=20, lw=2.8,
                                 color=style.BROWN_DOT,
                                 shrinkA=0, shrinkB=0, zorder=5))
    ax.add_patch(FancyArrowPatch(x100, x0, arrowstyle="-|>",
                                 mutation_scale=20, lw=1.9, color=style.BLUE,
                                 shrinkA=0, shrinkB=0, zorder=5))

    # endpoints
    ax.scatter(x0[0], x0[1], s=DOT_SIZE, color=style.BLUE,
               zorder=6, linewidths=0)
    ax.scatter(x100[0], x100[1], s=DOT_SIZE, color=style.DARK_DOT,
               zorder=6, linewidths=0)
    ax.scatter(x99[0], x99[1], s=X99_SIZE, color=style.BROWN_DOT,
               zorder=6, linewidths=0)

    # labels
    ax.text(x0[0] - 0.02, x0[1] - 0.16, r"$x_0$", color=style.BLUE,
            ha="center", va="top", fontsize=22)
    ax.text(x100[0] + 0.10, x100[1], r"$x_{100}$", color=style.DARK_DOT,
            ha="left", va="center", fontsize=22)
    ax.text(x99[0] - 0.27, x99[1] + 0.11, r"$x_{99}$",
            color=(0.30, 0.28, 0.24), ha="center", va="bottom", fontsize=22)

    # equation
    ax.text(*EQ_POS, EQ_LATEX, ha="center", va="center",
            fontsize=EQ_FONTSIZE, zorder=4)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def make_png_from_pdf(pdf_path, png_path, dpi=200):
    """Rasterise the PDF for a quick preview, if poppler is available."""
    if shutil.which("pdftoppm") is None:
        print("pdftoppm not found -- skipping PNG preview")
        return
    subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), "-singlefile",
         str(pdf_path), str(png_path.with_suffix(""))],
        check=True,
    )


def main():
    fig = build_figure()
    pdf = OUT / "fig9_18.pdf"
    fig.savefig(pdf)
    plt.close(fig)
    make_png_from_pdf(pdf, OUT / "fig9_18.png")
    print("Wrote Figure 9.18 to", OUT)


if __name__ == "__main__":
    main()
