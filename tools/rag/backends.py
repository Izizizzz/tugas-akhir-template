"""Embedding backends — Ollama (default), HTTP, and local sentence-transformers."""
from __future__ import annotations

import json
import logging
from abc import ABC, abstractmethod

import requests

from .config import EMBED_BACKEND, HTTP_EMBED_URL, LOCAL_MODEL, MODEL_NAME, OLLAMA_HOST

log = logging.getLogger(__name__)


class EmbeddingBackend(ABC):
    @abstractmethod
    def embed(self, texts: list[str]) -> list[list[float]]:
        ...

    @property
    @abstractmethod
    def dimension(self) -> int:
        ...


# ── Ollama ─────────────────────────────────────────────────────────────────────

class OllamaEmbeddingBackend(EmbeddingBackend):
    """Uses Ollama POST /api/embed for batch embeddings."""

    def __init__(self, model: str = MODEL_NAME, host: str = OLLAMA_HOST):
        self.model = model
        self.host = host.rstrip("/")
        self._dim: int | None = None

    def embed(self, texts: list[str]) -> list[list[float]]:
        resp = requests.post(
            f"{self.host}/api/embed",
            json={"model": self.model, "input": texts},
            timeout=120,
        )
        resp.raise_for_status()
        data = resp.json()
        embeddings = data.get("embeddings", [])
        if embeddings and self._dim is None:
            self._dim = len(embeddings[0])
        return embeddings

    @property
    def dimension(self) -> int:
        if self._dim is None:
            # Probe with a single text
            self.embed(["dimension probe"])
        return self._dim or 0


# ── HTTP generic ───────────────────────────────────────────────────────────────

class HTTPEmbeddingBackend(EmbeddingBackend):
    """Generic HTTP embedding endpoint (POST, returns list[list[float]])."""

    def __init__(self, url: str = HTTP_EMBED_URL, dim: int = 384):
        self.url = url
        self._dim = dim

    def embed(self, texts: list[str]) -> list[list[float]]:
        resp = requests.post(self.url, json={"texts": texts}, timeout=60)
        resp.raise_for_status()
        return resp.json().get("embeddings", [])

    @property
    def dimension(self) -> int:
        return self._dim


# ── Local (sentence-transformers) ─────────────────────────────────────────────

class LocalEmbeddingBackend(EmbeddingBackend):
    """Uses sentence-transformers for local embeddings (no GPU needed for MiniLM)."""

    def __init__(self, model_name: str = LOCAL_MODEL):
        self._model_name = model_name
        self._model = None
        self._dim: int | None = None

    def _load(self):
        if self._model is None:
            from sentence_transformers import SentenceTransformer
            self._model = SentenceTransformer(self._model_name)
            self._dim = self._model.get_sentence_embedding_dimension()

    def embed(self, texts: list[str]) -> list[list[float]]:
        self._load()
        return self._model.encode(texts, show_progress_bar=False).tolist()

    @property
    def dimension(self) -> int:
        self._load()
        return self._dim or 0


# ── Factory ────────────────────────────────────────────────────────────────────

def make_backend(name: str | None = None) -> EmbeddingBackend:
    """Create an embedding backend by name (defaults to EMBED_BACKEND env)."""
    name = (name or EMBED_BACKEND).lower()
    if name == "ollama":
        return OllamaEmbeddingBackend()
    if name == "local":
        return LocalEmbeddingBackend()
    if name == "http":
        return HTTPEmbeddingBackend()
    raise ValueError(f"Unknown embedding backend: {name!r} (expected ollama|local|http)")


def ollama_reachable(host: str = OLLAMA_HOST) -> bool:
    """Check if Ollama server is running."""
    try:
        resp = requests.get(f"{host}/api/tags", timeout=5)
        return resp.status_code == 200
    except Exception:
        return False
