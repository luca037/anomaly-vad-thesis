"""Generate Figure 5.9: Diffusion-DPO training loss and implicit accuracy curves.

Reads resources/results/wandb/dpo_history.csv and plots a two-panel vector PDF:
  Left:  Diffusion-DPO loss L_DPO vs. optimization step (1..750)
  Right: Implicit preference accuracy Acc_implicit (%) vs. optimization step

Output: img/chap5/dpo_training_curve.pdf
"""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

CSV_PATH = Path("resources/results/wandb/dpo_history.csv")
OUT_PDF = Path("img/chap5/dpo_training_curve.pdf")


def ema_smooth(values: np.ndarray, alpha: float = 0.06) -> np.ndarray:
    """Compute an exponential moving average for visual smoothing."""
    out = np.empty_like(values, dtype=np.float64)
    out[0] = values[0]
    for i in range(1, len(values)):
        out[i] = alpha * values[i] + (1.0 - alpha) * out[i - 1]
    return out


def main():
    OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
    steps, losses, accs = [], [], []
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if not row.get("train_loss") or not row.get("implicit_acc"):
                continue
            step = int(float(row["_step"]))
            loss = float(row["train_loss"])
            acc = float(row["implicit_acc"])
            # Each epoch has 200 / 8 = 25 micro-batches (12 full 2-micro-batch
            # steps + 1 trailing 1-micro-batch step at step % 13 == 0 that was
            # divided by gradient_accumulation_steps=2 when logged).
            if step % 13 == 0:
                loss *= 2.0
                acc = min(1.0, acc * 2.0)
            steps.append(step)
            losses.append(loss)
            accs.append(acc * 100.0)

    steps = np.array(steps)
    order = np.argsort(steps)
    steps = steps[order]
    losses = np.array(losses)[order]
    accs = np.array(accs)[order]

    losses_ema = ema_smooth(losses, alpha=0.06)
    accs_ema = ema_smooth(accs, alpha=0.06)

    plt.rcParams.update(
        {
            "font.family": "sans-serif",
            "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        }
    )

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 3.8))

    # Left panel: DPO training loss
    ax1.plot(steps, losses, color="#C4B5FD", linewidth=0.9, alpha=0.55, label="Per-step loss")
    ax1.plot(steps, losses_ema, color="#6D28D9", linewidth=2.2, label="Smoothed (EMA)")
    ax1.set_xlabel("Optimization step", fontsize=10)
    ax1.set_ylabel("Diffusion-DPO loss ($\\mathcal{L}_{\\mathrm{DPO}}$)", fontsize=10)
    #ax1.set_title("Diffusion-DPO Training Loss", fontsize=11, fontweight="bold", pad=8)
    ax1.set_xlim(0, 750)
    ax1.set_ylim(0, 1.05)
    ax1.grid(True, linestyle="--", alpha=0.35)
    ax1.legend(loc="upper right", frameon=True, fontsize=9)

    # Right panel: Implicit preference accuracy
    ax2.axhline(50.0, color="#64748B", linestyle=":", linewidth=1.2, label="Random chance (50%)")
    ax2.plot(steps, accs, color="#86EFAC", linewidth=0.9, alpha=0.55, label="Per-step accuracy")
    ax2.plot(steps, accs_ema, color="#15803D", linewidth=2.2, label="Smoothed (EMA)")
    ax2.set_xlabel("Optimization step", fontsize=10)
    ax2.set_ylabel("Implicit accuracy ($\\mathrm{Acc}_{\\mathrm{implicit}}$, %)", fontsize=10)
    #ax2.set_title("Implicit Preference Accuracy", fontsize=11, fontweight="bold", pad=8)
    ax2.set_xlim(0, 750)
    ax2.set_ylim(25, 103)
    ax2.grid(True, linestyle="--", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True, fontsize=9)

    fig.tight_layout()
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig("/tmp/dpo_curve_preview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {OUT_PDF} ({OUT_PDF.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    main()
