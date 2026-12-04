#!/usr/bin/env python3
"""
Paper Discovery Pipeline
Searches academic APIs -> deduplicates -> builds index -> downloads OA PDFs.
Set API keys and UNPAYWALL_EMAIL via environment variables (see .env.example).
"""

import os
import sys
import json
import time
import urllib.request
import urllib.parse
from pathlib import Path
from datetime import datetime
from typing import Optional

from rich.console import Console
from rich.table import Table
from rich.panel import Panel

# ─── Configuration ───────────────────────────────────────────────
PAPERS_DIR = Path(__file__).parent
INDEX_FILE = PAPERS_DIR / "paper_index.json"
PDF_DIR = PAPERS_DIR

SEMANTIC_SCHOLAR_KEY = os.environ.get("SEMANTIC_SCHOLAR_KEY", "")
OPENALEX_KEY = os.environ.get("OPENALEX_KEY", "")
PUBMED_KEY = os.environ.get("PUBMED_KEY", "")
CORE_KEY = os.environ.get("CORE_KEY", "")
UNPAYWALL_EMAIL = os.environ.get("UNPAYWALL_EMAIL", "")

# Replace with your research topic queries before running
SEARCH_QUERIES = [
    "your research topic keyword 1",
    "your domain method keyword 2",
]

console = Console()


# ─── API Search Functions ────────────────────────────────────────

def search_semantic_scholar(query: str, limit: int = 10) -> list[dict]:
    """Search Semantic Scholar API."""
    url = (
        f"https://api.semanticscholar.org/graph/v1/paper/search?"
        f"query={urllib.parse.quote(query)}&limit={limit}&"
        f"fields=title,authors,year,abstract,externalIds,openAccessPdf,citationCount"
    )
    headers = {"x-api-key": SEMANTIC_SCHOLAR_KEY} if SEMANTIC_SCHOLAR_KEY else {}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            results = []
            for p in data.get("data", []):
                doi = p.get("externalIds", {}).get("DOI", "")
                oa_url = p.get("openAccessPdf", {}).get("url", "") if p.get("openAccessPdf") else ""
                results.append({
                    "title": p.get("title", ""),
                    "authors": ", ".join(a.get("name", "") for a in p.get("authors", [])[:5]),
                    "year": p.get("year"),
                    "doi": doi,
                    "source": "semantic_scholar",
                    "abstract": (p.get("abstract") or "")[:500],
                    "oa_url": oa_url,
                    "citation_count": p.get("citationCount", 0),
                })
            return results
    except Exception as e:
        console.print(f"  [yellow]S2 error: {e}[/yellow]")
        return []


