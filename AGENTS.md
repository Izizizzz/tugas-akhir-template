# AGENTS.md

Kontrak kontrol AI yang otoritatif untuk repositori tugas akhir / penelitian ini. Baca file ini dan `PROGRESS.md` lebih dulu sebelum merencanakan atau mengerjakan apa pun.

> File ini dirancang ringkas: kontrak detail dan *Learned Rules* dipecah ke `docs/agents/`, `docs/learned/`, dan `revisi/PROTOCOL.md`. Baca file domain yang relevan sebelum bekerja di area tersebut.

## 1. Konteks Proyek

- **Nama:** <nama-proyek-tugas-akhir>
- **Judul:** <judul-resmi-tugas-akhir>
- **Tujuan:** <ringkasan-tujuan-penelitian>
- **Fokus utama:** <fokus-utama-misalnya-hardware-iot-atau-software-atau-riset>
- **Struktur kerja:** Penulisan (naskah DOCX), riset (koleksi paper & RAG), dan implementasi teknis (`Technical/`).

## 2. Struktur Repositori

- `Technical/` — Kode program, firmware, CAD, dan artefak teknis proyek.
- `01_seminar-hasil/` — Materi, formulir revisi, dan presentasi seminar hasil.
- `02_sidang-akhir/` — Materi, catatan tanya-jawab, dan berkas pasca-sidang.
- `03_naskah-drafts/` — Draft naskah laporan & makalah.
- `04_referensi-sitasi/` — Berkas ekspor Zotero/Mendeley dan daftar periksa sitasi.
- `05_catatan-penelitian/` — Catatan riset dan `BASIC_AUDITING_tugas-akhir.md`.
- `non-Technical/Dokumentasi/` — Aset format PPKI v4 (`ppki-v4-official.txt`, `ipb.csl`), skrip audit DOCX (`scripts/`), dan bibliografi (`refs/daftar_pustaka.bib`).
- `non-Technical/papers/` — Koleksi PDF paper referensi (di-gitignore) + skrip discovery Python.
- `tools/rag/` — Paket Python RAG engine lokal (ChromaDB + Ollama/local embeddings).
- `track-progress/` — Dashboard ringkas status koleksi jurnal, RAG, dan knowledge base.
- `docs/agents/` — Protokol detail agent (format PPKI v4, NotebookLM workflow, kontrak pembuatan skill).
- `docs/learned/` — Learned Rules yang dipisah per domain.
- `revisi/` — Kontribusi revisi laporan multi-chat + `PROTOCOL.md` orkestrasinya.
- `PROGRESS.md` — Timeline kronologis pekerjaan, keputusan, temuan, blocker.
- `RESEARCH.md` — Kontrak alur kerja riset & RAG (discover → curate → store PDF → index → sintesis/kutip).

## 3. Baseline Teknologi

- **Teknis / Implementasi:** `<bahasa-framework-hardware-baseline>`
- **Skripsi / Naskah:** Microsoft Word (`.docx`), dapat disunting via MCP Word Bridge (Track Changes aktif). Sitasi via Zotero/Mendeley, style `non-Technical/Dokumentasi/ipb.csl`. Format mengikuti PPKI IPB v4 (`docs/agents/ppki-v4-format.md`).
- **Riset & RAG:** Python (`tools/rag/`) dengan ChromaDB + Ollama (`qwen3-embedding:4b`) atau model lokal.
- **Bahasa tulisan:** Bahasa Indonesia untuk naskah skripsi & dokumentasi.

## 4. Perintah Operasional

- **RAG CLI:** jalankan dari root repo dengan `PYTHONPATH=tools`:
  - `python -m rag.cli index`
  - `python -m rag.cli query "<pertanyaan>" -n 5`
  - `python -m rag.cli stats`
- **Discovery paper:** jalankan dari `non-Technical/papers/` setelah mengatur `.env` (jangan simpan API key di kode).
- **Audit format DOCX (read-only):** `PYTHONIOENCODING=utf-8 python non-Technical/Dokumentasi/scripts/audit_format_ppki.py "<path.docx>"`.
- **NotebookLM (opsional):** lihat workflow reverse citation & validasi statement di `docs/agents/notebooklm-workflow.md`.

