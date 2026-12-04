"""tools.rag — Modular RAG engine for thesis paper search."""
from .backends import (
    HTTPEmbeddingBackend,
    LocalEmbeddingBackend,
    OllamaEmbeddingBackend,
    make_backend,
    ollama_reachable,
)
from .chunking import chunk_text
from .config import DB_DIR, DEFAULT_COLLECTION, MODEL_NAME, PAPERS_DIR
from .engine import RAGEngine, ThesisRAG
from .pdf import extract_text_from_pdf, get_pdf_metadata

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
