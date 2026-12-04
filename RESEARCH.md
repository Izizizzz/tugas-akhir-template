# RESEARCH.md

Kontrak alur kerja riset. Mendefinisikan bagaimana jurnal **diambil → dikurasi → disimpan → diindeks (RAG) → disintesis/dikutip**, serta cara informasi riset diintegrasikan ke **Dashboard Track-Progress** dan **`PROGRESS.md`**.

> Judul penelitian: <judul-penelitian>
> Bahasa tulisan: Bahasa Indonesia. Jangan berasumsi — pakai question tool saat ada ambiguitas (lihat `AGENTS.md`).

---

## 1. Prinsip Riset (WAJIB)

1. **Open-Access diutamakan.** Prioritaskan sumber OA (DOI OA, arXiv, PMC, dll). Sumber non-OA hanya dipakai bila tak ada substitusi OA, dan ditandai di index.
2. **Lokal = PDF.** Setiap jurnal yang disimpan lokal harus berupa **PDF** di `non-Technical/papers/`. Tidak ada HTML/abstrak-only sebagai sumber sitasi.
3. **Sintesis hanya dari RAG terindeks.** Agent **tidak boleh** mengutip/mensintesis dari ingatan. Kutipan & klaim harus berasal dari chunk hasil retrieval, dengan jejak ke PDF sumbernya.
4. **Sitasi dapat ditelusuri.** Tiap klaim menyebut cite-key yang ada di Local Index (§5) dan di BibTeX (§5.1).
5. **Catat semua.** Setiap koleksi/keputusan/temuan riset di-track di Dashboard (`track-progress/README.md`) dan `PROGRESS.md`.

---

## 2. Stack RAG

| Komponen | Pilihan | Catatan |
|---|---|---|
| Embedding | Ollama `qwen3-embedding:4b` (default) / `all-MiniLM-L6-v2` (local) | Konfirmasi dimensi via probe §4.3; setiap model harus memakai collection terpisah. |
| Vector store | ChromaDB (`non-Technical/papers/chroma_db/`) | Metadata: `filename`, `title`, `author`, `chunk_index`, `total_chunks`. |
| Ekstraksi PDF | PyMuPDF (`fitz`) via `tools/rag/pdf.py` | Mengekstrak teks per halaman sebelum chunking. |
| Sintesis/LLM | Agen aktif | Hanya boleh menyusun klaim dari chunk hasil retrieval. |
| Knowledge base eksternal | NotebookLM (opsional) | Untuk eksplorasi & cross-check reverse citation (`docs/agents/notebooklm-workflow.md`), bukan pengganti index lokal. |

---

## 3. Pipeline Riset (alur end-to-end)

```
[1] DISCOVER      cari jurnal (utamakan OA)  ──► daftar kandidat
[2] CURATE        nilai relevansi & kualitas ──► terima / tolak
[3] STORE         unduh PDF ke non-Technical/papers/ ──► assign cite-key + topik
[4] INDEX (RAG)   ekstrak → chunk → embed     ──► ChromaDB
[5] UPLOAD        kirim ke NotebookLM (ops.)  ──► simpul per kelompok topik
[6] SYNTHESIZE    retrieve top-k → tulis       ──► kutipan + cite-key (dari chunk)
[7] TRACK         update Local Index, Dashboard, PROGRESS.md
```

---

## 4. Operasional RAG

> Lokasi artefak RAG: `non-Technical/papers/chroma_db/`. Paket skrip: `tools/rag/` (konfigurasi di `tools/rag/config.py`).

### 4.1 Embedding
Gunakan model yang sama untuk **ingest** dan **query** (konsistensi ruang vektor).
```bash
PYTHONPATH=tools python -m rag.cli index
PYTHONPATH=tools python -m rag.cli query "<pertanyaan>" -n 5
PYTHONPATH=tools python -m rag.cli stats
```

### 4.2 Parameter default (overridable via `.env` / env var)
- Chunk: `RAG_CHUNK_SIZE=900`, overlap `RAG_CHUNK_OVERLAP=0.15`.
- Retrieval: top-k = 5–8.

### 4.3 Probe dimensi (sekali, lalu kunci di config)
Embed satu kalimat uji, catat panjang vektor → jadikan dimensi collection. Jangan asumsikan dimensi; verifikasi.

---

## 5. Local Index — koleksi jurnal yang dipakai/dikutip

Sumber kebenaran ringkas. Sinkron dengan BibTeX (§5.1). Status: `kandidat` · `terindeks` · `dikutip`.

| cite-key | Judul (singkat) | Tahun | OA | Topik | PDF | Indeks RAG | Status |
|---|---|---|---|---|---|---|---|
| <contoh2025> | <Judul singkat paper> | <YYYY> | ya/tidak | <topik> | `<file>.pdf` | ya/belum | kandidat |

### 5.1 Sinkronisasi Daftar Pustaka
- **File BibTeX referensi:** `non-Technical/Dokumentasi/refs/daftar_pustaka.bib`.
- **Style sitasi IPB (Zotero):** `non-Technical/Dokumentasi/ipb.csl` (format nama-tahun PPKI v4).
- **Konvensi cite-key:** `<penulispertama><tahun>` (contoh: `syuaib2017`). cite-key harus identik di Local Index (§5), entri `.bib`, dan Zotero/Mendeley.
- **Aturan sinkron:** sitasi di teks hanya boleh merujuk sumber yang benar-benar ada di pustaka dan PDF-nya sudah diverifikasi/terindeks.

---

## 6. Kelompok Topik Riset

1. <topik-1>
2. <topik-2>
3. <topik-3>

---

## 7. Integrasi Dashboard Track-Progress & PROGRESS.md

- `track-progress/README.md` — snapshot ringkas jumlah PDF, %OA, jumlah terindeks, dan status RAG.
- `PROGRESS.md` — timeline naratif tiap sesi riset/penulisan.

---

## 8. Guardrail Sintesis & Sitasi (WAJIB)

1. Retrieve dulu (top-k dari vector store), baru tulis. Jangan menulis klaim tanpa chunk pendukung.
2. Setiap kalimat berklaim → sebut sumbernya. Bila chunk tidak mendukung, **jangan** klaim.
3. Jangan menggabungkan beberapa sumber menjadi klaim yang tak satupun menyatakannya (*no hallucinated synthesis*).
4. Bedakan parafrase vs kutipan langsung; kutipan langsung pakai tanda kutip + halaman.
5. Bila ragu sumber/klaim → tandai `[verifikasi]` dan tanyakan ke user, jangan dipaksakan.
6. Knowledge base eksternal dipakai untuk eksplorasi/cross-check; sumber sitasi final tetap dari PDF lokal terindeks.

---

## 9. Catatan Riset

### 9.1 Research Questions & Hipotesis
- **Rumusan masalah:** <isi>
- **Pertanyaan penelitian (RQ):** <isi>
- **Tujuan:** <isi>
- **Batasan:** <isi>

### 9.2 Anotasi Paper (tambahkan per paper)
```markdown
#### <cite-key> — <Judul>
- Tahun / Venue:
- OA: ya/tidak | PDF: non-Technical/papers/<file>.pdf
- Topik:
- Metode & Temuan kunci:
- Relevansi ke penelitian:
- Kutipan penting (+halaman):
- Status: kandidat | terindeks | dikutip
```