def search_openalex(query: str, limit: int = 10) -> list[dict]:
    """Search OpenAlex API."""
    url = (
        f"https://api.openalex.org/works?search={urllib.parse.quote(query)}&"
        f"per_page={limit}&select=title,authorships,publication_year,doi,open_access,cited_by_count"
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
                authors_list = [a.get("author", {}).get("display_name", "") for a in r.get("authorships", [])[:5]]
                results.append({
                    "title": r.get("title", ""),
                    "authors": ", ".join(authors_list),
                    "year": r.get("publication_year"),
                    "doi": doi,
                    "source": "openalex",
                    "abstract": "",
                    "oa_url": oa.get("oa_url", "") if oa.get("is_oa") else "",
                    "citation_count": r.get("cited_by_count", 0),
                })
            return results
    except Exception as e:
        console.print(f"  [yellow]OpenAlex error: {e}[/yellow]")
        return []


def search_pubmed(query: str, limit: int = 10) -> list[dict]:
    """Search PubMed API."""
    try:
        key_param = f"&api_key={urllib.parse.quote(PUBMED_KEY)}" if PUBMED_KEY else ""
        search_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={urllib.parse.quote(query)}&retmode=json&retmax={limit}{key_param}"
        with urllib.request.urlopen(search_url, timeout=15) as resp:
            search_data = json.loads(resp.read())
            ids = search_data.get("esearchresult", {}).get("idlist", [])

        if not ids:
            return []

        ids_str = ",".join(ids)
        fetch_url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={ids_str}&retmode=json{key_param}"
        with urllib.request.urlopen(fetch_url, timeout=15) as resp:
            fetch_data = json.loads(resp.read())

        results = []
        for uid in ids:
            doc = fetch_data.get("result", {}).get(uid, {})
            if not doc or "title" not in doc:
                continue
            authors_list = [a.get("name", "") for a in doc.get("authors", [])[:5]]
            doi = ""
            for aid in doc.get("articleids", []):
                if aid.get("idtype") == "doi":
                    doi = aid.get("value", "")
                    break
            results.append({
                "title": doc.get("title", ""),
                "authors": ", ".join(authors_list),
                "year": int(doc.get("pubdate", "0000")[:4]) if doc.get("pubdate") else None,
                "doi": doi,
                "source": "pubmed",
                "abstract": "",
                "oa_url": "",
                "citation_count": 0,
            })
        return results
    except Exception as e:
        console.print(f"  [yellow]PubMed error: {e}[/yellow]")
        return []


def search_core(query: str, limit: int = 10) -> list[dict]:
    """Search CORE API (requires CORE_KEY env var)."""
    if not CORE_KEY:
        return []
    url = f"https://api.core.ac.uk/v3/search/works?q={urllib.parse.quote(query)}&limit={limit}"
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {CORE_KEY}"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            results = []
            for p in data.get("results", []):
                authors_list = [a.get("name", "") for a in p.get("authors", [])[:5]]
                results.append({
                    "title": p.get("title", ""),
                    "authors": ", ".join(authors_list),
                    "year": None,
                    "doi": p.get("doi", "") or "",
                    "source": "core",
                    "abstract": (p.get("abstract") or "")[:500],
                    "oa_url": p.get("downloadUrl", "") or "",
                    "citation_count": p.get("citationCount", 0),
                })
            return results
    except Exception as e:
        console.print(f"  [yellow]CORE error: {e}[/yellow]")
        return []


def check_unpaywall(doi: str) -> Optional[str]:
    """Check Unpaywall for open-access PDF URL (requires UNPAYWALL_EMAIL env var)."""
    if not doi or not UNPAYWALL_EMAIL:
        return None
    url = f"https://api.unpaywall.org/v2/{doi}?email={urllib.parse.quote(UNPAYWALL_EMAIL)}"
    try:
        with urllib.request.urlopen(url, timeout=10) as resp:
            data = json.loads(resp.read())
            if data.get("is_oa") and data.get("best_oa_location"):
                return data["best_oa_location"].get("url_for_pdf") or data["best_oa_location"].get("url")
    except Exception:
        pass
    return None


# ─── Deduplication ───────────────────────────────────────────────

def normalize_title(title: str) -> str:
    """Normalize title for deduplication."""
    import re
    t = title.lower().strip()
    t = re.sub(r'[^\w\s]', '', t)
    t = re.sub(r'\s+', ' ', t)
    return t


def deduplicate_papers(papers: list[dict]) -> list[dict]:
    """Deduplicate papers by normalized title."""
    seen = {}
    for p in papers:
        key = normalize_title(p["title"])
        if key in seen:
            existing = seen[key]
            if p.get("doi") and not existing.get("doi"):
                existing["doi"] = p["doi"]
            if p.get("oa_url") and not existing.get("oa_url"):
                existing["oa_url"] = p["oa_url"]
            if p.get("abstract") and len(p["abstract"]) > len(existing.get("abstract", "")):
                existing["abstract"] = p["abstract"]
            if p.get("citation_count", 0) > existing.get("citation_count", 0):
                existing["citation_count"] = p["citation_count"]
            if p["source"] not in existing.get("sources", []):
                existing.setdefault("sources", [existing["source"]]).append(p["source"])
        else:
            p["sources"] = [p["source"]]
            seen[key] = p
    return list(seen.values())


# ─── PDF Download ────────────────────────────────────────────────

def download_pdf(url: str, filename: str) -> bool:
    """Download a PDF file."""
    filepath = PDF_DIR / filename
    if filepath.exists():
        return True
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research-paper-downloader)"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            content_type = resp.headers.get("Content-Type", "")
            data = resp.read()
            if "pdf" not in content_type.lower() and not url.endswith(".pdf") and data[:4] != b'%PDF':
                return False
            if len(data) < 10000:
                return False
            with open(filepath, "wb") as f:
                f.write(data)
            return True
    except Exception as e:
        console.print(f"  [yellow]Download error: {e}[/yellow]")
        return False


