"""
Recreate Figure 2 of the Diffusion-DPO paper ("Loss surface visualization"),
using the notation of the thesis.

The Diffusion-DPO loss is

    L = -log sigma( -beta (Delta_w - Delta_l) )
      = softplus( beta (Delta_w - Delta_l) ),

where

    Delta_w = ||eps_w - eps_theta(x_t^w, t)||^2 - ||eps_w - eps_ref(x_t^w, t)||^2
    Delta_l = ||eps_l - eps_theta(x_t^l, t)||^2 - ||eps_l - eps_ref(x_t^l, t)||^2

are the changes of the denoising error (policy vs reference) on the preferred
(winner) and dispreferred (loser) images. A positive value means the policy is
worse than the reference.

The loss is low when Delta_w is negative (policy denoises the winner better
than the reference) and Delta_l is positive (policy denoises the loser worse
than the reference).

Usage:
    uv run python scripts/plot_diffusion_dpo_loss.py
"""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# ---------------------------------------------------------------------------
# parameters
# ---------------------------------------------------------------------------
BETA = 3.0                       # controls the curvature of the surface
LIM = 0.4                        # range of Delta_w and Delta_l
VIEW = (22, -62)                 # (elevation, azimuth) of the 3D view

OUT = "img/chap3/diffusion_dpo_loss.pdf"

# ---------------------------------------------------------------------------
# loss surface
# ---------------------------------------------------------------------------
delta = np.linspace(-LIM, LIM, 240)
DL, DW = np.meshgrid(delta, delta)

# softplus(beta * (DW - DL)), computed in a numerically stable way
Z = np.logaddexp(0.0, BETA * (DW - DL))

# magenta (low loss) -> orange (high loss), similar to the original figure
cmap = LinearSegmentedColormap.from_list(
    "diffusion_dpo", ["#e300e3", "#ef74bb", "#f0a860"]
)

# ---------------------------------------------------------------------------
# plot
# ---------------------------------------------------------------------------
fig = plt.figure(figsize=(5.6, 3.7))
ax = fig.add_subplot(111, projection="3d")

ax.plot_surface(
    DL, DW, Z,
    cmap=cmap,
    rstride=6, cstride=6,
    edgecolor="0.45", linewidth=0.25,
    antialiased=True, shade=False,
)

ax.set_xlabel(r"$\Delta_\theta^l$", labelpad=5)
ax.set_ylabel(r"$\Delta_\theta^w$", labelpad=6)
ax.set_zlabel(r"$\mathcal{L}$", labelpad=2)

ax.set_xlim(-LIM, LIM)
ax.set_ylim(-LIM, LIM)
ax.invert_xaxis()                # match the orientation of the original figure
ax.view_init(elev=VIEW[0], azim=VIEW[1])

# the front corner shares a tick between the two bottom axes, so we only
# label the positive side of the vertical (Delta_w) axis to avoid overlap
ax.set_xticks([-LIM, 0.0, LIM])
ax.set_yticks([0.0, LIM])
ax.tick_params(axis="x", labelsize=8, pad=1)
ax.tick_params(axis="y", labelsize=8, pad=7)
ax.tick_params(axis="z", labelsize=8, pad=1)

# put the loss axis on the left, as in the original figure
ax.zaxis._axinfo["juggled"] = (1, 2, 0)

# light gray panes and thin grid lines
for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
    axis.pane.set_facecolor((0.94, 0.94, 0.94, 1.0))
    axis.pane.set_edgecolor((0.7, 0.7, 0.7, 1.0))
    axis._axinfo["grid"]["color"] = (0.7, 0.7, 0.7, 1.0)
    axis._axinfo["grid"]["linewidth"] = 0.4

ax.set_box_aspect((1, 1, 0.8))
fig.tight_layout()
fig.savefig(OUT, bbox_inches="tight")
print(f"saved {OUT}")

# raster preview for quick inspection
fig.savefig("/tmp/diffusion_dpo_loss_preview.png", dpi=200, bbox_inches="tight")
