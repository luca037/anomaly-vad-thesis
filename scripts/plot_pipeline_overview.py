"""Generate a clean, minimal vector PDF diagram of the Anomaly InstructPix2Pix pipeline.

Output: img/chap4/pipeline_overview.pdf
"""

from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


def add_box(
    ax,
    x,
    y,
    w,
    h,
    title,
    subtitle="",
    facecolor="#F5F7FA",
    edgecolor="#334155",
    title_color="#0F172A",
    sub_color="#475569",
    badge=None,
    badge_color="#1E40AF",
    lw=1.4,
    rounding=0.18,
):
    """Draw a rounded card with a bold title, optional subtitle, and optional stage badge."""
    box = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0.02,rounding_size={rounding}",
        facecolor=facecolor,
        edgecolor=edgecolor,
        linewidth=lw,
        zorder=2,
    )
    ax.add_patch(box)

    if badge is not None:
        badge_w = 0.95
        badge_h = 0.34
        bx = x + 0.14
        by = y + h - badge_h / 2
        bpatch = FancyBboxPatch(
            (bx, by),
            badge_w,
            badge_h,
            boxstyle="round,pad=0.01,rounding_size=0.10",
            facecolor=badge_color,
            edgecolor="none",
            zorder=4,
        )
        ax.add_patch(bpatch)
        ax.text(
            bx + badge_w / 2,
            by + badge_h / 2,
            badge,
            ha="center",
            va="center",
            fontsize=8.5,
            fontweight="bold",
            color="white",
            zorder=5,
        )

    if subtitle:
        ax.text(
            x + w / 2,
            y + h * 0.62,
            title,
            ha="center",
            va="center",
            fontsize=10.5,
            fontweight="bold",
            color=title_color,
            zorder=3,
        )
        ax.text(
            x + w / 2,
            y + h * 0.28,
            subtitle,
            ha="center",
            va="center",
            fontsize=8.7,
            color=sub_color,
            linespacing=1.25,
            zorder=3,
        )
    else:
        ax.text(
            x + w / 2,
            y + h / 2,
            title,
            ha="center",
            va="center",
            fontsize=10.2,
            fontweight="bold",
            color=title_color,
            zorder=3,
        )


def add_arrow(ax, start, end, label="", color="#334155", rad=0.0, label_offset=(0, 0.16)):
    """Draw a clean arrow between two points."""
    arrow = FancyArrowPatch(
        start,
        end,
        connectionstyle=f"arc3,rad={rad}",
        arrowstyle="-|>,head_length=6,head_width=3.8",
        linewidth=1.4,
        color=color,
        zorder=3,
    )
    ax.add_patch(arrow)
    if label:
        mx = (start[0] + end[0]) / 2 + label_offset[0]
        my = (start[1] + end[1]) / 2 + label_offset[1]
        ax.text(
            mx,
            my,
            label,
            ha="center",
            va="center",
            fontsize=8.2,
            color="#334155",
            style="italic",
            zorder=4,
        )


