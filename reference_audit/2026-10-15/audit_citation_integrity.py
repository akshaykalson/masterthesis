"""Read-only thesis citation inventory and compiled-PDF link checks.

This checks citation plumbing, not whether a source supports a scientific claim.
The accompanying reference_audit.md records the separate semantic assessment.
"""
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]


def uncomment(text):
    return re.sub(r"(?m)(?<!\\)%[^\n]*", "", text)


def inspect():
    bbl = (ROOT / "main.bbl").read_text(encoding="utf-8-sig")
    keys = re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", bbl)
    key_number = {key: n for n, key in enumerate(keys, 1)}
    database = (ROOT / "bib/example.bib").read_text(encoding="utf-8-sig")
    database_keys = re.findall(r"(?m)^@\w+\s*\{\s*([^,]+),", database)
    main = uncomment((ROOT / "main.tex").read_text(encoding="utf-8-sig"))
    files = [ROOT / (stem + ".tex") for stem in
             re.findall(r"\\include\{([^}]+)\}", main)]
    occurrences = defaultdict(list)
    nocites = defaultdict(list)
    unknown = []
    command_count = 0
    for path in files:
        if not path.is_file():
            continue
        text = uncomment(path.read_text(encoding="utf-8-sig"))
        for match in re.finditer(r"\\(cite[a-zA-Z]*|nocite)\*?(?:\[[^\]]*\])*\{([^}]+)\}", text):
            command = match[1]
            command_count += command != "nocite"
            paragraph_start = text.rfind("\n\n", 0, match.start())
            paragraph_end = text.find("\n\n", match.end())
            paragraph = text[max(0, paragraph_start + 2):
                             len(text) if paragraph_end < 0 else paragraph_end].strip()
            record = {
                "file": path.relative_to(ROOT).as_posix(),
                "line": text[:match.start()].count("\n") + 1,
                "command": command,
                "paragraph": paragraph,
            }
            for key in map(str.strip, match[2].split(",")):
                (nocites if command == "nocite" else occurrences)[key].append(record)
                if key not in key_number:
                    unknown.append({"key": key, **record})

    reader = PdfReader(ROOT / "main.pdf")
    destinations = reader.named_destinations
    pdf_links = defaultdict(list)
    issues = []
    bibliography_pages = {}
    for key in keys:
        name = "cite." + key
        if name not in destinations:
            issues.append("No PDF bibliography destination for " + key)
            continue
        idx = reader.get_destination_page_number(destinations[name])
        bibliography_pages[key] = reader.page_labels[idx]
        if not re.search(r"\[\s*" + str(key_number[key]) + r"\s*\]", reader.pages[idx].extract_text() or ""):
            issues.append("Bibliography number not found on target page for " + key)
    for idx, page in enumerate(reader.pages):
        for ref in page.get("/Annots", []):
            annotation = ref.get_object()
            action = annotation.get("/A")
            action = action.get_object() if action else {}
            target = annotation.get("/Dest") or action.get("/D")
            if not isinstance(target, str) or not target.startswith("cite."):
                continue
            key = target[5:]
            pdf_links[key].append({"pdf_page": idx + 1,
                                   "report_page": reader.page_labels[idx]})
            if key not in key_number or target not in destinations:
                issues.append(f"Unknown or broken PDF citation target: {target}")
    for key in occurrences:
        if not pdf_links.get(key):
            issues.append("Source citation has no PDF link: " + key)
    issues.extend("Undefined citation key: " + row["key"] for row in unknown)
    duplicates = [key for key, count in Counter(database_keys).items() if count > 1]
    issues.extend("Duplicate bibliography database key: " + key for key in duplicates)
    inventory = [{"number": key_number[key], "key": key,
                  "bibliography_report_page": bibliography_pages.get(key),
                  "source_citations": occurrences.get(key, []),
                  "nocite_inclusions": nocites.get(key, []),
                  "pdf_links": pdf_links.get(key, [])} for key in keys]
    return {"pdf_sha256": hashlib.sha256((ROOT / "main.pdf").read_bytes()).hexdigest(),
            "compiled_entries": len(keys),
            "database_entries": len(database_keys),
            "source_citation_commands": command_count,
            "expanded_source_citation_uses": sum(map(len, occurrences.values())),
            "unique_visibly_cited_sources": len(occurrences),
            "pdf_citation_links": sum(map(len, pdf_links.values())),
            "bibliography_only_keys": [key for key in keys if key not in occurrences],
            "unused_database_entries": [key for key in database_keys if key not in key_number],
            "issues": issues, "inventory": inventory}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    result = inspect()
    print(json.dumps(result if args.details else {k: v for k, v in result.items()
                                                 if k != "inventory"}, indent=2))
    if not args.details:
        for row in result["inventory"]:
            locations = ", ".join(f"{x['file'].split('/')[-1]}:{x['line']}"
                                  for x in row["source_citations"])
            print(f"[{row['number']:02d}] {row['key']}: {locations or 'bibliography only (nocite)'}")
    raise SystemExit(bool(result["issues"]))
