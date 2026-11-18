"""Generate Figure 5.3: Cross-defect generalization on seen categories.

For each category in resources/results/output_heatmap/cross-defect-gen/
(hazelnut, leather, pill, transistor), plots a 2x4 block:
  Top row:    Clean Input | Sample 1 | Sample 2 | Sample 3
  Bottom row: Prompt text | Heatmap 1 | Heatmap 2 | Heatmap 3

Output: img/chap5/cross_defect_generalization.pdf
"""

from pathlib import Path
import textwrap

import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

HEATMAP_ROOT = Path("resources/results/output_heatmap/cross-defect-gen")
OUT_PDF = Path("img/chap5/cross_defect_generalization.pdf")

# ---------------------------------------------------------------------------
# Quality / resolution knob:
# Change IMAGE_SIZE (e.g. 256, 320, 384, 512) to trade sharpness vs PDF size.
# ---------------------------------------------------------------------------
IMAGE_SIZE = 320

# (folder_name, display_name, defect_source_category)
CATEGORIES = [
    ("hazelnut", "Hazelnut", "pill"),
    ("leather", "Leather", "hazelnut"),
    ("pill", "Pill", "cable"),
    ("transistor", "Transistor", "hazelnut"),
]


def load_rgb(path: Path, size: int) -> np.ndarray:
    """Load an RGB image as float32 in [0, 1] resized to (size, size)."""
    img = Image.open(path).convert("RGB").resize((size, size), Image.Resampling.LANCZOS)
    return np.asarray(img, dtype=np.float32) / 255.0


def compute_jet_heatmap(inp: np.ndarray, gen: np.ndarray) -> np.ndarray:
    """Compute mean RGB absolute difference and map to uint8 RGB with jet colormap."""
    diff = np.abs(gen - inp).mean(axis=2)
    vmax = float(diff.max()) if diff.max() > 0 else 1.0
    norm_diff = np.clip(diff / vmax, 0.0, 1.0)
    rgba = plt.get_cmap("jet")(norm_diff)
    return (rgba[:, :, :3] * 255.0).astype(np.uint8)


def main():
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    fig = plt.figure(figsize=(9.6, 15.6))
    outer = gridspec.GridSpec(len(CATEGORIES), 1, figure=fig, hspace=0.14)

    for b_idx, (cat_dir, _cat_title, src_cat) in enumerate(CATEGORIES):
        folder = HEATMAP_ROOT / cat_dir
        raw_prompt = (folder / "prompt.txt").read_text(encoding="utf-8").strip()
        inp = load_rgb(folder / "input.png", IMAGE_SIZE)

        inner = gridspec.GridSpecFromSubplotSpec(
            2, 4, subplot_spec=outer[b_idx], wspace=0.05, hspace=0.06
        )

        # Top-left: Clean input image
        ax_in = fig.add_subplot(inner[0, 0])
        ax_in.imshow((inp * 255.0).astype(np.uint8), interpolation="none")
        ax_in.set_xticks([])
        ax_in.set_yticks([])
        for spine in ax_in.spines.values():
            spine.set_visible(True)
            spine.set_edgecolor("#475569")
            spine.set_linewidth(1.2)
        if b_idx == 0:
            ax_in.set_title(
                "Clean Input ($I_{\\mathrm{in}}$)",
                fontsize=10.0,
                fontweight="bold",
                color="#0F172A",
                pad=6,
            )

        # Bottom-left: plain prompt text + source category directly under the input image
        ax_card = fig.add_subplot(inner[1, 0])
        ax_card.set_xlim(0, 1)
        ax_card.set_ylim(0, 1)
        ax_card.axis("off")
        wrapped = textwrap.fill(f'"{raw_prompt}"', width=18)
        ax_card.text(
            0.5,
            0.82,
            wrapped,
            ha="center",
            va="top",
            fontsize=9.5,
            style="italic",
            color="#1E293B",
            linespacing=1.28,
        )
        ax_card.text(
            0.5,
            0.40,
            f"(defect from {src_cat})",
            ha="center",
            va="top",
            fontsize=8.5,
            fontweight="bold",
            color="#475569",
        )

        # Columns 1..3: 3 generated variations (top) + 3 difference heatmaps (bottom)
        for k in range(3):
            gen = load_rgb(folder / f"{cat_dir}_{k}.png", IMAGE_SIZE)
            heat = compute_jet_heatmap(inp, gen)

            ax_gen = fig.add_subplot(inner[0, k + 1])
            ax_gen.imshow((gen * 255.0).astype(np.uint8), interpolation="none")
            ax_gen.set_xticks([])
            ax_gen.set_yticks([])
            for spine in ax_gen.spines.values():
                spine.set_visible(True)
                spine.set_edgecolor("#15803D")
                spine.set_linewidth(1.3)
            if b_idx == 0:
                ax_gen.set_title(
                    f"Generated #{k + 1}",
                    fontsize=10.0,
                    fontweight="bold",
                    color="#15803D",
                    pad=6,
                )

            ax_heat = fig.add_subplot(inner[1, k + 1])
            ax_heat.imshow(heat, interpolation="none")
            ax_heat.set_xticks([])
            ax_heat.set_yticks([])
            for spine in ax_heat.spines.values():
                spine.set_visible(True)
                spine.set_edgecolor("#475569")
                spine.set_linewidth(1.1)

    fig.subplots_adjust(top=0.97, bottom=0.01, left=0.01, right=0.99)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/cross_defect_preview.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
