"""
Generate comparative surface EMG visualizations across Wide-Grip Pull-Ups,
Close-Grip Pull-Ups, and Standing Rows (Thoracic vs. Lumbar Latissimus Dorsi).
"""

from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


CUR_DIR = Path(__file__).resolve().parent
CSV_PATH = CUR_DIR / "emg_measurements.csv"
OUT_FIG = CUR_DIR / "emg_activation_comparison.png"


def main() -> None:
    df = pd.read_csv(CSV_PATH)
    exercises = ["Wide-Grip Pull-Ups", "Close-Grip Pull-Ups", "Standing Rows"]
    ch1 = df[df["channel"] == "Channel 1"].set_index("exercise").loc[exercises]
    ch2 = df[df["channel"] == "Channel 2"].set_index("exercise").loc[exercises]

    x = np.arange(len(exercises))
    width = 0.34

    plt.rcParams.update({"font.size": 9.5, "axes.titlesize": 11, "axes.titleweight": "bold"})
    fig, axes = plt.subplots(1, 3, figsize=(14.5, 5.0), dpi=180)
    fig.patch.set_facecolor("white")

    c1_color = "#2b6cb0"
    c2_color = "#c53030"

    metrics = [
        ("average_uV", "Average Activation (µV)", "Mean sEMG Amplitude"),
        ("peak_uV", "Peak Activation (µV)", "Peak Motor-Unit Recruitment"),
        ("power_uV2", "Signal Power (µV²)", "Total Muscular Work (Power)"),
    ]

    for ax, (col, ylabel, title) in zip(axes, metrics):
        b1 = ax.bar(x - width / 2, ch1[col], width, label="Ch 1: Thoracic Fibers", color=c1_color, edgecolor="#2d3748", lw=0.7)
        b2 = ax.bar(x + width / 2, ch2[col], width, label="Ch 2: Lumbar Fibers", color=c2_color, edgecolor="#2d3748", lw=0.7)

        ax.set_xticks(x)
        ax.set_xticklabels(["Wide-Grip\nPull-Ups", "Close-Grip\nPull-Ups", "Standing\nRows"])
        ax.set_ylabel(ylabel)
        ax.set_title(title)
        ax.set_ylim(0, max(ch1[col].max(), ch2[col].max()) * 1.22)
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)

        for bars in (b1, b2):
            for bar in bars:
                val = bar.get_height()
                fmt = f"{val:.0f}" if col == "peak_uV" else f"{val:.1f}"
                ax.text(bar.get_x() + bar.get_width() / 2, val + ax.get_ylim()[1] * 0.02, fmt, ha="center", va="bottom", fontsize=8.5, fontweight="bold")

    axes[0].legend(loc="upper left", fontsize=8.5, frameon=True)
    fig.suptitle(
        "Surface EMG (10–500 Hz Filtered) — Latissimus Dorsi Thoracic vs. Lumbar Activation",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.92])
    fig.savefig(OUT_FIG, dpi=180)
    plt.close(fig)
    print(f"Saved EMG comparison figure to {OUT_FIG}")


if __name__ == "__main__":
    main()
