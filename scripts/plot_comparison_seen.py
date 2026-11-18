"""Generate Figure 5.1: Qualitative comparison on the 7 seen training categories.

Compares Clean Input | Vanilla Instruct-Pix2Pix | Distilled (Ours) | MIRAGE
across all 7 categories seen during distillation training (1 defect per category).

Inputs: resources/results/distillation/<category>__<defect>/
  {input.png, vanilla.png, generated.png, mirage.png, prompt.txt}

Output: img/chap5/comparison_seen.pdf
"""

from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

DISTILL_ROOT = Path("resources/results/distillation")
OUT_PDF = Path("img/chap5/comparison_seen.pdf")

# ---------------------------------------------------------------------------
# Quality / resolution knob:
# Change IMAGE_SIZE (e.g. 256, 384, 512, None) to trade sharpness vs PDF size.
# ---------------------------------------------------------------------------
IMAGE_SIZE = 384

# One folder per seen category (swap with the alternative folder in
# resources/results/distillation/ if you want the other defect):
#   cable:      cable__melted_insulation       | cable__corroded_copper
#   hazelnut:   hazelnut__insect_bore_hole     | hazelnut__surface_mold
#   leather:    leather__cigarette_burn        | leather__sun_fading   | hazelnut__surface_abrasions
#   pill:       pill__fractured_surface        | pill__moisture_spotting
#   screw:      screw__peeling_plating          | screw__gouged_smooth_shank | screw__surface_corrosion
#   tile:       tile__chemical_stain           | tile__chipped_edge
#   transistor: transistor__thermal_damage_burn_mark | transistor__snapped_terminal
SELECTED = [
    ("cable__corroded_copper", "Cable"),
    ("hazelnut__surface_abrasions", "Hazelnut"),
    ("leather__cigarette_burn", "Leather"),
    ("pill__fractured_surface", "Pill"),
    ("screw__peeling_plating", "Screw"),
    ("tile__chipped_edge", "Tile"),
    ("transistor__thermal_damage_burn_mark", "Transistor"),
]

COL_SPECS = [
    ("input.png", "Clean Input", "#475569"),
    ("vanilla.png", "Vanilla IP2P", "#B91C1C"),
    ("generated.png", "Distilled (Ours)", "#15803D"),
    ("mirage.png", "MIRAGE (Teacher)", "#1D4ED8"),
]


def load_img(path: Path) -> Image.Image:
    """Load an RGB image at IMAGE_SIZE."""
    img = Image.open(path).convert("RGB")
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

    nrows = len(SELECTED)
    ncols = len(COL_SPECS)
    fig, axes = plt.subplots(nrows, ncols, figsize=(9.6, 15.2), squeeze=False)

    for r, (folder_name, cat_label) in enumerate(SELECTED):
        folder = DISTILL_ROOT / folder_name
        defect_name = (folder / "prompt.txt").read_text(encoding="utf-8").strip()
        # Wrap long defect names nicely under the category label
        if len(defect_name) > 18 and " (" in defect_name:
            defect_display = defect_name.replace(" (", "\n(")
        else:
            defect_display = defect_name

        for c, (fname, col_title, border_color) in enumerate(COL_SPECS):
            ax = axes[r, c]
            ax.imshow(load_img(folder / fname), interpolation="none")
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_visible(True)
                spine.set_edgecolor(border_color)
                spine.set_linewidth(1.8 if c in (1, 2) else 1.1)

            if r == 0:
                ax.set_title(
                    col_title,
                    fontsize=10.5,
                    fontweight="bold",
                    color=border_color,
                    pad=8,
                )
            if c == 0:
                ax.set_ylabel(
                    f"{cat_label}\n({defect_display})",
                    fontsize=9.5,
                    fontweight="bold",
                    color="#0F172A",
                    labelpad=10,
                )

    fig.subplots_adjust(wspace=0.05, hspace=0.05, top=0.96, bottom=0.01, left=0.14, right=0.99)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/comparison_seen_preview.png", dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
