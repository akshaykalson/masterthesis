"""Create the clean-result comparison used in the thesis.

The input is the final three-replicate aggregate exported by the Iteration 4
experiment notebook. The figure focuses only on ViT-B/16 to ShuffleNetV2
distillation and spells out the model pair in the legend.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd


STUDENT = "shufflenet_v2_x0_5"
ALPHA_STYLES = {
    0.25: {
        "color": "#0072B2",
        "marker": "o",
        "label": "ViT-B/16, alpha = 0.25, KD ShuffleNetV2 x0.5",
    },
    0.50: {
        "color": "#D55E00",
        "marker": "D",
        "label": "ViT-B/16, alpha = 0.50, KD ShuffleNetV2 x0.5",
    },
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-csv", type=Path, required=True)
    parser.add_argument("--accuracy-png", type=Path, required=True)
    parser.add_argument("--accuracy-pdf", type=Path, required=True)
    parser.add_argument("--macro-f1-png", type=Path, required=True)
    parser.add_argument("--macro-f1-pdf", type=Path, required=True)
    return parser.parse_args()


def family_id(teacher: str, alpha: float, temperature: int) -> str:
    return (
        f"kd::{STUDENT}::{teacher}::a{alpha:.2f}::t{temperature}"
    )


def one_value(rows: pd.DataFrame, identifier: str, column: str) -> float:
    selected = rows.loc[rows["family_id"] == identifier, column]
    if len(selected) != 1:
        raise ValueError(
            f"Expected one clean row for {identifier!r}; found {len(selected)}"
        )
    return 100.0 * float(selected.iloc[0])


def render_metric(
    clean: pd.DataFrame,
    column: str,
    title: str,
    limits: tuple[float, float],
    tick_step: float,
    output_png: Path,
    output_pdf: Path,
) -> None:
    temperatures = [2, 4, 8]
    x_values = list(range(len(temperatures)))
    baseline_id = f"baseline::{STUDENT}"

    figure, axis = plt.subplots(figsize=(8.4, 6.0))
    baseline = one_value(clean, baseline_id, column)
    axis.axvspan(0.88, 1.12, color="#F1F5F9", zorder=0)
    axis.axhline(
        baseline,
        color="#6B7280",
        linestyle="--",
        linewidth=3.0,
        label="Scratch ShuffleNetV2 x0.5 (no KD)",
        zorder=2,
    )
    for alpha, style in ALPHA_STYLES.items():
        values = [
            one_value(
                clean,
                family_id("vit_b16", alpha, temperature),
                column,
            )
            for temperature in temperatures
        ]
        axis.plot(
            x_values,
            values,
            color=style["color"],
            marker=style["marker"],
            markersize=8,
            markeredgecolor="white",
            markeredgewidth=1.0,
            linewidth=3.4,
            label=style["label"],
            zorder=3,
        )

    axis.set_title(title, fontsize=16, loc="center", pad=12)
    axis.set_xticks(x_values, [f"T = {value}" for value in temperatures])
    axis.set_ylabel("Score")
    axis.set_ylim(*limits)
    ticks = []
    current = limits[0]
    while current <= limits[1] + 1e-9:
        ticks.append(current)
        current += tick_step
    axis.set_yticks(ticks)
    axis.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:.0f}%"))
    axis.grid(axis="y", color="#D9E2EC", linewidth=1.0, zorder=0)
    axis.spines[["top", "right"]].set_visible(False)
    axis.spines[["left", "bottom"]].set_color("#CBD5E1")
    axis.tick_params(axis="x", labelsize=11)
    axis.set_xlabel("Distillation temperature", labelpad=10)
    axis.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.20),
        ncol=1,
        frameon=False,
        fontsize=10.5,
        handlelength=3.6,
        labelspacing=0.8,
    )
    axis.text(
        1,
        limits[1] - 0.03 * (limits[1] - limits[0]),
        "Primary temperature",
        ha="center",
        va="top",
        fontsize=9.5,
        color="#64748B",
    )

    figure.tight_layout(rect=(0.04, 0.20, 1.0, 0.98))
    output_png.parent.mkdir(parents=True, exist_ok=True)
    output_pdf.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_png, dpi=240, bbox_inches="tight")
    figure.savefig(output_pdf, bbox_inches="tight")
    plt.close(figure)


def main() -> None:
    args = parse_args()
    rows = pd.read_csv(args.input_csv)
    clean = rows.loc[
        (rows["architecture"] == STUDENT)
        & (rows["degradation"] == "clean")
        & (rows["severity"] == 0)
    ].copy()

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "axes.titleweight": "bold",
            "axes.labelcolor": "#334155",
            "xtick.color": "#475569",
            "ytick.color": "#475569",
        }
    )
    render_metric(
        clean,
        "accuracy_mean",
        "Clean FERPlus accuracy",
        (80.0, 84.0),
        1.0,
        args.accuracy_png,
        args.accuracy_pdf,
    )
    render_metric(
        clean,
        "macro_f1_mean",
        "Clean FERPlus macro F1",
        (60.0, 70.0),
        2.0,
        args.macro_f1_png,
        args.macro_f1_pdf,
    )


if __name__ == "__main__":
    main()
