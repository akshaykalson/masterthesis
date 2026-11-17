"""Move only the misplaced gridlines in the four existing confusion figures.

Uses the pre-edit PDFs as immutable inputs. Matrix images, text, fonts, colours,
and layouts are preserved. This avoids regenerating data or other figures.
"""

from collections import Counter
from copy import deepcopy
import hashlib
import json
import math
from pathlib import Path

import pdfplumber
import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ContentStream, FloatObject


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "writeup_backups/iteration49_figures_before"
OUTPUT = ROOT / "figures/results"
NAMES = ["clean_primary_confusion", "awgn25_primary_confusion",
         "blur2_primary_confusion", "resolution12_primary_confusion"]


def image_hashes(page):
    return sorted(hashlib.sha256(ref.get_object().get_data()).hexdigest()
                  for ref in page["/Resources"]["/XObject"].values()
                  if ref.get_object().get("/Subtype") == "/Image")


def fix_figure(name):
    source = SOURCE / (name + ".pdf")
    target = OUTPUT / (name + ".pdf")
    reader = PdfReader(source)
    page = reader.pages[0]
    original_text = page.extract_text()
    original_images = image_hashes(page)
    content = ContentStream(page.get_contents(), reader)
    operations = content.operations
    state = {"grey": None, "width": 1, "clip": None}
    stack = []
    rectangle = None
    move_index = line_index = None
    adjusted = removed = 0
    panels = Counter()
    for i, (args, operator) in enumerate(operations):
        if operator == b"q":
            stack.append(deepcopy(state))
        elif operator == b"Q":
            state = stack.pop()
        elif operator == b"G":
            state["grey"] = float(args[0])
        elif operator in (b"RG", b"K"):
            state["grey"] = None
        elif operator == b"w":
            state["width"] = float(args[0])
        elif operator == b"re":
            rectangle = tuple(float(a) for a in args)
        elif operator == b"W":
            state["clip"] = rectangle
        elif operator == b"m":
            move_index, line_index = i, None
        elif operator == b"l":
            line_index = i
        elif operator == b"S":
            clip = state["clip"]
            if (state["grey"] is None or abs(state["grey"] - .6901960784) > 1e-7
                    or abs(state["width"] - .7) > 1e-7 or clip is None
                    or abs(clip[2] - clip[3]) > 1e-5 or clip[2] < 200):
                continue
            assert move_index == i - 2 and line_index == i - 1
            start = [float(a) for a in operations[move_index][0]]
            end = [float(a) for a in operations[line_index][0]]
            if abs(start[0] - end[0]) < 1e-7:
                axis = 0
                assert abs(abs(end[1] - start[1]) - clip[3]) < 1e-5
            else:
                axis = 1
                assert abs(start[1] - end[1]) < 1e-7
                assert abs(abs(end[0] - start[0]) - clip[2]) < 1e-5
            cell = clip[axis + 2] / 8
            centre_index = (start[axis] - clip[axis]) / cell - .5
            index = round(centre_index)
            assert abs(centre_index - index) < 1e-6 and 0 <= index <= 7
            panels[clip] += 1
            if index == 7:
                # Do not add an extra boundary outside the seven internal edges.
                operations[i] = ([], b"n")
                removed += 1
            else:
                start[axis] += cell / 2
                end[axis] += cell / 2
                operations[move_index] = ([FloatObject(a) for a in start], b"m")
                operations[line_index] = ([FloatObject(a) for a in end], b"l")
                adjusted += 1
    assert adjusted == 42 and removed == 6, (adjusted, removed)
    assert len(panels) == 3 and set(panels.values()) == {16}
    content.operations = operations
    writer = PdfWriter()
    writer.add_page(page)
    writer.pages[0].replace_contents(content)
    if reader.metadata:
        writer.add_metadata({key: value for key, value in reader.metadata.items()
                             if isinstance(value, str)})
    with target.open("wb") as output:
        writer.write(output)
    final = PdfReader(target).pages[0]
    assert final.extract_text() == original_text
    assert image_hashes(final) == original_images
    with pdfplumber.open(source) as before, pdfplumber.open(target) as after:
        def characters(pdf):
            return [(c["text"], c["x0"], c["top"], c["fontname"], c["size"])
                    for c in pdf.pages[0].chars]
        original_chars, final_chars = characters(before), characters(after)
        assert len(original_chars) == len(final_chars)
        for original, final_char in zip(original_chars, final_chars):
            assert original[0] == final_char[0] and original[3] == final_char[3]
            # PDF stream serialization rounds coordinates at sub-micropoint scale.
            assert all(math.isclose(original[k], final_char[k], rel_tol=0, abs_tol=1e-5)
                       for k in (1, 2, 4))
        grid_count = 0
        for line in after.pages[0].lines:
            grey = line.get("stroking_color")
            if not isinstance(grey, (float, int)) or abs(grey - .6901960784) > 1e-7:
                continue
            if max(line["width"], line["height"]) < 200:
                continue  # Preserve the colourbar grid.
            grid_count += 1
            for left, bottom, width, height in panels:
                if (left - 1e-5 <= line["x0"] <= left + width + 1e-5
                        and bottom - 1e-5 <= line["y0"] <= bottom + height + 1e-5):
                    coordinate = ((line["x0"] - left) / (width / 8) if line["width"] < 1e-6
                                  else (line["y0"] - bottom) / (height / 8))
                    assert abs(coordinate - round(coordinate)) < 1e-6
                    assert 1 <= round(coordinate) <= 7
                    break
            else:
                raise AssertionError("Gridline is not inside a matrix.")
        assert grid_count == 42
    with pdfium.PdfDocument(str(target)) as pdf:
        pdf[0].render(scale=2.5).to_pil().save(target.with_suffix(".png"))
    return {"moved_to_cell_boundaries": adjusted, "removed_outer_gridlines": removed,
            "matrix_images_unchanged": True, "all_text_and_positions_unchanged": True}


if __name__ == "__main__":
    audit = {name: fix_figure(name) for name in NAMES}
    audit_path = ROOT / "tmp/pdfs/iteration49_comments/confusion_grid_audit.json"
    audit_path.write_text(json.dumps(audit, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(audit, indent=2))
