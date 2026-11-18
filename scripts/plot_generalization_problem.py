"""Show limitations of transferring defects from other categories to a capsule.

Uses the same 2x4 block layout and per-image heatmap normalization as
plot_cross_defect.py. Run from the repository root:
    .venv/bin/python scripts/plot_generalization_problem.py

Output: img/chap5/generalization_problem.pdf
"""

from pathlib import Path
import textwrap

import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt

from plot_cross_defect import compute_jet_heatmap, load_rgb

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "resources/results/general_problem"
OUT_PDF = ROOT / "img/chap5/generalization_problem.pdf"
IMAGE_SIZE = 320
SOURCES = ["cable", "pill", "hazelnut", "transistor"]


def image_panel(fig, position, pixels, title=None):
    ax = fig.add_subplot(position)
    ax.imshow(pixels, interpolation="none")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor("#475569")
        spine.set_linewidth(1.2)
    if title:
        ax.set_title(title, fontsize=10, fontweight="bold", color="#0F172A", pad=6)
    return ax


def main():
    plt.rcParams.update({"font.family": "sans-serif",
                         "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
                         "pdf.fonttype": 42})
    inp = load_rgb(DATA / "input.png", IMAGE_SIZE)
    fig = plt.figure(figsize=(9.6, 15.6))
    outer = gridspec.GridSpec(len(SOURCES), 1, figure=fig, hspace=0.14)
    for row, source in enumerate(SOURCES):
        folder = DATA / f"capsule_{source}"
        prompt = (folder / "prompt.txt").read_text().strip()
        inner = gridspec.GridSpecFromSubplotSpec(
            2, 4, subplot_spec=outer[row], wspace=0.05, hspace=0.06)
        image_panel(fig, inner[0, 0], inp,
                    r"Clean Input ($I_{\mathrm{in}}$)" if row == 0 else None)
        card = fig.add_subplot(inner[1, 0])
        card.axis("off")
        card.text(.5, .82, textwrap.fill(f'"{prompt}"', width=18),
                  ha="center", va="top", fontsize=9.5, style="italic",
                  color="#1E293B", linespacing=1.28)
        card.text(.5, .40, f"(defect from {source})", ha="center", va="top",
                  fontsize=8.5, fontweight="bold", color="#475569")
        for k in range(3):
            gen = load_rgb(folder / f"capsule_{k}.png", IMAGE_SIZE)
            image_panel(fig, inner[0, k + 1], gen,
                        f"Generated #{k + 1}" if row == 0 else None)
            image_panel(fig, inner[1, k + 1], compute_jet_heatmap(inp, gen))
    fig.subplots_adjust(top=.97, bottom=.01, left=.01, right=.99)
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
