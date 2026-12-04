---
name: rag-research
description: Local RAG over the thesis paper collection (Ollama qwen3-embedding:4b + ChromaDB). Use to index PDFs, run semantic search, or pull grounded evidence/quotes before writing or citing. Triggers on 'RAG', 'semantic search papers', 'cari di jurnal', 'index PDF', 'retrieve evidence', 'sintesis dari paper'.
---

# RAG Research Toolkit

Reusable local RAG over `non-Technical/papers/`. Code lives in `tools/rag/`.
Backed by Ollama `qwen3-embedding:4b` (default) or local `sentence-transformers` +
ChromaDB. This skill is the operational entry point for `RESEARCH.md` stages
[4] Index and [6] Synthesize.

## Environment

Always use the project venv and put `tools/` on `PYTHONPATH`:

```bash
# Linux/macOS:
PY=non-Technical/papers/rag_env/bin/python
# Windows PowerShell:
# $PY = "non-Technical/papers/rag_env/Scripts/python.exe"

export EMBED_BACKEND=ollama          # qwen3-embedding:4b → set RAG_COLLECTION as configured
PYTHONPATH=tools $PY -m rag.cli <command>
```

## Commands

| Goal | Command |
|---|---|
| Index new PDFs | `PYTHONPATH=tools $PY -m rag.cli index` |
| Rebuild a collection | `PYTHONPATH=tools $PY -m rag.cli index --force` |
| Semantic search | `PYTHONPATH=tools $PY -m rag.cli query "your question" -n 8` |
| Collection stats | `PYTHONPATH=tools $PY -m rag.cli stats` |
| MCP server | `PYTHONPATH=tools $PY -m non-Technical/papers/rag-mcp-server.py` (needs `mcp`) |

Python API: `from rag import RAGEngine` → `.index_papers()`, `.query(text, n_results)`, `.stats()`.

## Rules (follow RESEARCH.md §8 guardrails)

1. **Retrieve before writing.** Pull chunks via `query` first; never cite from memory.
2. **Match backend to collection.** A collection is bound to the model that built
   it (different vector dims). Query each collection using the same `EMBED_BACKEND`
   that built it. Mismatched dims raise an error — probe dimensions first.
3. **Each claim → a chunk + cite-key.** If retrieval doesn't support a claim, drop it.
4. **Data safety.** Plain `index` only adds/updates. `--force` deletes a collection
   first — confirm with the user before using it.
5. After indexing, update the dashboard (`track-progress/README.md`) and `PROGRESS.md`.
