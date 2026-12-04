"""PDF text extraction and metadata using PyMuPDF (fitz)."""
from __future__ import annotations

from pathlib import Path


def extract_text_from_pdf(pdf_path: Path | str) -> str:
    """Extract full text from a PDF file.

    Returns empty string if file is invalid or has no extractable text.
    """
    try:
        import fitz  # PyMuPDF
    except ImportError:
        raise ImportError("PyMuPDF required: pip install pymupdf")

    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        return ""

    try:
        doc = fitz.open(str(pdf_path))
        pages = [page.get_text() for page in doc]
        doc.close()
        return "\n\n".join(pages)
    except Exception:
        return ""


def get_pdf_metadata(pdf_path: Path | str) -> dict:
    """Extract basic metadata from a PDF.

    Returns dict with keys: title, author, pages, filename.
    """
    try:
        import fitz
    except ImportError:
        raise ImportError("PyMuPDF required: pip install pymupdf")

    pdf_path = Path(pdf_path)
    result = {"title": "", "author": "", "pages": 0, "filename": pdf_path.name}

    if not pdf_path.exists():
        return result

    try:
        doc = fitz.open(str(pdf_path))
        meta = doc.metadata or {}
        result["title"] = meta.get("title", "") or pdf_path.stem
        result["author"] = meta.get("author", "")
        result["pages"] = doc.page_count
        doc.close()
    except Exception:
        pass

    return result
