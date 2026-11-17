"""Save read-only audit evidence and retry unavailable bibliographic records once."""
import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

from audit_citation_integrity import inspect

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'tmp/pdfs/iteration93_reference_evidence'


if __name__ == '__main__':
    inventory = inspect()
    (ROOT / 'reference_audit/2026-10-15/citation_inventory.json').write_text(
        json.dumps(inventory, ensure_ascii=False, indent=2), encoding='utf-8')
    records = json.loads((OUT / 'metadata.json').read_text(encoding='utf-8'))
    evidence = []
    for row in records:
        doi = row['fields'].get('doi')
        if row['number'] == 3:
            doi = '10.1016/j.patcog.2024.110951'
        if not doi or (row.get('doi_record') and row['number'] != 3):
            continue
        url = 'https://api.crossref.org/works/' + urllib.parse.quote(doi, safe='')
        entry = {'number': row['number'], 'key': row['key'], 'checked_doi': doi, 'url': url}
        try:
            request = urllib.request.Request(url, headers={'User-Agent': 'ThesisReferenceAudit/1.0'})
            with urllib.request.urlopen(request, timeout=12) as response:
                message = json.load(response)['message']
            entry['record'] = {k: message.get(k) for k in (
                'title', 'author', 'container-title', 'volume', 'issue', 'page',
                'article-number', 'published', 'published-print', 'published-online', 'URL')}
            print(json.dumps({k: v for k, v in entry.items() if k != 'record'} |
                             {'title': message.get('title'), 'venue': message.get('container-title'),
                              'volume': message.get('volume'), 'page': message.get('page'),
                              'date': message.get('published')}, ensure_ascii=False), flush=True)
        except Exception as exc:
            entry['error'] = str(exc)
            print(row['number'], str(exc), flush=True)
        evidence.append(entry)
        (OUT / 'additional_metadata.json').write_text(
            json.dumps(evidence, ensure_ascii=False, indent=2), encoding='utf-8')
        time.sleep(0.8)
