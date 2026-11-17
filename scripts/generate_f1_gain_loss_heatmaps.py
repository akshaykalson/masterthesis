"""Rebuild only the four class-F1 heatmaps using the saved Iteration 4 results.

ReportLab is used so this script does not depend on Matplotlib's native modules.
The source CSVs and all unrelated thesis figures are left unchanged.
"""

from pathlib import Path
import hashlib
import json
import zipfile

import numpy as np
import pandas as pd
import pypdfium2 as pdfium
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / "implementation/Iteration 4/University Results"
RESULTS = EXPERIMENT / "artifacts/results"
OUTPUT = ROOT / "figures/results"
AUDIT = ROOT / "tmp/pdfs/iteration48_f1"
SCRATCH = "baseline::shufflenet_v2_x0_5"
KD = "kd::shufflenet_v2_x0_5::vit_b16::a0.25::t4"
EMOTIONS = [
    "neutral", "happiness", "surprise", "sadness", "anger", "disgust", "fear", "contempt"
]
SPECS = [
    ("clean", [0], ["Clean"], "on clean FERPlus", "clean"),
    ("awgn", [5, 10, 15, 25], ["σ = 5", "σ = 10", "σ = 15", "σ = 25"],
     "under Gaussian noise", "awgn"),
    ("gaussian_blur", [.5, 1, 1.5, 2], ["σ = 0.5", "σ = 1.0", "σ = 1.5", "σ = 2.0"],
     "under Gaussian blur", "blur"),
    ("resolution", [36, 24, 16, 12], ["36 x 36", "24 x 24", "16 x 16", "12 x 12"],
     "under reduced resolution", "resolution"),
]
# The red-to-blue palette and sign convention match the existing heatmaps.
PALETTE = [HexColor(h) for h in [
    "#67001f", "#b2182b", "#d6604d", "#f4a582", "#fddbc7", "#f7f7f7",
    "#d1e5f0", "#92c5de", "#4393c3", "#2166ac", "#053061",
]]
INK = HexColor("#172033")


def colour(value):
    position = (float(value) + 25) / 50 * (len(PALETTE) - 1)
    index = min(int(position), len(PALETTE) - 2)
    fraction = position - index
    a, b = PALETTE[index], PALETTE[index + 1]
    return Color(*(x + fraction * (y - x) for x, y in zip(a.rgb(), b.rgb())))


def load_and_verify():
    names = ["classwise_family_mean_std.csv", "robustness_family_mean_std.csv",
             "classwise_metrics_by_training_run.csv", "classwise_metrics_per_corruption_seed.csv"]
    hashes = {}
    with zipfile.ZipFile(EXPERIMENT / "iteration4_results_checkpoints_and_predictions.zip") as archive:
        for name in names:
            source = (RESULTS / name).read_bytes()
            assert source == archive.read("iteration4/artifacts/results/" + name), name
            hashes[name] = hashlib.sha256(source).hexdigest()
    classes, metrics, runs, evaluations = [pd.read_csv(RESULTS / name) for name in names]
    classes, runs, evaluations = [
        data[data.family_id.isin([SCRATCH, KD])].copy() for data in [classes, runs, evaluations]
    ]
    assert set(runs.replicate_seed) == {42, 43, 44}
    keys = ["family_id", "degradation", "severity", "emotion"]
    denominator = 2 * evaluations.true_positive + evaluations.false_positive + evaluations.false_negative
    calculated = np.divide(2 * evaluations.true_positive, denominator,
                           out=np.zeros(len(denominator)), where=denominator != 0)
    np.testing.assert_allclose(calculated, evaluations.f1, atol=1e-12)
    by_run = evaluations.groupby(keys + ["replicate_seed"]).f1.mean().sort_index()
    saved_run = runs.set_index(keys + ["replicate_seed"]).f1.sort_index()
    pd.testing.assert_index_equal(by_run.index, saved_run.index)
    np.testing.assert_allclose(by_run, saved_run, atol=1e-12)
    family = saved_run.groupby(level=keys).mean().sort_index()
    saved_family = classes.set_index(keys).f1_mean.sort_index()
    pd.testing.assert_index_equal(family.index, saved_family.index)
    np.testing.assert_allclose(family, saved_family, atol=1e-12)
    assert classes.n_replicates.eq(3).all()
    return classes, metrics, {"source_sha256": hashes, "verified_class_evaluations": len(evaluations)}


def matrix_for(classes, metrics, degradation, levels):
    rows = []
    for severity in levels:
        selected = classes[classes.degradation.eq(degradation) & classes.severity.eq(severity)]
        by_class = selected.pivot(index="emotion", columns="family_id", values="f1_mean").reindex(EMOTIONS)
        deltas = 100 * (by_class[KD] - by_class[SCRATCH]).to_numpy()
        overall = metrics[metrics.degradation.eq(degradation) & metrics.severity.eq(severity)].set_index("family_id")
        accuracy = 100 * (overall.loc[KD, "accuracy_mean"] - overall.loc[SCRATCH, "accuracy_mean"])
        macro_f1 = 100 * (overall.loc[KD, "macro_f1_mean"] - overall.loc[SCRATCH, "macro_f1_mean"])
        np.testing.assert_allclose(deltas.mean(), macro_f1, atol=1e-12)
        rows.append([*deltas, accuracy, macro_f1])
    matrix = np.asarray(rows)
    assert np.isfinite(matrix).all() and np.max(np.abs(matrix)) <= 25
    return matrix


