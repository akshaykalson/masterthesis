"""Collect local-paper text and public DOI metadata for a reproducible audit."""
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import subprocess
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tmp/pdfs/iteration93_reference_evidence"
POPPLER = Path("C:/Program Files/MiKTeX/miktex/bin/x64/pdftotext.exe")
LOCAL = {
    "li2020deep": "Shan Li and Deng-",
    "bodapati2022fernet": "Jyotsana Bodapati-",
    "mao2025poster": "Jiawei Mao-",
    "mansourian2025survey": "Amir M Mansourian-",
    "maiden2025complex": "Angus Maiden-",
    "hendrycks2019benchmarking": "Dan Hendrycks 2019-",
    "shan2009facial": "Shan et al 2009-",
    "ma2018shufflenetv2": "Ma 2018-",
    "hinton2015distilling": "Hinton 2015-",
    "dhall2011static": "Dhall 2011-",
    "xue2021transfer": "Xue et al 2021-",
    "touvron2021training": "Touvron 2021-",
    "jin2025mamba": "Jin 2025-Mamba-",
    "gao2026fermam": "Gao 2026-",
    "win2025cekd": "CE-KD_Class-",
    "huang2023pidvit": "Huang 2023-",
    "zhang2024information": "Zhang 2024-",
    "dodge2016imagequality": "Dodge and Karam 2016-",
    "paul2022vision": "Paul and Chen 2022-",
    "bhojanapalli2021robustness": "Bhojanapalli 2021-",
    "bai2021transformers": "Yutong Bai 2021-",
    "gu2022patch": "Jindong Gu 2021-",
    "xu2025privacyfer": "Xu 2024-",
    "lee2024hard": "Lee 2024-",
    "vo2020pyramid": "Vo et al 2020-",
    "huang2022featuremap": "Huang 2022-",
    "cho2019efficacy": "Cho and Hariharan 2019-",
    "cugu2019microexpnet": "Cugu 2019-",
    "sarih2025certified": "Sarih 2025-",
    "kumar2025robustness": "Kumar 2025-",
    "baidya2021combining": "Baidya 2021-",
    "lo2024lowresolution": "Lo et al 2024-",
}


def braced(text, start):
    depth = 0
    for pos in range(start, len(text)):
        c = text[pos]
        if c == "{" and (pos == 0 or text[pos-1] != "\\"):
            depth += 1
        if c == "}" and (pos == 0 or text[pos-1] != "\\"):
            depth -= 1
            if depth == 0:
                return text[start+1:pos], pos+1
    raise ValueError("Unbalanced BibTeX field")


def bib_entries():
    text = (ROOT / "bib/example.bib").read_text(encoding="utf-8-sig")
    result = {}
    for match in re.finditer(r"(?m)^@(\w+)\s*\{\s*([^,]+),", text):
        body, end = braced(text, text.index("{", match.start()))
        fields = {"type": match[1]}
        for m in re.finditer(r"(?m)^\s*(\w+)\s*=\s*\{", body):
            fields[m[1].lower()] = braced(body, m.end()-1)[0]
        result[match[2].strip()] = fields
    return result


def collect(row):
    doi = row["fields"].get("doi")
    if doi:
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
        row["registry_url"] = url
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "ThesisReferenceAudit/1.0"})
            with urllib.request.urlopen(req, timeout=25) as response:
                record = json.load(response)["message"]
            row["doi_record"] = {key: record.get(key) for key in
                ("title", "author", "container-title", "volume", "issue", "page", "article-number",
                 "published", "published-print", "published-online", "type", "URL")}
        except Exception as exc:
            row["doi_error"] = str(exc)
    return row


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    database = bib_entries()
    keys = re.findall(r"\\bibitem\{([^}]+)\}", (ROOT / "main.bbl").read_text())
    papers = list((ROOT / "literature/papers").rglob("*.pdf"))
    rows = []
    for number, key in enumerate(keys, 1):
        row = {"number": number, "key": key, "fields": database[key]}
        prefix = LOCAL.get(key)
        matches = [p for p in papers if prefix and p.name.startswith(prefix)]
        if len(matches) == 1:
            paper = matches[0]
            textfile = OUT / (key + ".txt")
            subprocess.run([str(POPPLER), "-layout", str(paper), str(textfile)], check=True,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            row["local_pdf"] = str(paper)
            row["extracted_text"] = str(textfile)
        rows.append(row)
    rows = list(ThreadPoolExecutor(max_workers=5).map(collect, rows))
    (OUT / "metadata.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")
    for row in rows:
        record = row.get("doi_record", {})
        print(json.dumps({"n": row["number"], "key": row["key"],
                          "local": bool(row.get("local_pdf")),
                          "doi_title": record.get("title"), "venue": record.get("container-title"),
                          "date": record.get("published"), "volume": record.get("volume"),
                          "issue": record.get("issue"), "pages": record.get("page"),
                          "error": row.get("doi_error")}, ensure_ascii=False))
