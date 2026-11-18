"""Generate Figure 4.3: Automatic Otsu mask extraction pipeline.

Reads the 3 examples in resources/results/mask_extraction/
(hazelnut/cut, tile/crack, transistor/chipped_edge) and plots a 3x4 grid:
  Columns: Clean Input (I_in) | Generated Defect (I_gen) |
           Difference Heatmap D(u,v) | Binary Otsu Mask M(u,v)
  Rows:    Hazelnut (cut), Tile (crack), Transistor (chipped edge)

Output: img/chap4/otsu_mask_extraction.pdf
"""

from pathlib import Path

import matplotlib.cm as cm
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

MASK_ROOT = Path("resources/results/mask_extraction")
OUT_PDF = Path("img/chap4/otsu_mask_extraction.pdf")

# ---------------------------------------------------------------------------
# Quality / resolution knob:
# Change IMAGE_SIZE (e.g. 256, 384, 512) to trade sharpness vs PDF file size.
# ---------------------------------------------------------------------------
IMAGE_SIZE = 512

SAMPLES = [
    ("hazelnut/cut", "Hazelnut\n(cut)"),
    ("tile/crack", "Tile\n(crack)"),
    ("transistor/chipped_edge", "Transistor\n(chipped edge)"),
]

COL_TITLES = [
    "Clean Input ($I_{\\mathrm{in}}$)",
    "Generated Defect ($I_{\\mathrm{gen}}$)",
    "Difference Heatmap $D(u,v)$",
    "Binary Otsu Mask $M(u,v)$",
]


def load_rgb(path: Path, size: int) -> np.ndarray:
    """Load an image as float32 RGB in [0, 1] resized to (size, size)."""
    img = Image.open(path).convert("RGB").resize((size, size), Image.Resampling.LANCZOS)
    return np.asarray(img, dtype=np.float32) / 255.0


def load_mask(path: Path, size: int) -> np.ndarray:
    """Load a binary mask as uint8 RGB (0 or 255) resized to (size, size)."""
    img = Image.open(path).convert("L").resize((size, size), Image.Resampling.NEAREST)
    arr = np.asarray(img, dtype=np.uint8)
    return np.stack([arr, arr, arr], axis=-1)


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

    nrows = len(SAMPLES)
    ncols = 4
    fig, axes = plt.subplots(nrows, ncols, figsize=(11.2, 8.2), squeeze=False)

    for r, (rel_dir, row_label) in enumerate(SAMPLES):
        sample_dir = MASK_ROOT / rel_dir
        inp = load_rgb(sample_dir / "input.png", IMAGE_SIZE)
        gen = load_rgb(sample_dir / "generated.png", IMAGE_SIZE)
        heat_rgb = compute_jet_heatmap(inp, gen)
        mask_rgb = load_mask(sample_dir / "mask.png", IMAGE_SIZE)

        panels = [
            (inp * 255.0).astype(np.uint8),
            (gen * 255.0).astype(np.uint8),
            heat_rgb,
            mask_rgb,
        ]

        for c, panel in enumerate(panels):
            ax = axes[r, c]
            ax.imshow(panel, interpolation="none")
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_visible(True)
                spine.set_edgecolor("#475569")
                spine.set_linewidth(1.1)

            if r == 0:
                ax.set_title(
                    COL_TITLES[c],
                    fontsize=10.2,
                    fontweight="bold",
                    color="#0F172A",
                    pad=8,
                )
            if c == 0:
                ax.set_ylabel(
                    row_label,
                    fontsize=10.2,
                    fontweight="bold",
                    color="#1E293B",
                    labelpad=10,
                )

    fig.subplots_adjust(wspace=0.05, hspace=0.06, top=0.93, bottom=0.02, left=0.10, right=0.99)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/otsu_mask_preview.png", dpi=160, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
