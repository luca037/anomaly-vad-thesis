"""
Figure 9.37 (decomposed) -- "Amplifying the differences".

The book's Figure 9.37 overlays *two* vector fields (the brown unconditional
field and the blue cat-conditioned field) on the same grid, and then shows a
single green "difference" arrow in an inset.  That makes the underlying idea
hard to read, so here we split it into **three clean side-by-side panels**:

    1. brown  -- the unconditional field     f(x, t)
    2. blue   -- the cat-conditioned field   f(x, t, cat)
    3. green  -- the guided field            f(x, t) + a (f(x, t, cat) - f(x, t))

The green (classifier-free guidance) field is the one the book only ever shows
together with a trajectory in Figure 9.38; here it is drawn on its own.  With
``ALPHA = 2`` the guided field is ``2 * f_cond - f_uncond``.

The toy dataset is the same 100-point spiral, split into three contiguous
classes (people / dogs / cats).  The fields are the analytic denoising
directions ``E[y | x] - x`` of a Gaussian kernel density estimate, so no model
has to be trained:

    * unconditional          -> KDE over every spiral point;
    * conditional on "cat"   -> KDE over the points of the cat arc only;
    * guided                 -> ``(1 - ALPHA) * uncond + ALPHA * cond``.

Because a trained network generalises the discrete points into a smooth
function, the KDE is evaluated on a dense resampling of the same spiral arcs
(``FINE_N`` / ``FINE_N_CAT``); otherwise the field would break up into little
basins around each individual dot.

Outputs (in ./output):
    fig9_37.pdf  -- vector illustration
    fig9_37.png  -- raster preview

Run from anywhere with:  uv run python figures/fig_9_37/make_fig_9_37.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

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

# The spiral is one contiguous run of points; the book cuts it into three
# classes (see Figure 9.32).  ``first``/``last`` are inclusive point indices.
CLASSES = [
    # (name,    first, last, dot colour)
    ("people",    0,   29, (0.39, 0.33, 0.69)),
    ("dogs",     30,   59, (0.97, 0.64, 0.05)),
    ("cats",     60,   99, (0.37, 0.73, 0.92)),
]

CONDITION_CLASS = "cats"        # which class the blue field is conditioned on

# Panel geometry.
BOUND = 1.35                    # panels show [-BOUND, BOUND]^2
AXIS_LIM = 1.25                 # brown coordinate axes reach +/- this value
GRID_N = 18                     # arrows per side

# The three fields.
SIGMA = 0.22                    # KDE bandwidth (noise level of the field)
ALPHA = 2.0                     # guidance scale; ALPHA=1 would turn it off

# Density of the smooth spiral used to evaluate the KDE (see module docstring).
FINE_N = 800                    # full spiral
FINE_N_CAT = 300                # cat arc only

# Colours sampled from the book.
UNCOND_COLOR = (0.60, 0.57, 0.48)   # brown / tan
COND_COLOR = (0.34, 0.68, 0.89)     # sky blue
GUIDED_COLOR = (0.13, 0.63, 0.30)   # green
BORDER_COLOR = (0.78, 0.78, 0.78)
LABEL_COLOR = (0.45, 0.43, 0.36)

# Marks.
DOT_SIZE = 44
DOT_ALPHA = 1.0
ARROW_WIDTH = 0.0070
ARROW_SCALE = 7.0
ARROW_ALPHA = 0.95
AXIS_LW = 1.3

# Panel captions (set SHOW_TITLES=False for an unlabelled figure).
SHOW_TITLES = True
TITLES = ["unconditional", "cat-conditioned", rf"guided ($\alpha = {ALPHA:g}$)"]

# --------------------------------------------------------------------------- #
# Dataset
# --------------------------------------------------------------------------- #

TMIN = np.pi / 2
SPAN = 5 * np.pi                # swissroll uses t in [TMIN, TMIN+SPAN], r = t/SPAN


def spiral_arc(t0, t1, n):
    """Dense points on the same Archimedean spiral for ``t`` in [t0, t1]."""
    t = np.linspace(t0, t1, n)
    return np.stack([t * np.cos(t) / SPAN, t * np.sin(t) / SPAN], axis=1)


def make_data():
    data = swissroll()
    n = len(data)
    t = TMIN + np.linspace(0.0, 1.0, n) * SPAN

    # dense resamplings for a smooth kernel-density field
    full_fine = spiral_arc(TMIN, TMIN + SPAN, FINE_N)

    cat = next(c for c in CLASSES if c[0] == CONDITION_CLASS)
    cat_fine = spiral_arc(t[cat[1]], t[cat[2]], FINE_N_CAT)

    labels = np.empty(n, dtype=object)
    for name, first, last, _ in CLASSES:
        labels[first:last + 1] = name

    return data, labels, full_fine, cat_fine


# --------------------------------------------------------------------------- #
# Drawing
# --------------------------------------------------------------------------- #

def unit(vec):
    norm = np.linalg.norm(vec, axis=1, keepdims=True)
    return vec / np.where(norm == 0, 1.0, norm)


def draw_panel(ax, data, labels, grid, vec, field_color, title):
    # the vector field, drawn as unit-length arrows
    v = unit(vec)
    ax.quiver(grid[:, 0], grid[:, 1], v[:, 0], v[:, 1],
              angles="xy", scale_units="xy", scale=ARROW_SCALE,
              color=field_color, width=ARROW_WIDTH, alpha=ARROW_ALPHA,
              headwidth=3.8, headlength=4.6, headaxislength=4.2,
              zorder=2)

    # the coloured spiral dataset on top, so the classes stay readable
    for name, _, _, dot_color in CLASSES:
        pts = data[labels == name]
        ax.scatter(pts[:, 0], pts[:, 1], s=DOT_SIZE, color=dot_color,
                   alpha=DOT_ALPHA, zorder=4, linewidths=0)

    # coordinate axes and frame
    style.draw_axes(ax, (-BOUND, BOUND), (-BOUND, BOUND),
                    (-AXIS_LIM, AXIS_LIM), (-AXIS_LIM, AXIS_LIM),
                    lw=AXIS_LW, mutation_scale=9)
    ax.add_patch(Rectangle((-BOUND, -BOUND), 2 * BOUND, 2 * BOUND,
                           fill=False, ec=BORDER_COLOR, lw=0.9, zorder=5))

    if SHOW_TITLES:
        ax.set_title(title, fontsize=13.5, color=field_color, pad=6)


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    data, labels, full_fine, cat_fine = make_data()

    xs = np.linspace(-BOUND, BOUND, GRID_N)
    X, Y = np.meshgrid(xs, xs)
    grid = np.stack([X.ravel(), Y.ravel()], axis=1)

    uncond = denoising_field(grid, full_fine, SIGMA)
    cond = denoising_field(grid, cat_fine, SIGMA)
    guided = (1.0 - ALPHA) * uncond + ALPHA * cond

    fig, axes = plt.subplots(1, 3, figsize=(15.0, 5.4))
    for ax, vec, color, title in zip(
            axes, [uncond, cond, guided],
            [UNCOND_COLOR, COND_COLOR, GUIDED_COLOR], TITLES):
        draw_panel(ax, data, labels, grid, vec, color, title)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.94, bottom=0.01,
                        wspace=0.03)
    return fig


def main():
    fig = make_figure()
    fig.savefig(OUT / "fig9_37.pdf")
    fig.savefig(OUT / "fig9_37.png", dpi=200)
    plt.close(fig)
    print("Wrote Figure 9.37 to", OUT)


if __name__ == "__main__":
    main()
