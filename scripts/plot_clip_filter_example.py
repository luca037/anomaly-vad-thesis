"""Draw the OpenCLIP worked example from saved, full-precision scores.

Run compute_clip_filter_example.py once before running this script. Replotting
does not load the model. Text and tables are vector objects in the output PDF.
"""

import json
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "resources/results/filtering_example"
OUTPUT = ROOT / "img/chap4/clip_filter_example.pdf"


def main():
    d = json.loads((DATA / "scores.json").read_text())
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "pdf.fonttype": 42})
    fig = plt.figure(figsize=(7.3, 8.0), facecolor="white")
    canvas = fig.add_axes([0, 0, 1, 1])
    canvas.axis("off")

    def text(x, y, s, **kwargs):
        canvas.text(x, y, s, va="top", transform=canvas.transAxes, **kwargs)

    def heading(y, s):
        text(.025, y, s, fontweight="bold", fontsize=11)

    heading(.985, "1  Image pair and contrasting prompts")
    for x, name, label in [(.09, "generated.png", r"Generated image $I_{\mathrm{gen}}$ (row 0)"),
                            (.57, "input.png", r"Clean input $I_{\mathrm{in}}$ (row 1)")]:
        ax = fig.add_axes([x, .716, .32, .229])
        ax.imshow(Image.open(DATA / name))
        ax.axis("off")
        text(x + .16, .709, label, ha="center", fontsize=10)
    text(.04, .676, 'Instruction: "add an embedded contaminant"', fontsize=10)
    text(.04, .649, r'$T_{\mathrm{anom}}$ (column 0): "This is a damaged pill image with an embedded contaminant."', fontsize=9)
    text(.04, .624, r'$T_{\mathrm{norm}}$ (column 1): "This is an intact pill image without any damage."', fontsize=9)

    def matrix(left, bottom, width, height, values, title, subtitle):
        ax = fig.add_axes([left, bottom, width, height])
        ax.axis("off")
        ax.text(.5, 1.32, title, ha="center", va="bottom", fontsize=12)
        ax.text(.5, 1.12, subtitle, ha="center", va="bottom", fontsize=9)
        table = ax.table(cellText=[[f"{v:.3f}" for v in row] for row in values],
                         rowLabels=["Generated", "Clean"],
                         colLabels=["Anomaly", "Intact"],
                         cellLoc="center", rowLoc="right", bbox=[.23, 0, .77, 1])
        table.auto_set_font_size(False)
        table.set_fontsize(10)
        for (r, c), cell in table.get_celld().items():
            cell.set_edgecolor("#c8cdd3")
            cell.set_linewidth(.6)
            if r == 0 or c == -1:
                cell.set_facecolor("#edf1f5")
            else:
                cell.set_facecolor("#fff8e6")

    heading(.581, "2  Scaled cosine similarities")
    matrix(.25, .436, .48, .083, d["logits"],
           r"$L_{i,j}=\tau_{\mathrm{clip}}\,\hat{v}_i^\top\hat{t}_j$",
           rf'$\tau_{{\mathrm{{clip}}}} = {d["logit_scale"]:.3f}$')

    heading(.413, "3  Softmax probabilities")
    matrix(.06, .257, .40, .083, d["p_img"], r"$P^{(\mathrm{img})}$", "Compare images within each column")
    matrix(.55, .257, .40, .083, d["p_txt"], r"$P^{(\mathrm{txt})}$", "Compare prompts within each row")
    a, b = d["logits"][0][0], d["logits"][1][0]
    text(.04, .238,
         rf'For example: $P^{{(\mathrm{{img}})}}_{{0,0}} = '
         rf'\frac{{e^{{{a:.3f}}}}}{{e^{{{a:.3f}}}+e^{{{b:.3f}}}}} '
         rf'\approx {d["p_img"][0][0]:.3f}$', fontsize=12)

    heading(.170, "4  Apply all three rejection conditions")
    p, q = d["p_img"], d["p_txt"]
    lines = [
        rf'$P^{{(\mathrm{{img}})}}_{{0,0}} < P^{{(\mathrm{{img}})}}_{{1,0}}$'
        rf' :   ${p[0][0]:.3f} < {p[1][0]:.3f}$',
        rf'$P^{{(\mathrm{{img}})}}_{{1,1}} < P^{{(\mathrm{{img}})}}_{{0,1}}$'
        rf' :   ${p[1][1]:.3f} < {p[0][1]:.3f}$',
        rf'$P^{{(\mathrm{{txt}})}}_{{0,0}} < P^{{(\mathrm{{txt}})}}_{{0,1}}$'
        rf' :   ${q[0][0]:.3f} < {q[0][1]:.3f}$',
    ]
    for y, s, condition in zip([.135, .100, .065], lines, d["conditions"]):
        text(.05, y, s, fontsize=11)
        text(.65, y, "True" if condition else "False", fontsize=11)
    color = "#a82b2b" if d["rejected"] else "#27633a"
    text(.985, .125, "REJECT" if d["rejected"] else "RETAIN", ha="right",
         color=color, fontweight="bold", fontsize=14)
    text(.985, .087, "All three conditions hold." if d["rejected"] else "At least one condition is false.",
         ha="right", fontsize=9)
    text(.5, .019, "Values rounded to three decimals; the decision uses full precision.",
         ha="center", fontsize=8, color="#555555")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUTPUT, bbox_inches="tight", pad_inches=.03)
    plt.close(fig)
    print(OUTPUT)


if __name__ == "__main__":
    main()
