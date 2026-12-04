"""RAG engine — ChromaDB + embedding backend."""
from __future__ import annotations

import logging
from pathlib import Path

import chromadb

from .backends import EmbeddingBackend, make_backend
from .chunking import chunk_text
from .config import DB_DIR, DEFAULT_COLLECTION, MODEL_NAME, PAPERS_DIR
from .pdf import extract_text_from_pdf, get_pdf_metadata

log = logging.getLogger(__name__)


class RAGEngine:
    """Semantic search engine over thesis papers.

    Parameters
    ----------
    collection_name : str
        ChromaDB collection name.
    db_dir : Path
        Directory containing the ChromaDB database.
    backend : EmbeddingBackend | str | None
        Embedding backend instance or name. Defaults to EMBED_BACKEND env.
    """

    def __init__(
        self,
        collection_name: str = DEFAULT_COLLECTION,
        db_dir: Path | str = DB_DIR,
        backend: EmbeddingBackend | str | None = None,
    ):
        self.db_dir = Path(db_dir)
        self.collection_name = collection_name

        # Embedding backend
        if isinstance(backend, EmbeddingBackend):
            self.backend = backend
        else:
            self.backend = make_backend(backend)

        # ChromaDB
        self.client = chromadb.PersistentClient(str(self.db_dir))
        self.collection = self.client.get_or_create_collection(
            self.collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    # ── Embedding helper ───────────────────────────────────────────────────────

    def _embed(self, texts: list[str]) -> list[list[float]]:
        return self.backend.embed(texts)

    # ── Query ──────────────────────────────────────────────────────────────────

    def query(self, query_text: str, n_results: int = 5, where: dict | None = None) -> list[dict]:
        """Retrieve top-*n_results* chunks most similar to *query_text*.

        Returns list of dicts with keys: content, filename, title, relevance, metadata.
        """
        if self.collection.count() == 0:
            return []

        qe = self._embed([query_text])
        kwargs: dict = {
            "query_embeddings": qe,
            "n_results": min(n_results, self.collection.count()),
        }
        if where:
            kwargs["where"] = where

        results = self.collection.query(**kwargs)

        hits: list[dict] = []
        for i in range(len(results["ids"][0])):
            meta = results["metadatas"][0][i] if results["metadatas"] else {}
            distance = results["distances"][0][i] if results["distances"] else 1.0
            hits.append({
                "content": results["documents"][0][i] if results["documents"] else "",
                "filename": meta.get("filename", ""),
                "title": meta.get("title", ""),
                "relevance": round(1.0 - distance, 4),  # cosine distance → similarity
                "metadata": meta,
            })
        return hits

    # ── Index ──────────────────────────────────────────────────────────────────

    def index_papers(self, force_reindex: bool = False) -> dict:
        """Index all PDFs in PAPERS_DIR into the collection.

        Parameters
        ----------
        force_reindex : bool
            If True, clears the collection before re-indexing.

        Returns
        -------
        dict with keys: total_papers, total_chunks, skipped, errors.
        """
        if force_reindex:
            log.warning("Force reindex: clearing collection %s", self.collection_name)
            self.client.delete_collection(self.collection_name)
            self.collection = self.client.get_or_create_collection(
                self.collection_name, metadata={"hnsw:space": "cosine"},
            )

        existing = set()
        if self.collection.count() > 0:
            data = self.collection.get(include=["metadatas"])
            existing = {m.get("filename", "") for m in (data["metadatas"] or []) if m}

        pdfs = sorted(PAPERS_DIR.glob("*.pdf"))
        skipped = 0
        errors = 0
        total_new = 0

        for pdf in pdfs:
            if pdf.name in existing and not force_reindex:
                skipped += 1
                continue

            text = extract_text_from_pdf(pdf)
            if len(text.strip()) < 100:
                log.warning("Skipping %s (too short)", pdf.name)
                skipped += 1
                continue

            chunks = chunk_text(text)
            if not chunks:
                skipped += 1
                continue

            meta = get_pdf_metadata(pdf)
            ids = [f"{pdf.name}_{i}" for i in range(len(chunks))]
            metas = [
                {
                    "filename": pdf.name,
                    "title": meta.get("title", ""),
                    "author": meta.get("author", ""),
                    "chunk_index": i,
                    "total_chunks": len(chunks),
                }
                for i in range(len(chunks))
            ]

            try:
                embeddings = self._embed(chunks)
                self.collection.upsert(
                    ids=ids, embeddings=embeddings, documents=chunks, metadatas=metas
                )
                total_new += len(chunks)
                log.info("Indexed %s: %d chunks", pdf.name, len(chunks))
            except Exception as e:
                log.error("Failed to index %s: %s", pdf.name, e)
                errors += 1

        return {
            "total_papers": len(pdfs),
            "total_chunks": self.collection.count(),
            "skipped": skipped,
            "new_chunks": total_new,
            "errors": errors,
        }

    # ── Stats ──────────────────────────────────────────────────────────────────

    def stats(self) -> dict:
        """Return collection statistics."""
        count = self.collection.count()
        unique_papers: set[str] = set()
        if count > 0:
            data = self.collection.get(include=["metadatas"])
            for m in (data["metadatas"] or []):
                if m:
                    unique_papers.add(m.get("filename", ""))

        return {
            "total_chunks": count,
            "total_papers": len(unique_papers),
            "collection_name": self.collection_name,
            "embedding_model": MODEL_NAME,
            "db_path": str(self.db_dir),
        }


class ThesisRAG(RAGEngine):
    """Convenience alias with project defaults."""
    pass
