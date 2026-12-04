# Template Repositori Tugas Akhir & Riset AI-Assisted (PPKI IPB v4 + RAG + Word Bridge)

Template repositori untuk mengelola **penulisan laporan tugas akhir/skripsi** (Word/DOCX, standar PPKI IPB Edisi ke-4), **riset literatur berbasis RAG lokal** (Ollama + ChromaDB), dan **kolaborasi/revisi multi-chat AI** tanpa saling menimpa dokumen kanonik.

---

## Fitur Utama Template

1. **Kontrak Kontrol AI (`AGENTS.md`, `PROGRESS.md`, `RESEARCH.md`)**
   - Aturan eksplisit agar agen tidak mengarang data, tidak menebak sitasi dari ingatan, dan mencatat progres serta *learned rules* per domain di `docs/learned/`.
   - Menyertakan `.template` dasar (`AGENTS.md.template`, `PROGRESS.md.template` dalam Bahasa Inggris; `RESEARCH.md.template` dalam Bahasa Indonesia) untuk inisialisasi proyek baru atau penyesuaian ulang.
2. **Pipeline Riset & RAG Lokal (`tools/rag/`, `.agents/skills/rag-research/`)**
   - Discovery paper open-access (`non-Technical/papers/paper_discovery.py`, `oa_discovery.py`, `acquire_papers.py`) menggunakan env var (`.env.example`).
   - RAG engine modular berbasis Python (`tools/rag/`) dengan backend Ollama (`qwen3-embedding:4b`), `sentence-transformers` lokal, atau HTTP endpoint + ChromaDB.
3. **Orkestrasi Revisi Multi-Chat (`revisi/PROTOCOL.md`)**
   - Satu berkas DOCX kanonik (`revisi/MERGE-LOG.md`), sementara tiap sesi chat menaruh usulan revisi di `revisi/YYYY-MM-DD/<bagian>.md` sebelum digabung pada sesi *merge*.
4. **Panduan Audit & Sunting DOCX via MCP Word Bridge (`05_catatan-penelitian/BASIC_AUDITING_tugas-akhir.md`, `docs/learned/docx-word-bridge.md`)**
   - Protokol berbasis bukti XML, aturan Track Changes (`w:ins`/`w:del`), keamanan field `SEQ` (caption) dan sitasi Zotero/Mendeley, serta skrip audit read-only (`non-Technical/Dokumentasi/scripts/`).
5. **Acuan Format PPKI IPB v4 & Gaya Penulisan**
   - Ringkasan aturan resmi di `docs/agents/ppki-v4-format.md`, teks grep-able `non-Technical/Dokumentasi/ppki-v4-official.txt`, style sitasi Zotero `non-Technical/Dokumentasi/ipb.csl`, dan panduan bahasa ilmiah di `docs/learned/gaya-penulisan.md`.

---

## Struktur Direktori

```text
.
├── AGENTS.md                       # Kontrak kontrol agen AI (isi placeholder proyek Anda)
├── PROGRESS.md                     # Log kronologis progres, keputusan, dan blocker
├── RESEARCH.md                     # Kontrak alur riset, Local Index, dan guardrail sitasi
├── *.template                      # File template dasar (EN/ID) jika ingin reset dari nol
├── .env.example                    # Variabel lingkungan untuk discovery paper & RAG
├── 01_seminar-hasil/               # Materi, form perbaikan, dan slide seminar hasil
├── 02_sidang-akhir/                # Materi, catatan, dan berkas pasca-sidang
├── 03_naskah-drafts/               # Draft naskah laporan & makalah
├── 04_referensi-sitasi/            # Ekspor Zotero/Mendeley, checklist sitasi
├── 05_catatan-penelitian/          # Catatan penelitian & BASIC_AUDITING_tugas-akhir.md
├── Technical/                      # Firmware, kode program, CAD, aset teknis proyek
├── track-progress/                 # Dashboard ringkas progres koleksi & RAG
├── revisi/                         # Protokol & kontribusi revisi multi-chat
│   ├── PROTOCOL.md
│   ├── MERGE-LOG.md
│   └── _TEMPLATE.md
├── docs/
│   ├── agents/                     # Kontrak format PPKI v4, NotebookLM, pembuatan skill
│   └── learned/                    # Pelajaran per domain (Word Bridge, gaya, RAG, substansi)
├── tools/rag/                      # Paket Python RAG engine (ChromaDB + Ollama/local)
├── .agents/skills/rag-research/    # Skill agent untuk operasi RAG
└── non-Technical/
    ├── papers/                     # PDF paper referensi (di-gitignore) + skrip discovery
    └── Dokumentasi/
        ├── ipb.csl                 # Style sitasi Zotero PPKI IPB
        ├── ppki-v4-official.txt    # Teks referensi PPKI v4 untuk pencarian cepat
        ├── refs/daftar_pustaka.bib # File BibTeX proyek
        └── scripts/                # Skrip audit format & profil gaya DOCX (read-only)
```

---

## Mulai Cepat (Quickstart)

1. **Gunakan sebagai template** (klik *Use this template* atau clone ke repositori baru Anda).
2. **Isi konteks proyek Anda**:
   - Lengkapi seluruh placeholder `<...>` di `AGENTS.md`, `RESEARCH.md`, `revisi/MERGE-LOG.md`, dan `track-progress/README.md`.
   - Salin `.env.example` menjadi `.env` (jangan pernah commit `.env`).
3. **Siapkan environment Python untuk RAG & audit DOCX** (opsional):
   ```bash
   python -m venv non-Technical/papers/rag_env
   # Windows:
   non-Technical\papers\rag_env\Scripts\pip install -r tools/rag/requirements.txt python-docx
   # Linux/macOS:
   non-Technical/papers/rag_env/bin/pip install -r tools/rag/requirements.txt python-docx
   ```
4. **Jalankan RAG lokal** (pastikan Ollama berjalan dan model embedding sudah ditarik, mis. `ollama pull qwen3-embedding:4b`):
   ```bash
   # Taruh PDF jurnal di non-Technical/papers/
   PYTHONPATH=tools non-Technical/papers/rag_env/Scripts/python -m rag.cli index
   PYTHONPATH=tools non-Technical/papers/rag_env/Scripts/python -m rag.cli query "pertanyaan riset Anda" -n 5
   ```
5. **Audit format DOCX secara read-only**:
   ```bash
   PYTHONIOENCODING=utf-8 python non-Technical/Dokumentasi/scripts/audit_format_ppki.py "<path-ke-naskah.docx>"
   ```

---

## Catatan Keamanan & Kebersihan Git

- PDF jurnal (`non-Technical/papers/*.pdf`), basis data vektor (`chroma_db/`), virtual environment (`rag_env/`), berkas lock Word (`~$*.docx`), rekaman audio/presentasi besar, serta folder konfigurasi agen lokal (`.claude/`, `.omo/`, `.openclaude/`, `.opencode/`, `.commandcode/`) sudah diabaikan di `.gitignore`.
- Jangan menuliskan API key, email pribadi, atau kredensial di dalam skrip; gunakan environment variable.
