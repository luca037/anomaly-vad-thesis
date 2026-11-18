"""
Figure 9.39 -- "Guidance vs. conditioning only".

Recreation of the small comparison plot from *The Welch Labs Illustrated Guide
to AI*, Chapter 9 (page 329).

The same noisy cat test point is sent through reverse diffusion twice:

    * blue  -- following the cat-conditioned field (conditioning only);
    * green -- following the classifier-free-guided field.

Both start from the same top-right point and are pulled toward the centre of the
spiral.  Near the end the conditioned point runs out of steam and settles just
short of the outer (blue) cat arc, while guidance keeps pushing it the rest of
the way -- which is exactly the effect the caption describes.

The trajectories come from the trained model exported for Figure 9.38
(``figures/fig_9_38/assets/cfg_data.npz``); this script only draws them, so it
runs in the normal project venv.

Outputs (in ./output):
    fig9_39.pdf  -- vector illustration
    fig9_39.png  -- raster preview
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch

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

XLIM = (-0.55, 1.60)            # visible window
YLIM = (-0.35, 1.65)
AXIS_LIM = 1.45                 # brown axes reach +/- this value

CLASS_COLORS = {
    0: (0.72, 0.68, 0.86),      # people / purple
    1: (0.99, 0.86, 0.62),      # dogs / yellow
    2: (0.70, 0.87, 0.96),      # cats / blue
}
DOT_SIZE = 34

COND_COLOR = (0.38, 0.66, 0.90)     # conditioning only (blue)
GUIDED_COLOR = (0.13, 0.63, 0.30)   # guided (green)
PATH_LW = 2.0
END_DOT = 95

AXIS_COLOR = (0.80, 0.77, 0.70)


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def draw_axes(ax):
    kw = dict(arrowstyle="-|>", color=AXIS_COLOR, lw=1.4, mutation_scale=11,
              shrinkA=0, shrinkB=0, zorder=1)
    ax.add_patch(FancyArrowPatch((0, 0), (AXIS_LIM, 0), **kw))
    ax.add_patch(FancyArrowPatch((0, 0), (0, AXIS_LIM), **kw))


def make_figure():
    data, classes = DATA["data"], DATA["classes"]
    traj = DATA["traj"]
    traj_cond = DATA["traj_cond"]

    fig, ax = plt.subplots(figsize=(6.2, 6.2))

    # faded spiral
    for c in (0, 1, 2):
        p = data[classes == c]
        ax.scatter(p[:, 0], p[:, 1], s=DOT_SIZE, color=CLASS_COLORS[c],
                   zorder=2, linewidths=0)

    draw_axes(ax)

    # the two paths and their end points
    ax.plot(traj_cond[:, 0], traj_cond[:, 1], color=COND_COLOR, lw=PATH_LW,
            zorder=4, solid_capstyle="round")
    ax.plot(traj[:, 0], traj[:, 1], color=GUIDED_COLOR, lw=PATH_LW,
            zorder=5, solid_capstyle="round")
    ax.scatter(*traj_cond[-1], s=END_DOT, color=COND_COLOR, zorder=6,
               linewidths=0)
    ax.scatter(*traj[-1], s=END_DOT, color=GUIDED_COLOR, zorder=7,
               linewidths=0)

    ax.set_xlim(*XLIM)
    ax.set_ylim(*YLIM)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig


def main():
    fig = make_figure()
    fig.savefig(OUT / "fig9_39.pdf")
    fig.savefig(OUT / "fig9_39.png", dpi=200)
    plt.close(fig)
    print("Wrote Figure 9.39 to", OUT)


if __name__ == "__main__":
    main()