def draw_heatmap(matrix, row_labels, title, stem):
    width, height = 768, (221 if len(matrix) == 1 else 286)
    x, y, cell_width = 58, 88, 64
    plot_height = height - 126
    cell_height = plot_height / len(matrix)
    path = OUTPUT / f"{stem}_primary_gain_loss.pdf"
    chart = canvas.Canvas(str(path), pagesize=(width, height), pageCompression=1)
    chart.setTitle("Primary KD change from scratch " + title)
    chart.setAuthor("Thesis results")
    chart.setFillColor(INK)
    chart.setFont("ChartBold", 13)
    chart.drawCentredString(width / 2, height - 21, "Primary KD change from scratch " + title)
    for row_index, row in enumerate(matrix):
        bottom = y + plot_height - (row_index + 1) * cell_height
        chart.setFillColor(INK)
        chart.setFont("Chart", 11)
        chart.drawRightString(x - 8, bottom + cell_height / 2 - 4, row_labels[row_index])
        for column_index, value in enumerate(row):
            left = x + column_index * cell_width
            chart.setFillColor(colour(value))
            chart.setStrokeColor(HexColor("#ffffff"))
            chart.setLineWidth(.7)
            chart.rect(left, bottom, cell_width, cell_height, stroke=1, fill=1)
            chart.setFillColor(HexColor("#ffffff") if abs(value) >= 15 else INK)
            chart.setFont("ChartBold", 10.5)
            chart.drawCentredString(left + cell_width / 2, bottom + cell_height / 2 - 3.5, f"{value:+.1f}")
    chart.setStrokeColor(INK)
    chart.setLineWidth(1.2)
    chart.line(x + 8 * cell_width, y, x + 8 * cell_width, y + plot_height)
    chart.setLineWidth(.6)
    chart.line(x, y, x + 10 * cell_width, y)
    chart.line(x, y, x, y + plot_height)
    for i, label in enumerate([name.title() for name in EMOTIONS] + ["Accuracy", "Macro F1"]):
        chart.saveState()
        chart.translate(x + (i + .5) * cell_width, y - 10)
        chart.rotate(35)
        chart.setFillColor(INK)
        chart.setFont("Chart", 11)
        chart.drawRightString(0, 0, label)
        chart.restoreState()
    bar_x, bar_width = 714, 8
    for i in range(300):
        chart.setFillColor(colour(-25 + 50 * (i + .5) / 300))
        chart.rect(bar_x, y + i * plot_height / 300, bar_width, plot_height / 300 + .1, stroke=0, fill=1)
    chart.setStrokeColor(INK)
    chart.rect(bar_x, y, bar_width, plot_height, stroke=1, fill=0)
    for value in [-25, -15, 0, 15, 25]:
        tick_y = y + (value + 25) / 50 * plot_height
        chart.setFillColor(INK)
        chart.setFont("Chart", 9)
        chart.line(bar_x + bar_width, tick_y, bar_x + bar_width + 3, tick_y)
        chart.drawString(bar_x + bar_width + 5, tick_y - 3, str(value))
    chart.saveState()
    chart.translate(762, y + plot_height / 2)
    chart.rotate(90)
    chart.setFont("Chart", 9)
    chart.drawCentredString(0, 0, "Change from scratch (percentage points)")
    chart.restoreState()
    chart.setFillColor(HexColor("#4b5563"))
    chart.setFont("Chart", 9)
    chart.drawCentredString(width / 2, 12,
                           "Emotion columns: F1 change. Blue means KD is higher; red means KD is lower.")
    chart.showPage()
    chart.save()
    with pdfium.PdfDocument(str(path)) as pdf:
        pdf[0].render(scale=2.5).to_pil().save(path.with_suffix(".png"))


def main():
    pdfmetrics.registerFont(TTFont("Chart", "C:/Windows/Fonts/arial.ttf"))
    pdfmetrics.registerFont(TTFont("ChartBold", "C:/Windows/Fonts/arialbd.ttf"))
    classes, metrics, audit = load_and_verify()
    audit.update({"metric": "100 * (KD class F1 - scratch class F1)",
                  "averaging": "F1 per evaluation; average noise seeds within training run; average three matched runs",
                  "columns": EMOTIONS + ["accuracy", "macro_f1"], "figures": {}})
    for degradation, levels, labels, title, stem in SPECS:
        matrix = matrix_for(classes, metrics, degradation, levels)
        draw_heatmap(matrix, labels, title, stem)
        audit["figures"][stem] = {"degradation": degradation, "severities": levels, "delta_pp": matrix.tolist()}
        print(f"Updated {stem}: {len(matrix)} rows; class delta mean matches macro F1.")
    AUDIT.mkdir(parents=True, exist_ok=True)
    (AUDIT / "f1_heatmap_audit.json").write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
