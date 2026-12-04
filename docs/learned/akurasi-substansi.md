# Learned Rules — Akurasi Substansi Laporan

Bagian dari `AGENTS.md` §9 (Learned Rules). Domain ini: keakuratan klaim yang dikutip/disitasi dan interpretasi hasil eksperimen — bukan mekanik DOCX (`docs/learned/docx-word-bridge.md`) atau gaya bahasa (`docs/learned/gaya-penulisan.md`).

Append entri baru **di sini** (bukan di `AGENTS.md`) kalau temuan/aturan durable dan masuk domain ini. Format: `- [YYYY-MM-DD] (TAG opsional) <aturan/temuan>`.

## Aturan Dasar Verifikasi Substansi

- **(SITASI/AUDIT)** Setiap klaim numerik (persentase, rentang, akurasi, efisiensi) yang disitasi harus diverifikasi langsung ke PDF sumber primer, bukan dari abstrak atau kutipan sekunder yang belum dicek.
- **(KLAIM/DATA)** Pisahkan secara tegas antara nilai rancangan/konfigurasi perangkat lunak, keluaran simulasi, dan pengukuran fisik aktual di laboratorium/lapangan.
- **(DOCX/SITASI)** Sebelum mengaudit atau memodifikasi sitasi di DOCX, catat jumlah baseline field `ZOTERO_ITEM` atau content control `MENDELEY_CITATION` dari `word/document.xml` agar tidak ada sitasi yang hilang diam-diam saat penyuntingan.
