"""RAG configuration — all values overridable via environment variables."""
from __future__ import annotations

import os
from pathlib import Path

# ── Paths ──────────────────────────────────────────────────────────────────────
# Default: papers/ is sibling of tools/ (repo root = parents[1])
_REPO_ROOT = Path(__file__).resolve().parents[2]
PAPERS_DIR: Path = Path(os.environ.get("RAG_PAPERS_DIR", _REPO_ROOT / "non-Technical" / "papers"))
DB_DIR: Path = Path(os.environ.get("RAG_DB_DIR", PAPERS_DIR / "chroma_db"))

# ── Embedding ──────────────────────────────────────────────────────────────────
EMBED_BACKEND: str = os.environ.get("EMBED_BACKEND", "ollama")  # ollama | local | http
MODEL_NAME: str = os.environ.get("OLLAMA_EMBED_MODEL", "qwen3-embedding:4b")
OLLAMA_HOST: str = os.environ.get("OLLAMA_HOST", "http://localhost:11434")
LOCAL_MODEL: str = os.environ.get("RAG_LOCAL_MODEL", "all-MiniLM-L6-v2")
HTTP_EMBED_URL: str = os.environ.get("HTTP_EMBED_URL", "http://localhost:8000/embed")

# ── Collection ─────────────────────────────────────────────────────────────────
DEFAULT_COLLECTION: str = os.environ.get("RAG_COLLECTION", "thesis_papers")

# ── Chunking ───────────────────────────────────────────────────────────────────
CHUNK_SIZE: int = int(os.environ.get("RAG_CHUNK_SIZE", "900"))      # ~tokens
CHUNK_OVERLAP: float = float(os.environ.get("RAG_CHUNK_OVERLAP", "0.15"))
