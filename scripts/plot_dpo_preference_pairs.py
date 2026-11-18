"""Generate Figure 4.2: DPO preference quadruples across the 5 pill defect types.

Reads from resources/results/dpo_train_images/metadata.jsonl and
resources/results/mvtec/pill/train/good/, and saves a 3x5 grid
(Clean input / Winner / Loser across the 5 defect types) to
img/chap4/dpo_preference_pairs.pdf.
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

DPO_ROOT = Path("resources/results/dpo_train_images")
OUT_PDF = Path("img/chap4/dpo_preference_pairs.pdf")

# Representative sample per defect folder: (folder_name, filename, column_title, prompt_short)
SELECTED = [
    ("crack", "000.png", "Crack", '"<style1>add a crack\nto the pill"'),
    (
        "contaminant",
        "027.png",
        "Embedded Contaminant",
        '"<style1>add an embedded\ncontaminant to the pill"',
    ),
    (
        "hairline",
        "081.png",
        "Hairline Crack",
        '"<style1>add a hairline\ncrack to the pill"',
    ),
    (
        "hole",
        "061.png",
        "Insect Bore Hole",
        '"<style1>add an insect bore\nhole to the pill"',
    ),
    (
        "edge",
        "040.png",
        "Chipped Edge",
        '"<style1>a pill with a\nchipped edge"',
    ),
]

ROW_SPECS = [
    ("original_image", "Clean Input ($c_I$)", "#475569"),
    ("winner_image", "Winner ($x_0^w$)", "#15803D"),
    ("loser_image", "Loser ($x_0^l$)", "#B91C1C"),
]

# ---------------------------------------------------------------------------
# Quality / resolution knob:
# Change IMAGE_SIZE (in pixels, e.g. 256, 384, 512, 800) to trade off
# sharpness vs. PDF file size. 512 is the native generator resolution.
# ---------------------------------------------------------------------------
IMAGE_SIZE = 512


def load_lookup(metadata_path: Path):
    """Index metadata.jsonl rows by (defect_folder, filename)."""
    lookup = {}
    with open(metadata_path, "r", encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            parts = Path(row["winner_image"]).parts
            # e.g. ('pill', 'crack', 'winner', '000.png')
            defect = parts[-3]
            fname = parts[-1]
            lookup[(defect, fname)] = row
    return lookup


def main():
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    lookup = load_lookup(DPO_ROOT / "metadata.jsonl")

    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    n_rows = len(ROW_SPECS)
    n_cols = len(SELECTED)
    fig, axes = plt.subplots(n_rows, n_cols, figsize=(12.5, 7.6))

    for col_idx, (defect, fname, col_title, prompt_short) in enumerate(SELECTED):
        row_data = lookup[(defect, fname)]
        for row_idx, (key, row_label, border_color) in enumerate(ROW_SPECS):
            ax = axes[row_idx, col_idx]
            img_path = (DPO_ROOT / row_data[key]).resolve()
            img = Image.open(img_path).convert("RGB")
            if IMAGE_SIZE is not None:
                img = img.resize((IMAGE_SIZE, IMAGE_SIZE), Image.Resampling.LANCZOS)
            # interpolation="none" embeds the exact pixel grid in the PDF
            # instead of resampling at matplotlib's default 100 DPI.
            ax.imshow(img, interpolation="none")
            ax.set_xticks([])
            ax.set_yticks([])

            for spine in ax.spines.values():
                spine.set_visible(True)
                spine.set_edgecolor(border_color)
                spine.set_linewidth(2.2 if row_idx > 0 else 1.2)

            if row_idx == 0:
                ax.set_title(
                    f"{col_title}\n",
                    fontsize=10.5,
                    fontweight="bold",
                    color="#0F172A",
                    pad=14,
                )
                ax.text(
                    0.5,
                    1.02,
                    prompt_short,
                    transform=ax.transAxes,
                    ha="center",
                    va="bottom",
                    fontsize=7.8,
                    style="italic",
                    color="#334155",
                )

            if col_idx == 0:
                ax.set_ylabel(
                    row_label,
                    fontsize=10.5,
                    fontweight="bold",
                    color=border_color,
                    labelpad=8,
                )

    fig.subplots_adjust(wspace=0.06, hspace=0.06, top=0.88, bottom=0.02, left=0.08, right=0.99)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/dpo_pairs_preview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
