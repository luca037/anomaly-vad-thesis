"""Generate Figure 5.5: OpenCLIP quality filtering statistics (percentages only).

Parses resources/results/clip_filter_out.txt and plots a two-panel vector PDF
showing ONLY percentages (no raw image counts):
  Left:  Per-category rejection rate (%) across the 7 Seen and 4 Unseen categories.
  Right: Defect classes with rejection rate >= 1.5% (explaining where rejections occur).

Output: img/chap5/clip_filter_stats.pdf
"""

from pathlib import Path
import re

import matplotlib.pyplot as plt
from matplotlib.patches import Patch
import numpy as np

TXT_PATH = Path("resources/results/clip_filter_out.txt")
OUT_PDF = Path("img/chap5/clip_filter_stats.pdf")

SEEN_CATS = ["cable", "screw", "transistor", "pill", "hazelnut", "tile", "leather"]
UNSEEN_CATS = ["carpet", "capsule", "wood", "metal_nut"]


def parse_clip_overview(path: Path):
    """Parse per-object and per-defect rejection percentages from clip_filter_out.txt."""
    obj_pct = {}
    defect_pct = []
    cur_obj = None
    line_re = re.compile(r"^\s*([a-zA-Z0-9_ ]+?)\s*:\s*\d+\s+bad\s*/\s*\d+\s+total\s*\(\s*([0-9.]+)%\)")

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line or line.startswith("grand total") or line.startswith("CLIP filter"):
            continue
        if not line.startswith(" "):
            cur_obj = line.strip()
            continue
        m = line_re.match(line)
        if m and cur_obj:
            name = m.group(1).strip()
            pct = float(m.group(2))
            if name == "object total":
                obj_pct[cur_obj] = pct
            else:
                defect_pct.append((f"{cur_obj}/{name}", cur_obj, pct))
    return obj_pct, defect_pct


def main():
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    obj_pct, defect_pct = parse_clip_overview(TXT_PATH)

    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.3), gridspec_kw={"width_ratios": [1.15, 1.0]})

    # --- Panel 1: Per-category rejection rate (%) ---
    cats = SEEN_CATS + UNSEEN_CATS
    vals = [obj_pct.get(c, 0.0) for c in cats]
    colors = ["#2563EB" if c in SEEN_CATS else "#D97706" for c in cats]
    x = np.arange(len(cats))

    bars = ax1.bar(x, vals, width=0.62, color=colors, edgecolor="#1E293B", linewidth=0.8, zorder=3)
    for bar, v in zip(bars, vals):
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            v + 0.12,
            f"{v:.1f}%",
            ha="center",
            va="bottom",
            fontsize=8.3,
            fontweight="bold",
            color="#0F172A",
        )

    # Vertical separator between Seen and Unseen
    ax1.axvline(len(SEEN_CATS) - 0.5, color="#64748B", linestyle="--", linewidth=1.1, zorder=2)
    mean_pct = float(np.mean(vals))
    ax1.axhline(mean_pct, color="#DC2626", linestyle=":", linewidth=1.2, zorder=2, label=f"Mean ({mean_pct:.1f}%)")

    ax1.set_xticks(x)
    ax1.set_xticklabels([c.replace("_", " ") for c in cats], fontsize=8.8, rotation=28, ha="right")
    ax1.set_ylabel("Rejected generations (%)", fontsize=10)
    #ax1.set_title("(a) Rejection Rate per Object Category", fontsize=10.8, fontweight="bold", pad=8)
    ax1.set_ylim(0, 5.2)
    ax1.grid(axis="y", linestyle="--", alpha=0.35, zorder=1)

    legend_handles = [
        Patch(facecolor="#2563EB", edgecolor="#1E293B", label="Seen categories (train)"),
        Patch(facecolor="#D97706", edgecolor="#1E293B", label="Unseen categories (L-O-O)"),
        plt.Line2D([0], [0], color="#DC2626", linestyle=":", linewidth=1.2, label=f"Category mean ({mean_pct:.1f}%)"),
    ]
    ax1.legend(handles=legend_handles, loc="upper right", fontsize=8.5, frameon=True)

    # --- Panel 2: Top individual defect classes with rejection rate >= 2.0% ---
    top_defects = sorted([d for d in defect_pct if d[2] >= 2.0], key=lambda t: t[2])
    labels_d = [t[0] for t in top_defects]
    vals_d = [t[2] for t in top_defects]
    y = np.arange(len(labels_d))

    bars_d = ax2.barh(y, vals_d, height=0.64, color="#6366F1", edgecolor="#1E293B", linewidth=0.8, zorder=3)
    for bar, v in zip(bars_d, vals_d):
        ax2.text(
            v + 0.18,
            bar.get_y() + bar.get_height() / 2,
            f"{v:.1f}%",
            ha="left",
            va="center",
            fontsize=8.3,
            fontweight="bold",
            color="#0F172A",
        )

    ax2.set_yticks(y)
    ax2.set_yticklabels(labels_d, fontsize=8.5)
    ax2.set_xlabel("Rejected generations (%)", fontsize=10)
    #ax2.set_title("(b) Defect Classes with Highest Rejection Rate", fontsize=10.8, fontweight="bold", pad=8)
    ax2.set_xlim(0, 11.2)
    ax2.grid(axis="x", linestyle="--", alpha=0.35, zorder=1)

    fig.tight_layout()
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/clip_filter_preview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