def filename_from_title(title: str) -> str:
    """Generate safe filename from paper title."""
    import re
    safe = re.sub(r'[^\w\s-]', '', title[:60])
    safe = re.sub(r'\s+', '_', safe).strip('_')
    return f"{safe}.pdf"


# ─── Main Pipeline ───────────────────────────────────────────────

def run_search(max_per_api: int = 10) -> list[dict]:
    """Run search across all APIs."""
    all_papers = []

    for query in SEARCH_QUERIES:
        console.print(f"\n[cyan]Searching: {query}[/cyan]")
        for api_name, search_fn in [
            ("Semantic Scholar", search_semantic_scholar),
            ("OpenAlex", search_openalex),
            ("PubMed", search_pubmed),
            ("CORE", search_core),
        ]:
            results = search_fn(query, limit=max_per_api)
            all_papers.extend(results)
            console.print(f"  {api_name}: {len(results)} results")
            time.sleep(0.3)

    console.print(f"\n[bold]Total raw results: {len(all_papers)}[/bold]")
    return all_papers


def run_pipeline():
    """Full pipeline: search -> deduplicate -> index -> download."""
    console.rule("[bold green]Step 1: Searching all APIs")
    all_papers = run_search(max_per_api=8)

    console.rule("[bold green]Step 2: Deduplicating")
    unique_papers = deduplicate_papers(all_papers)
    console.print(f"Unique papers after dedup: {len(unique_papers)}")

    console.rule("[bold green]Step 3: Checking Unpaywall for OA versions")
    if not UNPAYWALL_EMAIL:
        console.print("  [yellow]UNPAYWALL_EMAIL not set; skipping Unpaywall lookup.[/yellow]")
    with_progress = 0
    for p in unique_papers:
        if p.get("doi") and not p.get("oa_url"):
            oa_url = check_unpaywall(p["doi"])
            if oa_url:
                p["oa_url"] = oa_url
                with_progress += 1
            time.sleep(0.2)
    console.print(f"Found {with_progress} additional OA versions via Unpaywall")

    console.rule("[bold green]Step 4: Building index")
    index = {
        "generated": datetime.now().isoformat(),
        "total_papers": len(unique_papers),
        "papers": unique_papers,
    }
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)
    console.print(f"Index saved to {INDEX_FILE}")

    console.rule("[bold green]Step 5: Downloading open-access PDFs")
    downloaded = 0
    skipped = 0
    for p in unique_papers:
        oa_url = p.get("oa_url", "")
        if not oa_url:
            skipped += 1
            continue

        existing_pdfs = list(PDF_DIR.glob("*.pdf"))
        title_norm = normalize_title(p["title"])
        already_exists = any(
            normalize_title(pdf.stem.replace("_", " ")) == title_norm
            for pdf in existing_pdfs
        )
        if already_exists:
            skipped += 1
            continue

        filename = filename_from_title(p["title"])
        console.print(f"  Downloading: {p['title'][:60]}...")
        if download_pdf(oa_url, filename):
            p["local_pdf"] = filename
            downloaded += 1
            console.print(f"    [green]Saved: {filename}[/green]")
        else:
            console.print("    [yellow]Failed to download[/yellow]")
        time.sleep(0.5)

    console.print(f"\n[bold]Downloaded: {downloaded}, Skipped: {skipped}[/bold]")

    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, indent=2, ensure_ascii=False)

    console.rule("[bold green]Pipeline Complete")
    table = Table(title="Paper Discovery Results")
    table.add_column("Metric", style="cyan")
    table.add_column("Value", style="green")
    table.add_row("Total unique papers", str(len(unique_papers)))
    table.add_row("With DOI", str(sum(1 for p in unique_papers if p.get("doi"))))
    table.add_row("Open access", str(sum(1 for p in unique_papers if p.get("oa_url"))))
    table.add_row("Downloaded", str(downloaded))
    table.add_row("Already existed", str(skipped))
    table.add_row("Index file", str(INDEX_FILE))
    console.print(table)
    return unique_papers


