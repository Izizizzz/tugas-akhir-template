#!/usr/bin/env python3
"""Acquire OA PDFs for entries in daftar_pustaka.bib that contain a DOI."""
import os
import re
import json
import time
import requests
from pathlib import Path

PAPERS_DIR = Path(__file__).resolve().parent
VERIF_DIR = PAPERS_DIR / "thesis_verification"
BIB_FILE = PAPERS_DIR.parent / "Dokumentasi" / "refs" / "daftar_pustaka.bib"
REPORT_FILE = VERIF_DIR / "acquisition_report.json"
UNPAYWALL_EMAIL = os.environ.get("UNPAYWALL_EMAIL", "")


def parse_bib(bib_path: Path):
    """Extract bib_key, doi from bib file - handles multiline entries."""
    if not bib_path.exists():
        return []
    content = bib_path.read_text(encoding="utf-8")
    entries = []
    pattern = r'@(\w+)\{([^,\s]+)\s*,'
    for match in re.finditer(pattern, content):
        entry_type, key = match.groups()
        start = match.end()
        end = content.find('@', start)
        if end == -1:
            end = len(content)
        entry_text = content[start:end]
        doi_match = re.search(r'doi\s*=\s*\{([^}]+)\}', entry_text, re.IGNORECASE)
        if doi_match:
            entries.append({"bib_key": key.strip(), "doi": doi_match.group(1).strip(), "entry_type": entry_type})
    return entries


def find_existing_pdf(doi: str):
    """Check if PDF already exists."""
    doi_sanitized = doi.replace("/", "_").replace(".", "_")
    for f in PAPERS_DIR.glob("*.pdf"):
        if doi_sanitized in f.name or doi[:20] in f.name:
            return f
    return None


def try_unpaywall(doi: str):
    if not UNPAYWALL_EMAIL:
        return None
    url = f"https://api.unpaywall.org/v2/{doi}?email={UNPAYWALL_EMAIL}"
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            best = data.get("best_oa_location") or data.get("latest_oa_location")
            if best:
                return best.get("url_for_pdf")
    except Exception:
        pass
    return None


def try_openalex(doi: str):
    url = f"https://api.openalex.org/works?filter=doi:{doi}"
    try:
        r = requests.get(url, timeout=10)
        if r.status_code == 200:
            data = r.json()
            if data.get("meta", {}).get("count", 0) > 0:
                oa = data["results"][0].get("open_access", {})
                if oa.get("oa_url"):
                    return oa["oa_url"]
    except Exception:
        pass
    return None


def download_pdf(url: str, dest_path: Path):
    try:
        r = requests.get(url, timeout=30)
        if r.status_code == 200 and (r.content[:4] == b"%PDF" or "pdf" in r.headers.get("Content-Type", "").lower()):
            dest_path.write_bytes(r.content)
            return True
    except Exception:
        pass
    return False


def main():
    VERIF_DIR.mkdir(exist_ok=True)
    entries = parse_bib(BIB_FILE)
    results = []

    for entry in entries:
        key = entry["bib_key"]
        doi = entry["doi"]
        result = {"bib_key": key, "doi": doi, "found": False, "source": None, "pdf_path": None, "was_paywalled": False}

        existing = find_existing_pdf(doi)
        if existing:
            result["found"] = True
            result["source"] = "existing"
            result["pdf_path"] = str(existing)
            results.append(result)
            continue

        for getter, name in [(try_unpaywall, "unpaywall"), (try_openalex, "openalex")]:
            url = getter(doi)
            if url:
                pdf_path = PAPERS_DIR / f"{doi.replace('/', '_')}.pdf"
                if download_pdf(url, pdf_path):
                    result["found"] = True
                    result["source"] = name
                    result["pdf_path"] = str(pdf_path)
                    result["was_paywalled"] = True
                    break
            time.sleep(0.3)

        results.append(result)

    REPORT_FILE.write_text(json.dumps(results, indent=2), encoding="utf-8")
    found = sum(1 for r in results if r["found"])
    new_oa = sum(1 for r in results if r.get("was_paywalled"))
    print(f"Found: {found}/{len(results)}, New OA: {new_oa}")
    return results


if __name__ == "__main__":
    main()
