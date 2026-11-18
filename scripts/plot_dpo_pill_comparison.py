"""Generate Figure 5.10: SFT vs DPO qualitative comparison on pill.

Compares clean input / distilled SFT output / DPO-aligned output on seen
(crack, contamination) and unseen (faulty_imprint, color) defect types.
SFT images: resources/results/ip2p_eval_set/pill/test/<defect>/<idx>.png
DPO images: resources/results/ip2p_dpo_pill_eval_set/pill/test/<defect>/<idx>.png
Clean images: resources/results/mvtec/pill/train/good/<idx>.png
  (same index => same clean source, both eval sets cycle train/good in order)

Output: img/chap5/dpo_pill_comparison.pdf
"""

from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

SFT_ROOT = Path("resources/results/ip2p_eval_set/pill/test")
DPO_ROOT = Path("resources/results/ip2p_dpo_pill_eval_set/pill/test")
CLEAN_ROOT = Path("resources/results/mvtec/pill/train/good")
OUT_PDF = Path("img/chap5/dpo_pill_comparison.pdf")

# ---------------------------------------------------------------------------
# Quality / resolution knob:
# Change IMAGE_SIZE (in pixels, e.g. 256, 384, 512, or None for raw size)
# to trade off sharpness vs. PDF file size.
# ---------------------------------------------------------------------------
IMAGE_SIZE = 512

# (defect_folder, index, column_title, seen/unseen tag)
SELECTED = [
    ("crack", "001", "Crack", "seen"),
    ("contamination", "001", "Contamination", "seen"),
    ("faulty_imprint", "000", "Faulty Imprint", "unseen"),
    ("color", "001", "Color", "unseen"),
]

ROW_SPECS = [
    ("clean", "Clean Input", "#475569"),
    ("sft", "SFT (Stage 1)", "#B45309"),
    ("dpo", "DPO (Stage 2)", "#15803D"),
]


def load_image(kind: str, defect: str, idx: str) -> Image.Image:
    """Load clean / SFT / DPO image for a (defect, idx) pair."""
    if kind == "clean":
        p = CLEAN_ROOT / f"{idx}.png"
    elif kind == "sft":
        p = SFT_ROOT / defect / f"{idx}.png"
    else:
        p = DPO_ROOT / defect / f"{idx}.png"
    img = Image.open(p).convert("RGB")
    if IMAGE_SIZE is not None:
        img = img.resize((IMAGE_SIZE, IMAGE_SIZE), Image.Resampling.LANCZOS)
    return img


def main():
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    n_rows = len(ROW_SPECS)
    n_cols = len(SELECTED)
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(11.5, 8.2))

    for col_idx, (defect, idx, col_title, tag) in enumerate(SELECTED):
        for row_idx, (kind, row_label, border_color) in enumerate(ROW_SPECS):
            ax = axes[row_idx, col_idx]
            ax.imshow(load_image(kind, defect, idx), interpolation="none")
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_visible(True)
                spine.set_edgecolor(border_color)
                spine.set_linewidth(2.2 if row_idx > 0 else 1.2)

            if row_idx == 0:
                ax.set_title(
                    f"{col_title}\n({tag}, {defect}/{idx}.png)",
                    fontsize=9.5,
                    fontweight="bold",
                    color="#0F172A",
                    pad=6,
                )
            if col_idx == 0:
                ax.set_ylabel(
                    row_label,
                    fontsize=10.5,
                    fontweight="bold",
                    color=border_color,
                    labelpad=8,
                )

    fig.subplots_adjust(wspace=0.06, hspace=0.08, top=0.90, bottom=0.02, left=0.11, right=0.99)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/dpo_pill_preview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
