"""Text chunking for RAG ingestion."""
from __future__ import annotations

from .config import CHUNK_SIZE, CHUNK_OVERLAP


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap_frac: float = CHUNK_OVERLAP) -> list[str]:
    """Split *text* into overlapping chunks of roughly *chunk_size* words.

    Parameters
    ----------
    text : str
        Full document text.
    chunk_size : int
        Target number of words per chunk.
    overlap_frac : float
        Fraction of *chunk_size* to overlap between consecutive chunks.

    Returns
    -------
    list[str]
        Non-empty chunks preserving paragraph boundaries where possible.
    """
    if not text or not text.strip():
        return []

    # Normalise whitespace but keep paragraph breaks
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    words_per_chunk = chunk_size
    overlap_words = int(words_per_chunk * overlap_frac)

    chunks: list[str] = []
    buffer_words: list[str] = []

    for para in paragraphs:
        para_words = para.split()

        if len(buffer_words) + len(para_words) <= words_per_chunk:
            buffer_words.extend(para_words)
            continue

        # Flush current buffer if non-empty
        if buffer_words:
            chunks.append(" ".join(buffer_words))

        # If paragraph itself exceeds chunk_size, split it
        if len(para_words) > words_per_chunk:
            start = 0
            while start < len(para_words):
                end = start + words_per_chunk
                chunk = para_words[start:end]
                if chunk:
                    chunks.append(" ".join(chunk))
                start = end - overlap_words
            buffer_words = []
        else:
            # Start new buffer with overlap from last chunk
            if chunks and overlap_words > 0:
                last_words = chunks[-1].split()
                buffer_words = last_words[-overlap_words:] + para_words
            else:
                buffer_words = list(para_words)

    # Flush remaining
    if buffer_words:
        chunks.append(" ".join(buffer_words))

    return [c for c in chunks if len(c.strip()) > 20]
