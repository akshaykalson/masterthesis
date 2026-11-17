"""Add percentage signs to cell labels in the two reviewed confusion figures.

Read the original PDFs from an immutable backup directory. Preserve their
matrix images, numbers, colours, fonts, gridlines, and page sizes. Move each
number slightly left so its new percentage label remains centred in the cell.
"""

import argparse
import hashlib
import json
import re
from pathlib import Path

import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ContentStream, FloatObject, TextStringObject


NAMES = ["clean_primary_confusion", "awgn25_primary_confusion"]


def image_hashes(page):
    return sorted(
        hashlib.sha256(obj.get_object().get_data()).hexdigest()
        for obj in page["/Resources"]["/XObject"].values()
        if obj.get_object().get("/Subtype") == "/Image"
    )


def cell_labels(content, pattern):
    size = None
    labels = []
    for args, operator in content.operations:
        if operator == b"Tf":
            size = float(args[1])
        elif operator == b"TJ" and size is not None and abs(size - 7.8) < 1e-6:
            label = "".join(str(x) for x in args[0] if isinstance(x, str))
            if re.fullmatch(pattern, label):
                labels.append(label)
    return labels


def update_figure(source, output, name):
    reader = PdfReader(source / (name + ".pdf"))
    assert len(reader.pages) == 1
    page = reader.pages[0]
    before_images = image_hashes(page)
    before_box = list(page.mediabox)
    content = ContentStream(page.get_contents(), reader)
    before = cell_labels(content, r"\d+")
    assert len(before) == 192, (name, len(before))
    assert all(0 <= int(value) <= 100 for value in before)

    font = size = position_index = None
    count = 0
    for i, (args, operator) in enumerate(content.operations):
        if operator == b"BT":
            position_index = None
        elif operator == b"Tf":
            font, size = args[0], float(args[1])
        elif operator == b"Td":
            position_index = i
        elif operator == b"TJ" and size is not None and abs(size - 7.8) < 1e-6:
            label = "".join(str(x) for x in args[0] if isinstance(x, str))
            if not re.fullmatch(r"\d+", label):
                continue
            assert position_index is not None
            resource = page["/Resources"]["/Font"][font].get_object()
            assert "/percent" in resource["/CharProcs"]
            widths = resource["/Widths"].get_object()
            percent_width = float(widths[37 - int(resource["/FirstChar"])] ) * size / 1000
            position, move = content.operations[position_index]
            assert move == b"Td"
            position[0] = FloatObject(float(position[0]) - percent_width / 2)
            args[0].append(TextStringObject("%"))
            count += 1
    assert count == 192
    assert cell_labels(content, r"\d+%") == [label + "%" for label in before]

    target = output / (name + ".pdf")
    writer = PdfWriter()
    writer.add_page(page)
    writer.pages[0].replace_contents(content)
    if reader.metadata:
        writer.add_metadata({key: value for key, value in reader.metadata.items()
                             if isinstance(value, str)})
    with target.open("wb") as stream:
        writer.write(stream)

    final = PdfReader(target)
    final_page = final.pages[0]
    final_content = ContentStream(final_page.get_contents(), final)
    assert cell_labels(final_content, r"\d+%") == [label + "%" for label in before]
    assert image_hashes(final_page) == before_images
    assert list(final_page.mediabox) == before_box
    with pdfium.PdfDocument(str(target)) as document:
        document[0].render(scale=2.5).to_pil().save(target.with_suffix(".png"))
    return {"cell_labels_updated": count, "values_unchanged": True,
            "matrix_images_and_colours_unchanged": True,
            "figure_size_unchanged": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--audit", required=True, type=Path)
    args = parser.parse_args()
    assert args.source_dir.resolve() != args.output_dir.resolve()
    audit = {name: update_figure(args.source_dir, args.output_dir, name) for name in NAMES}
    args.audit.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit))


if __name__ == "__main__":
    main()
