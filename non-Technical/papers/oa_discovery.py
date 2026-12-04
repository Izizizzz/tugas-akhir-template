#!/usr/bin/env python3
"""
Open-Access Paper Discovery
Searches specifically for open-access papers from OA sources.
Set OPENALEX_KEY / SEMANTIC_SCHOLAR_KEY via environment variables if available.
"""

import os
import sys
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path
from datetime import datetime

from rich.console import Console
from rich.table import Table

PAPERS_DIR = Path(__file__).parent
OA_INDEX_FILE = PAPERS_DIR / "oa_paper_index.json"

OPENALEX_KEY = os.environ.get("OPENALEX_KEY", "")
SEMANTIC_SCHOLAR_KEY = os.environ.get("SEMANTIC_SCHOLAR_KEY", "")

console = Console()

# Replace with your research topic queries before running
OA_SEARCH_QUERIES = [
    "your research topic keyword 1",
    "your domain method keyword 2",
]


def search_openalex_oa(query: str, limit: int = 15) -> list[dict]:
    """Search OpenAlex for open-access papers only."""
    url = (
        f"https://api.openalex.org/works?"
        f"search={urllib.parse.quote(query)}&"
        f"filter=is_oa:true&"
        f"per_page={limit}&"
        f"select=title,authorships,publication_year,doi,open_access,cited_by_count,primary_location"
    )
    headers = {"Authorization": f"Bearer {OPENALEX_KEY}"} if OPENALEX_KEY else {}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            results = []
            for r in data.get("results", []):
                doi_raw = r.get("doi", "") or ""
                doi = doi_raw.replace("https://doi.org/", "") if doi_raw else ""
                oa = r.get("open_access", {})
                oa_url = oa.get("oa_url", "")
                authors_list = [a.get("author", {}).get("display_name", "") for a in r.get("authorships", [])[:6]]
                loc = r.get("primary_location", {}) or {}
                source = loc.get("source", {}) or {}
                publisher = source.get("host_organization_name", "")

                if oa_url:
                    results.append({
                        "title": r.get("title", ""),
                        "authors": ", ".join(authors_list),
                        "year": r.get("publication_year"),
                        "doi": doi,
                        "oa_url": oa_url,
                        "publisher": publisher,
                        "citation_count": r.get("cited_by_count", 0),
                    })
            return results
    except Exception as e:
        console.print(f"  [yellow]OpenAlex error: {e}[/yellow]")
        return []


def search_semantic_scholar_oa(query: str, limit: int = 10) -> list[dict]:
    """Search Semantic Scholar for papers with OA PDFs."""
    url = (
        f"https://api.semanticscholar.org/graph/v1/paper/search?"
        f"query={urllib.parse.quote(query)}&limit={limit}&"
        f"fields=title,authors,year,externalIds,openAccessPdf,citationCount"
    )
    headers = {"x-api-key": SEMANTIC_SCHOLAR_KEY} if SEMANTIC_SCHOLAR_KEY else {}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            results = []
            for p in data.get("data", []):
                doi = p.get("externalIds", {}).get("DOI", "")
                oa = p.get("openAccessPdf") or {}
                oa_url = oa.get("url", "")
                if oa_url:
                    results.append({
                        "title": p.get("title", ""),
                        "authors": ", ".join(a.get("name", "") for a in p.get("authors", [])[:6]),
                        "year": p.get("year"),
                        "doi": doi,
                        "oa_url": oa_url,
                        "publisher": "",
                        "citation_count": p.get("citationCount", 0),
                    })
            return results
    except Exception as e:
        console.print(f"  [yellow]S2 error: {e}[/yellow]")
        return []


def deduplicate(papers: list[dict]) -> list[dict]:
    """Deduplicate by normalized title."""
    import re
    seen = {}
    for p in papers:
        key = re.sub(r'[^\w\s]', '', p["title"].lower().strip())
        key = re.sub(r'\s+', ' ', key)
        if key in seen:
            existing = seen[key]
            if p.get("oa_url") and not existing.get("oa_url"):
                existing["oa_url"] = p["oa_url"]
            if p.get("doi") and not existing.get("doi"):
                existing["doi"] = p["doi"]
            if p.get("citation_count", 0) > existing.get("citation_count", 0):
                existing["citation_count"] = p["citation_count"]
        else:
            seen[key] = p
    return list(seen.values())