## 5. Aturan Git

- **Auto-commit:** DILARANG tanpa konfirmasi. Selalu minta izin user sebelum commit.
- **Auto-push:** DILARANG tanpa konfirmasi. Selalu minta izin user sebelum push.
- **Identitas push:** hanya pakai identitas git user.
- **Co-author / atribusi asisten:** DILARANG kecuali user minta secara eksplisit.
- **Branch utama untuk PR:** `main`.

## 6. Perilaku Agent (WAJIB)

- **Jangan berasumsi — pakai question tool (`AskUserQuestion`) untuk memastikan** setiap kali ada ambiguitas requirement, pilihan desain, atau hal yang tidak bisa dipastikan dari isi repo.
- Baca `AGENTS.md` dan `PROGRESS.md` sebelum mulai bekerja.
- Setiap ada **kesalahan yang ditemukan/diperbaiki** atau **aturan durable baru yang dipelajari**, append entri ke file domain yang sesuai di `docs/learned/` (jangan append ke `AGENTS.md`).
- Setiap ada **progres berarti** (milestone, keputusan, temuan, blocker), append entri ke `PROGRESS.md`.
- Jaga perubahan tetap terbatas pada task. Pertahankan perilaku yang ada kecuali user minta diubah.
- Tulisan akademik dalam Bahasa Indonesia mengikuti kaidah di `docs/learned/gaya-penulisan.md` dan `docs/agents/ppki-v4-format.md` (rujuk sumber resmi `non-Technical/Dokumentasi/ppki-v4-official.txt`).
- Jika task merupakan bagian dari revisi laporan multi-chat, ikuti `revisi/PROTOCOL.md` dan `05_catatan-penelitian/BASIC_AUDITING_tugas-akhir.md` — tulis kontribusi ke `revisi/YYYY-MM-DD/`, jangan langsung menimpa berkas kanonik tanpa izin.

## 7. Urutan Otoritas

1. `AGENTS.md` (file ini) + file domain yang dirujuknya (`docs/agents/`, `docs/learned/`, `revisi/PROTOCOL.md`)
2. Instruksi user eksplisit yang tidak bertentangan dengan fakta proyek
3. Kode, data, dan konfigurasi aktual di repositori

## 8. Orkestrasi Revisi Multi-Chat

Protokol lengkap ada di `revisi/PROTOCOL.md`. Ringkasnya: satu base DOCX kanonik dicatat di `revisi/MERGE-LOG.md` (`BASE: <file>`); tiap sesi chat menaruh usulan perubahan eksekutabel di `revisi/YYYY-MM-DD/<bagian>.md` (template: `revisi/_TEMPLATE.md`); penggabungan dilakukan di sesi merge khusus.

Alur kerja audit/penyuntingan DOCX lewat MCP Word Bridge ada di `05_catatan-penelitian/BASIC_AUDITING_tugas-akhir.md`.

## 9. Learned Rules (Peta Domain)

| Domain | File | Isi |
|---|---|---|
| DOCX & MCP Word Bridge | `docs/learned/docx-word-bridge.md` | Mekanik edit/audit Word (COM, tracked changes, SEQ field, content control, gambar/diagram) |
| Akurasi substansi laporan | `docs/learned/akurasi-substansi.md` | Audit sitasi & keakuratan klaim/interpretasi hasil |
| Gaya penulisan & taste ilmiah | `docs/learned/gaya-penulisan.md` | Register/kalimat aktif, ejaan/PUEBI, konsistensi istilah, batas klaim ilmiah |
| RAG & riset paper | `docs/learned/rag-riset.md` | ChromaDB/Ollama, pipeline discovery/validasi paper, `.bib` |

## 10. Kontrak Pembuatan Skill

Baca `docs/agents/skill-authoring-contract.md` sebelum membuat atau mengedit skill apa pun di repo ini.
