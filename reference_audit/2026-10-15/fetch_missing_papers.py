"""Cache publicly available primary-source PDFs needed for citation checking."""
from pathlib import Path
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "tmp/pdfs/iteration93_reference_evidence"
PDFTOTEXT = "C:/Program Files/MiKTeX/miktex/bin/x64/pdftotext.exe"
SOURCES = {
    "goodfellow2013challenges": "https://arxiv.org/pdf/1307.0414",
    "barsoum2016training": "https://arxiv.org/pdf/1608.01041",
    "dosovitskiy2021image": "https://arxiv.org/pdf/2010.11929",
    "dalal2005histograms": "https://www.cs.princeton.edu/courses/archive/fall13/cos429/papers/Dalal05.pdf",
    "vaswani2017attention": "https://arxiv.org/pdf/1706.03762",
    "bucilua2006model": "https://www.cs.cornell.edu/~caruana/compression.kdd06.pdf",
    "krizhevsky2012imagenet": "https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf",
    "simonyan2015very": "https://arxiv.org/pdf/1409.1556",
    "zheng2023poster": "https://openaccess.thecvf.com/content/ICCV2023W/AMFG/papers/Zheng_POSTER_A_Pyramid_Cross-Fusion_Transformer_Network_for_Facial_Expression_Recognition_ICCVW_2023_paper.pdf",
    "georgescu2021teacherstudent": "https://arxiv.org/pdf/2008.01003",
    "russakovsky2015imagenet": "https://arxiv.org/pdf/1409.0575",
    "loshchilov2019adamw": "https://arxiv.org/pdf/1711.05101",
    "selvaraju2017gradcam": "https://arxiv.org/pdf/1610.02391",
    "bhojanapalli2021robustness_supp": "https://openaccess.thecvf.com/content/ICCV2021/supplemental/Bhojanapalli_Understanding_Robustness_of_ICCV_2021_supplemental.pdf",
    "zeiler2014visualizing": "https://arxiv.org/pdf/1311.2901",
}

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for key, url in SOURCES.items():
        pdf = OUT / (key + ".pdf")
        try:
            if not pdf.exists():
                req = urllib.request.Request(url, headers={"User-Agent": "ThesisReferenceAudit/1.0"})
                with urllib.request.urlopen(req, timeout=20) as response:
                    data = response.read()
                if not data.startswith(b"%PDF"):
                    raise ValueError("Response is not a PDF")
                pdf.write_bytes(data)
            subprocess.run([PDFTOTEXT, "-layout", str(pdf), str(OUT / (key + ".txt"))],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("OK", key, url, flush=True)
        except Exception as exc:
            print("UNAVAILABLE", key, str(exc), flush=True)
