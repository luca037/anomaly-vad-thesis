"""
Figure 9.16 -- "But How?".

Recreates the eight-panel illustration from *The Welch Labs Illustrated Guide
to AI*, Chapter 9 (Diffusion).  Each panel shows the two-pixel spiral dataset
after a given number of forward-diffusion steps:

    * faint olive lines  -- the random-walk trajectories of every point;
    * black dots         -- the points' current (noised) positions;
    * brown axes         -- the pixel-space reference frame.

The panels are Step 0, 1, 5, 10, 25, 50, 75, 100 of a cosine noise schedule.

Outputs (in ./output):
    fig9_16.pdf  -- vector illustration
    fig9_16.png  -- raster preview

Run from anywhere with:  uv run python figures/fig_9_16/make_fig_9_16.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from thesis_figures import style
from thesis_figures.toy_data import forward_trajectories, sigma_cosine, swissroll

# --------------------------------------------------------------------------- #
# Paths
# --------------------------------------------------------------------------- #

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
OUT.mkdir(exist_ok=True)

# --------------------------------------------------------------------------- #
# Configuration
# --------------------------------------------------------------------------- #

N_POINTS = 100                       # size of the toy dataset
N_STEPS = 100                        # total diffusion steps
PANEL_STEPS = [0, 1, 5, 10, 25, 50, 75, 100]
SIGMA_MAX = 0.55                     # cumulative noise at the final step
SEED = 7

DATA_LIM = 1.5                       # panels show [-1.5, 1.5]^2
AXIS_LIM = 1.4                       # brown arrows reach +/-1.4

TRAJ_LW = 0.55
TRAJ_ALPHA = 0.70
DOT_SIZE = 14
LABEL_SIZE = 13


# --------------------------------------------------------------------------- #
# Drawing
# --------------------------------------------------------------------------- #

def draw_panel(ax, walks, step):
    style.draw_axes(ax, (-DATA_LIM, DATA_LIM), (-DATA_LIM, DATA_LIM),
                    (-AXIS_LIM, AXIS_LIM), (-AXIS_LIM, AXIS_LIM),
                    mutation_scale=10)

    # trajectories up to the current step
    prefix = walks[: step + 1]
    for i in range(prefix.shape[1]):
        ax.plot(prefix[:, i, 0], prefix[:, i, 1], "-",
                color=style.TRAJ_COLOR, lw=TRAJ_LW, alpha=TRAJ_ALPHA,
                solid_capstyle="round", zorder=1)

    # current positions
    ax.scatter(walks[step, :, 0], walks[step, :, 1], s=DOT_SIZE,
               c=style.DOT_COLOR, zorder=3, linewidths=0)


def add_label(ax, step, position):
    text = f"STEP {step}"
    if position == "top":
        ax.set_title(text, color=style.AXIS_COLOR, fontsize=LABEL_SIZE,
                     pad=10)
    else:
        ax.text(0.5, -0.02, text, transform=ax.transAxes, ha="center",
                va="top", color=style.AXIS_COLOR, fontsize=LABEL_SIZE)


# --------------------------------------------------------------------------- #
# Figure
# --------------------------------------------------------------------------- #

def make_figure():
    x0 = swissroll(n=N_POINTS)
    sigmas = sigma_cosine(N_STEPS, sigma_max=SIGMA_MAX)
    walks = forward_trajectories(x0, sigmas, seed=SEED)

    fig, axes = plt.subplots(2, 4, figsize=(13.6, 6.5))
    for idx, (ax, step) in enumerate(zip(axes.ravel(), PANEL_STEPS)):
        draw_panel(ax, walks, step)
        add_label(ax, step, "top" if idx < 4 else "bottom")

    fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.07,
                        wspace=0.02, hspace=0.08)

    fig.savefig(OUT / "fig9_16.pdf")
    fig.savefig(OUT / "fig9_16.png", dpi=200)
    plt.close(fig)


def main():
    make_figure()
    print("Wrote Figure 9.16 to", OUT)


if __name__ == "__main__":
    main()
