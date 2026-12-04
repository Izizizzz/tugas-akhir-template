#!/usr/bin/env python3
"""Backward-compatibility shim.

The RAG engine now lives in the reusable package ``tools/rag/``. This module
re-exports the same names so legacy scripts in this folder
(``reverse_citation_engine.py``, ``verify_bab.py``, ``reindex_v2.py``,
``rag-mcp-server.py``, ``validate_collection.py``) keep working unchanged.

New code should ``import rag`` from ``tools/`` directly.
"""
from __future__ import annotations

import sys
from pathlib import Path

# Repo layout: <repo>/non-Technical/papers/rag_engine.py → tools is at <repo>/tools
_TOOLS_DIR = Path(__file__).resolve().parents[2] / "tools"
if str(_TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOLS_DIR))

from rag.backends import (  # noqa: E402
    HTTPEmbeddingBackend,
    LocalEmbeddingBackend,
    OllamaEmbeddingBackend,
    make_backend,
    ollama_reachable,
)
from rag.chunking import chunk_text  # noqa: E402
from rag.config import (  # noqa: E402
    DB_DIR,
    DEFAULT_COLLECTION,
    MODEL_NAME,
    PAPERS_DIR,
)
from rag.engine import RAGEngine, ThesisRAG  # noqa: E402
from rag.pdf import extract_text_from_pdf, get_pdf_metadata  # noqa: E402

__all__ = [
    "RAGEngine",
    "ThesisRAG",
    "chunk_text",
    "extract_text_from_pdf",
    "get_pdf_metadata",
    "make_backend",
    "ollama_reachable",
    "HTTPEmbeddingBackend",
    "OllamaEmbeddingBackend",
    "LocalEmbeddingBackend",
    "MODEL_NAME",
    "DB_DIR",
    "PAPERS_DIR",
    "DEFAULT_COLLECTION",
]

if __name__ == "__main__":
    from rag.cli import main

    main()