def download_pdf(url: str, filepath: Path) -> bool:
    """Download a PDF with multiple user-agent fallbacks."""
    if filepath.exists() and filepath.stat().st_size > 10000:
        return True

    agents = [
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:121.0) Gecko/20100101 Firefox/121.0",
        "research-paper-downloader/1.0",
    ]
    for agent in agents:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": agent})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = resp.read()
                if len(data) < 5000:
                    continue
                if data[:4] == b'%PDF' or b'%PDF' in data[:100]:
                    with open(filepath, "wb") as f:
                        f.write(data)
                    return True
                if b'<!DOCTYPE' in data[:200] or b'<html' in data[:200]:
                    continue
                ct = resp.headers.get("Content-Type", "")
                if "pdf" in ct.lower():
                    with open(filepath, "wb") as f:
                        f.write(data)
                    return True
        except Exception:
            continue
    return False


def safe_filename(title: str) -> str:
    """Generate safe filename."""
    import re
    safe = re.sub(r'[^\w\s-]', '', title[:60])
    safe = re.sub(r'\s+', '_', safe).strip('_')
    return f"{safe}.pdf"


def run_oa_pipeline():
    """Full OA-only pipeline."""
    all_papers = []
    console.rule("[bold green]Step 1: Searching for Open-Access Papers")

    for query in OA_SEARCH_QUERIES:
        console.print(f"\n[cyan]{query}[/cyan]")
        results = search_openalex_oa(query, limit=12)
        all_papers.extend(results)
        console.print(f"  OpenAlex OA: {len(results)}")
        time.sleep(0.3)

        results = search_semantic_scholar_oa(query, limit=8)
        all_papers.extend(results)
        console.print(f"  Semantic Scholar OA: {len(results)}")
        time.sleep(0.5)

    console.print(f"\n[bold]Raw OA results: {len(all_papers)}[/bold]")
    console.rule("[bold green]Step 2: Deduplicating")
    unique = deduplicate(all_papers)
    console.print(f"Unique OA papers: {len(unique)}")

    oa_papers = [p for p in unique if p.get("oa_url")]
    console.print(f"Papers with confirmed OA URL: {len(oa_papers)}")

    console.rule("[bold green]Step 3: Downloading OA PDFs")
    downloaded = 0
    failed = 0
    skipped = 0

    for p in oa_papers:
        filename = safe_filename(p["title"])
        filepath = PAPERS_DIR / filename

        if filepath.exists():
            skipped += 1
            continue

        console.print(f"  [cyan]{p['title'][:70]}...[/cyan]")
        if download_pdf(p["oa_url"], filepath):
            p["local_pdf"] = filename
            downloaded += 1
            console.print(f"    [green]OK: {filename}[/green]")
        else:
            failed += 1
            console.print("    [yellow]Failed[/yellow]")
        time.sleep(0.5)

    console.rule("[bold green]Step 4: Saving Index")
    index = {
        "generated": datetime.now().isoformat(),
        "total": len(oa_papers),
        "downloaded": downloaded,
        "failed": failed,
        "skipped": skipped,
        "papers": oa_papers,
    }
    with open(OA_INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    console.rule("[bold green]Complete")
    table = Table(title="OA Paper Discovery Results")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    table.add_row("Unique OA papers found", str(len(oa_papers)))
    table.add_row("Downloaded", str(downloaded))
    table.add_row("Already existed", str(skipped))
    table.add_row("Failed (403/404)", str(failed))
    table.add_row("Index", str(OA_INDEX_FILE))
    console.print(table)


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "list":
        if OA_INDEX_FILE.exists():
            with open(OA_INDEX_FILE, encoding="utf-8") as f:
                idx = json.load(f)
            console.print(f"Index: {idx['total']} papers, {idx['downloaded']} downloaded")
            for p in idx["papers"][:20]:
                has = "[green]Y[/green]" if p.get("local_pdf") else "[red]N[/red]"
                console.print(f"  {has} {p['title'][:70]}")
        else:
            console.print("No index found. Run without args first.")
    else:
        run_oa_pipeline()
