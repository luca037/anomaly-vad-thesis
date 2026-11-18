"""
Figure 9.15 -- "A Random Walk".

Recreates the illustration from *The Welch Labs Illustrated Guide to AI*,
Chapter 9 (Diffusion):

  * a strip of four cat images made progressively noisier;
  * a two-pixel "toy image" dataset drawn as a spiral in pixel space, with
    brown coordinate axes;
  * one forward-diffusion trajectory (Brownian / random walk) that starts on the
    spiral and wanders away as noise is added, ending on the black dot.

Outputs (in ./output):
    fig9_15.pdf              -- the complete figure (vector + 300 dpi photos)
    fig9_15_spiral_walk.pdf  -- just the spiral + random walk (fully vector)
    fig9_15_cats.pdf         -- just the cat noising strip
    fig9_15*.png             -- raster previews

Run from anywhere with:  uv run python figures/fig_9_15/make_fig_9_15.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.image as mpimg
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

from thesis_figures import style
from thesis_figures.toy_data import nearest_index, random_walk, swissroll

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

WALK_STEPS = 100
WALK_SIGMA = 0.10          # per-step standard deviation
WALK_SEED = 3137           # chosen so the walk ends near the book's black dot
WALK_START = (0.54, 0.70)  # approximate start point taken from the original

# Plotting window and the extent of the brown axis arrows.
XMIN, XMAX = -1.55, 2.25
YMIN, YMAX = -1.55, 1.55
AXIS_X = (-1.40, 1.40)
AXIS_Y = (-1.45, 1.12)

# Cat strip: "book" uses the four images extracted from the PDF, "regenerate"
# synthesises the noise from assets/cat_step0.png (swap in your own photo).
CAT_MODE = "book"
CAT_FILES = ["cat_step0.png", "cat_step1.png", "cat_step2.png", "cat_step3.png"]
CAT_SEED = 0
CAT_SIGMAS = (0.09, 0.16)
CAT_PURE_MEAN, CAT_PURE_STD = 0.48, 0.13


# --------------------------------------------------------------------------- #
# Cat images
# --------------------------------------------------------------------------- #

def regenerate_cats(source=ASSETS / "cat_step0.png", seed=CAT_SEED,
                    sigmas=CAT_SIGMAS, pure_mean=CAT_PURE_MEAN,
                    pure_std=CAT_PURE_STD):
    """Build the four-panel noising sequence from a single clean image."""
    clean = mpimg.imread(source).astype(float)
    if clean.max() > 1.0:
        clean = clean / 255.0
    clean = clean[..., :3]
    rng = np.random.default_rng(seed)
    panels = [clean]
    for s in sigmas:
        panels.append(np.clip(clean + rng.normal(0.0, s, clean.shape), 0.0, 1.0))
    panels.append(np.clip(pure_mean + rng.normal(0.0, pure_std, clean.shape),
                          0.0, 1.0))
    return panels


def get_cat_panels():
    if CAT_MODE == "book":
        return [mpimg.imread(ASSETS / f) for f in CAT_FILES]
    return regenerate_cats()


# --------------------------------------------------------------------------- #
# Drawing
# --------------------------------------------------------------------------- #

def draw_spiral_walk(ax):
    spiral = swissroll()
    i0 = nearest_index(spiral, WALK_START)
    walk = random_walk(spiral[i0], steps=WALK_STEPS, sigma=WALK_SIGMA,
                       seed=WALK_SEED)

    style.draw_axes(ax, (XMIN, XMAX), (YMIN, YMAX), AXIS_X, AXIS_Y)

    ax.scatter(spiral[:, 0], spiral[:, 1], s=19, c=style.DOT_COLOR,
               zorder=3, linewidths=0)
    ax.plot(walk[:, 0], walk[:, 1], "-", color=style.WALK_COLOR, lw=1.3,
            solid_capstyle="round", zorder=2)
    ax.scatter(walk[-1, 0], walk[-1, 1], s=55, c=style.DOT_COLOR,
               zorder=4, linewidths=0)
    return spiral, walk


def draw_cat_strip(fig, x0=0.24, y0=0.80, img_w=0.115, gap=0.052):
    panels = get_cat_panels()
    img_h = img_w * fig.get_figwidth() / fig.get_figheight()

    for i, img in enumerate(panels):
        ax = fig.add_axes([x0 + i * (img_w + gap), y0, img_w, img_h])
        ax.imshow(img)
        ax.set_axis_off()

    for i in range(len(panels) - 1):
        xa = x0 + i * (img_w + gap) + img_w
        yc = y0 + img_h / 2
        fig.add_artist(FancyArrowPatch(
            (xa + 0.006, yc), (xa + gap - 0.006, yc), transform=fig.transFigure,
            arrowstyle="-|>", mutation_scale=13, lw=2.6,
            color=style.ARROW_COLOR, shrinkA=0, shrinkB=0))


# --------------------------------------------------------------------------- #
# Outputs
# --------------------------------------------------------------------------- #

def make_combined():
    fig = plt.figure(figsize=(9.5, 7.6))
    ax = fig.add_axes([0.04, 0.02, 0.92, 0.74])
    draw_spiral_walk(ax)
    draw_cat_strip(fig)
    fig.savefig(OUT / "fig9_15.pdf", dpi=300)  # dpi keeps photos sharp
    fig.savefig(OUT / "fig9_15.png", dpi=200)
    plt.close(fig)


def make_spiral_walk():
    fig = plt.figure(figsize=(7.4, 6.2))
    ax = fig.add_axes([0.02, 0.02, 0.96, 0.96])
    draw_spiral_walk(ax)
    fig.savefig(OUT / "fig9_15_spiral_walk.pdf")
    fig.savefig(OUT / "fig9_15_spiral_walk.png", dpi=200)
    plt.close(fig)


def make_cat_strip():
    fig = plt.figure(figsize=(8.4, 2.0))
    draw_cat_strip(fig, x0=0.02, y0=0.05, img_w=0.20, gap=0.06)
    fig.savefig(OUT / "fig9_15_cats.pdf", dpi=300)
    fig.savefig(OUT / "fig9_15_cats.png", dpi=200)
    plt.close(fig)


def main():
    make_combined()
    make_spiral_walk()
    make_cat_strip()
    print("Wrote Figure 9.15 to", OUT)


if __name__ == "__main__":
    main()
