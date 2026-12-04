# Learned Rules — RAG & Riset Paper

Bagian dari `AGENTS.md` §9 (Learned Rules). Domain ini: pipeline discovery/validasi paper, RAG engine (ChromaDB/Ollama), dan `.bib`. Baca juga `RESEARCH.md` untuk kontrak alur kerja riset.

Append entri baru **di sini** (bukan di `AGENTS.md`) kalau temuan/aturan durable dan masuk domain ini. Format: `- [YYYY-MM-DD] (TAG opsional) <aturan/temuan>`.

## Aturan & Pelajaran

- Riset wajib mengikuti `RESEARCH.md`: utamakan Open-Access, simpan jurnal sebagai PDF di `non-Technical/papers/`, dan sintesis/kutip HANYA dari chunk RAG terindeks atau sumber primer yang benar-benar dibaca (jangan mengutip dari ingatan).
- Pipeline discovery & unduh PDF tersedia di `non-Technical/papers/`: `paper_discovery.py` (Semantic Scholar, OpenAlex, PubMed, CORE + Unpaywall), `oa_discovery.py` (khusus OA), dan `acquire_papers.py` (unduh PDF berdasarkan DOI dari `daftar_pustaka.bib`).
- RAG engine berada di package modular `tools/rag/` (`config.py`, `chunking.py`, `pdf.py`, `backends.py`, `engine.py`, `cli.py`). Jalankan dari root repo dengan `PYTHONPATH=tools python -m rag.cli {index,query,stats}`.
- **Konsistensi dimensi embedding:** setiap model embedding memiliki dimensi vektor yang berbeda (mis. `qwen3-embedding:4b` vs `all-MiniLM-L6-v2`). Satu collection ChromaDB terikat pada satu model. Selalu gunakan `EMBED_BACKEND` dan `RAG_COLLECTION` yang sama saat `index` dan `query`, serta probe dimensi sebelum membuat collection baru.
- **Keamanan data:** `rag.cli index` hanya menambah dokumen baru; `--force` menghapus collection terlebih dahulu — selalu konfirmasi ke user sebelum menggunakan `--force`.
- **Keamanan kredensial:** jangan pernah menyimpan API key atau email pribadi secara plaintext di skrip Python. Gunakan `.env` / environment variable (`SEMANTIC_SCHOLAR_KEY`, `OPENALEX_KEY`, `PUBMED_KEY`, `CORE_KEY`, `UNPAYWALL_EMAIL`).
- **Sinkronisasi BibTeX:** cite-key (`namabelakang+tahun`) harus identik di `RESEARCH.md` Local Index, `non-Technical/Dokumentasi/refs/daftar_pustaka.bib`, dan Zotero/Mendeley.
