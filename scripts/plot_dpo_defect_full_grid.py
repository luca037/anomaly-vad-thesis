"""Full-folder SFT vs DPO grids for one pill defect (default: contamination).

Produces TWO separate PDFs (placed side-by-side via minipages in LaTeX):
  img/chap5/dpo_<DEFECT>_sft_full.pdf  (5x5, all 25 SFT outputs)
  img/chap5/dpo_<DEFECT>_dpo_full.pdf  (5x5, all 25 DPO outputs)

Every thumbnail carries a circular badge in the upper-right corner:
red circle + white cross (SFT) or green circle + white check (DPO),
plus the white image index in the upper-left corner.

Inputs:
  resources/results/ip2p_eval_set/pill/test/<DEFECT>/000..024.png
  resources/results/ip2p_dpo_pill_eval_set/pill/test/<DEFECT>/000..024.png
"""

from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

DEFECT = "contamination"
N_IMAGES = 25
NCOLS = 5

# Indices (0-24) that get a red-cross badge on the SFT grid.
# Every DPO thumbnail always gets a green-check badge (DPO consistently
# preserves the red-dot pattern).
HIGHLIGHT_IDXS = [1, 2, 3, 4, 6, 8, 9, 10, 12, 14, 17, 19, 23]

SFT_ROOT = Path("resources/results/ip2p_eval_set/pill/test")
DPO_ROOT = Path("resources/results/ip2p_dpo_pill_eval_set/pill/test")
OUT_SFT_PDF = Path(f"img/chap5/dpo_{DEFECT}_sft_full.pdf")
OUT_DPO_PDF = Path(f"img/chap5/dpo_{DEFECT}_dpo_full.pdf")

# ---------------------------------------------------------------------------
# Quality / resolution knob (same as the other DPO scripts):
# Change IMAGE_SIZE (e.g. 256, 384, 512, None) to trade sharpness vs size.
# Thumbnails are small on the page, so 320 is usually enough.
# ---------------------------------------------------------------------------
IMAGE_SIZE = 320


def load_img(root: Path, idx: int) -> Image.Image:
    """Load <root>/<DEFECT>/<idx:03d>.png at IMAGE_SIZE."""
    p = root / DEFECT / f"{idx:03d}.png"
    img = Image.open(p).convert("RGB")
    if IMAGE_SIZE is not None:
        img = img.resize((IMAGE_SIZE, IMAGE_SIZE), Image.Resampling.LANCZOS)
    return img


def draw_thumb(
    ax,
    img: Image.Image,
    idx: int,
    badge: str,
    badge_color: str,
    show_badge: bool = False,
):
    """Draw one thumbnail with index label (upper left) and optional badge.

    Args:
        ax: Matplotlib axes.
        img: PIL image (embedded at exact pixel resolution).
        idx: Image index shown as a white number in the upper-left corner.
        badge: Marker shown in the badge, e.g. "x" (SFT) or checkmark (DPO).
        badge_color: Face color of the circular badge.
        show_badge: Whether to draw the circular badge (upper right).
    """
    ax.imshow(img, interpolation="none")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)
    # White index label, upper-left corner.
    ax.text(
        0.06,
        0.94,
        f"{idx:03d}",
        transform=ax.transAxes,
        fontsize=7,
        color="white",
        va="top",
        ha="left",
        bbox=dict(facecolor="black", alpha=0.55, pad=1.2, edgecolor="none"),
    )
    # Circular badge with white marker, upper-right corner (selected pairs only).
    if show_badge:
        ax.text(
            0.92,
            0.90,
            badge,
            transform=ax.transAxes,
            fontsize=11,
            fontweight="bold",
            color="white",
            va="center",
            ha="center",
            bbox=dict(
                boxstyle="circle,pad=0.45",
                facecolor=badge_color,
                edgecolor="white",
                linewidth=1.5,
            ),
        )


def main():
    OUT_SFT_PDF.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    nrows = N_IMAGES // NCOLS

    highlight = set(HIGHLIGHT_IDXS)
    for root, out_pdf, badge, badge_color, always_badge in [
        (SFT_ROOT, OUT_SFT_PDF, "\u00d7", "#DC2626", False),
        (DPO_ROOT, OUT_DPO_PDF, "\u2713", "#16A34A", True),
    ]:
        fig, axes = plt.subplots(nrows, NCOLS, figsize=(6.4, 6.8), squeeze=False)
        for i in range(N_IMAGES):
            r, c = divmod(i, NCOLS)
            draw_thumb(
                axes[r, c],
                load_img(root, i),
                i,
                badge,
                badge_color,
                show_badge=(always_badge or i in highlight),
            )
        fig.subplots_adjust(wspace=0.04, hspace=0.06, top=0.99, bottom=0.01, left=0.01, right=0.99)
        fig.savefig(out_pdf, bbox_inches="tight")
        plt.close(fig)
        print(f"Saved {out_pdf} ({out_pdf.stat().st_size / 1024:.1f} KB)")

    # Combined side-by-side PNG preview (for quick inspection only).
    fig, axes = plt.subplots(nrows, NCOLS * 2, figsize=(13.0, 7.2), squeeze=False)
    for i in range(N_IMAGES):
        r, c = divmod(i, NCOLS)
        draw_thumb(axes[r, c], load_img(SFT_ROOT, i), i, "\u00d7", "#DC2626", show_badge=(i in highlight))
        draw_thumb(axes[r, c + NCOLS], load_img(DPO_ROOT, i), i, "\u2713", "#16A34A", show_badge=True)
    fig.subplots_adjust(wspace=0.04, hspace=0.06, top=0.97, bottom=0.01, left=0.01, right=0.99)
    fig.savefig("/tmp/dpo_contam_full_preview.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