def list_index():
    """Display the current index."""
    if not INDEX_FILE.exists():
        console.print("[red]No index found. Run 'search' first.[/red]")
        return

    with open(INDEX_FILE, encoding="utf-8") as f:
        index = json.load(f)

    console.print(Panel(
        f"[bold]Generated: {index['generated']}[/bold]\n"
        f"Total papers: {index['total_papers']}",
        title="Paper Index"
    ))

    table = Table(show_lines=True)
    table.add_column("#", style="dim", width=4)
    table.add_column("Year", width=5)
    table.add_column("Title", width=50)
    table.add_column("Authors", width=30)
    table.add_column("DOI", width=30)
    table.add_column("OA", width=5)
    table.add_column("Cites", width=6)

    for i, p in enumerate(index["papers"][:50], 1):
        has_oa = "[green]Y[/green]" if p.get("oa_url") else "[red]N[/red]"
        cites = str(p.get("citation_count", 0))
        table.add_row(
            str(i),
            str(p.get("year", "?")),
            (p.get("title", "")[:48] + "..") if len(p.get("title", "")) > 50 else p.get("title", ""),
            (p.get("authors", "")[:28] + "..") if len(p.get("authors", "")) > 30 else p.get("authors", ""),
            (p.get("doi", "")[:28] + "..") if len(p.get("doi", "")) > 30 else p.get("doi", ""),
            has_oa,
            cites,
        )
    console.print(table)


def main():
    if len(sys.argv) < 2:
        console.print("[bold]Paper Discovery Pipeline[/bold]\n")
        console.print("Usage:")
        console.print("  python paper_discovery.py search     - Search APIs + download OA PDFs")
        console.print("  python paper_discovery.py list       - Show current index")
        console.print("  python paper_discovery.py download   - Download OA PDFs from existing index")
        return

    command = sys.argv[1]
    if command == "search":
        run_pipeline()
    elif command == "list":
        list_index()
    elif command == "download":
        if not INDEX_FILE.exists():
            console.print("[red]No index found. Run 'search' first.[/red]")
            return
        with open(INDEX_FILE, encoding="utf-8") as f:
            index = json.load(f)
        downloaded = 0
        for p in index["papers"]:
            oa_url = p.get("oa_url", "")
            if not oa_url:
                continue
            filename = filename_from_title(p["title"])
            if (PDF_DIR / filename).exists():
                continue
            console.print(f"  Downloading: {p['title'][:60]}...")
            if download_pdf(oa_url, filename):
                p["local_pdf"] = filename
                downloaded += 1
                console.print(f"    [green]Saved: {filename}[/green]")
            time.sleep(0.5)
        with open(INDEX_FILE, "w", encoding="utf-8") as f:
            json.dump(index, f, indent=2, ensure_ascii=False)
        console.print(f"\n[bold]Downloaded {downloaded} new PDFs[/bold]")
    else:
        console.print(f"[red]Unknown command: {command}[/red]")


if __name__ == "__main__":
    main()