def main():
    out_dir = Path("img/chap4")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_pdf = out_dir / "pipeline_overview.pdf"

    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    fig, ax = plt.subplots(figsize=(11.5, 4.4))
    ax.set_xlim(0, 14.0)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    # Top row: Stage 1 (Distillation) -> Stage 2 (Alignment)
    # Bottom row: Stage 3 (Generation & Filtering) -> Stage 4 (Evaluation)
    w_box, h_box = 3.15, 1.55
    w_in, h_in = 2.35, 1.25

    # --- Top row (y = 3.05) ---
    y_top = 3.05
    # Data input box (left)
    add_box(
        ax,
        0.25,
        y_top + 0.15,
        w_in,
        h_in,
        "Training Data",
        "MVTec clean images\n+ MIRAGE defects & prompts",
        facecolor="#F8FAFC",
        edgecolor="#64748B",
    )

    # Stage 1: Distillation
    x_s1 = 3.30
    add_box(
        ax,
        x_s1,
        y_top,
        w_box,
        h_box,
        "Knowledge Distillation",
        "Fine-tune Instruct-Pix2Pix\n(full UNet, prompt augmentation)",
        facecolor="#EFF6FF",
        edgecolor="#2563EB",
        badge="Stage 1",
        badge_color="#2563EB",
    )

    # Stage 2: Alignment
    x_s2 = 7.45
    add_box(
        ax,
        x_s2,
        y_top,
        w_box,
        h_box,
        "Preference Alignment",
        "Diffusion-DPO on winner/loser\npairs (preserve object details)",
        facecolor="#F5F3FF",
        edgecolor="#7C3AED",
        badge="Stage 2",
        badge_color="#7C3AED",
    )

    # Aligned Generator output (top right)
    add_box(
        ax,
        11.35,
        y_top + 0.15,
        2.40,
        h_in,
        "Anomaly Generator",
        "Distilled / Aligned\nInstruct-Pix2Pix",
        facecolor="#ECFDF5",
        edgecolor="#059669",
    )

    # Arrows on top row
    add_arrow(ax, (0.25 + w_in, y_top + h_box / 2), (x_s1, y_top + h_box / 2))
    add_arrow(
        ax,
        (x_s1 + w_box, y_top + h_box / 2),
        (x_s2, y_top + h_box / 2),
        label="SFT weights",
        label_offset=(0, 0.22),
    )
    add_arrow(ax, (x_s2 + w_box, y_top + h_box / 2), (11.35, y_top + h_box / 2))

    # --- Bottom row (y = 0.55) ---
    y_bot = 0.55
    # Clean image + prompt input (bottom left)
    add_box(
        ax,
        0.25,
        y_bot + 0.15,
        w_in,
        h_in,
        "Inference Input",
        "MVTec clean image\n+ short defect prompt",
        facecolor="#F8FAFC",
        edgecolor="#64748B",
    )

    # Stage 3: Defect & Mask Generation
    x_s3 = 3.30
    add_box(
        ax,
        x_s3,
        y_bot,
        w_box,
        h_box,
        "Generation & Filtering",
        "Synthetic defect + Otsu mask\n+ OpenCLIP quality filter",
        facecolor="#FFFBEB",
        edgecolor="#D97706",
        badge="Stage 3",
        badge_color="#D97706",
    )

    # Synthetic dataset box (middle bottom)
    add_box(
        ax,
        x_s2,
        y_bot + 0.15,
        w_box,
        h_in,
        "Synthetic Dataset",
        "Filtered defect images\n& pixel-level binary masks",
        facecolor="#F8FAFC",
        edgecolor="#64748B",
    )

    # Stage 4: Evaluation
    add_box(
        ax,
        11.35,
        y_bot,
        2.40,
        h_box,
        "Evaluation",
        "KID score, ResNet-34\n& DRAEM U-Net on MVTec",
        facecolor="#FEF2F2",
        edgecolor="#DC2626",
        badge="Stage 4",
        badge_color="#DC2626",
    )

    # Connector from Anomaly Generator (top-right) down to Stage 3 (Generation)
    # Draw a clean orthogonal path via y_mid = 2.48
    y_mid = 2.48
    x_gen_center = 11.35 + 2.40 / 2
    x_s3_center = x_s3 + w_box / 2
    ax.plot(
        [x_gen_center, x_gen_center, x_s3_center],
        [y_top + 0.15, y_mid, y_mid],
        color="#059669",
        linewidth=1.4,
        linestyle="--",
        zorder=2,
    )
    add_arrow(ax, (x_s3_center, y_mid), (x_s3_center, y_bot + h_box), color="#059669")
    ax.text(
        (x_gen_center + x_s3_center) / 2,
        y_mid + 0.15,
        "frozen generator weights",
        ha="center",
        va="center",
        fontsize=8.2,
        color="#047857",
        style="italic",
    )

    # Arrows on bottom row
    add_arrow(ax, (0.25 + w_in, y_bot + h_box / 2), (x_s3, y_bot + h_box / 2))
    add_arrow(ax, (x_s3 + w_box, y_bot + h_box / 2), (x_s2, y_bot + h_box / 2))
    add_arrow(ax, (x_s2 + w_box, y_bot + h_box / 2), (11.35, y_bot + h_box / 2))

    fig.tight_layout(pad=0.1)
    fig.savefig(out_pdf, bbox_inches="tight")
    fig.savefig("/tmp/pipeline_preview.png", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out_pdf}")


if __name__ == "__main__":
    main()
