# NotebookLM — Reverse Citation & Validasi Statement

Bagian dari `AGENTS.md` §4 (Perintah Operasional). Dipakai untuk reverse citation & validasi statement draft skripsi terhadap paper sumber via skill/CLI `notebooklm`.

**Auth:** `notebooklm auth check --test --json` → butuh `"status": "ok"` DAN `"checks.token_fetch": true`. Kalau gagal → `notebooklm login`.

**Workflow reverse citation (trace klaim → sumber):**
```bash
notebooklm create "Validasi Draft: [judul]"
notebooklm source add "<path DOCX aktif — lihat PROGRESS.md untuk nama file terkini>"   # draft skripsi
notebooklm source add ./non-Technical/papers/<paper>.pdf      # paper referensi (repeat)
notebooklm source list --json   # tunggu semua status=ready

# Reverse citation — format output: [Klaim] → [Source, halaman]
notebooklm ask --json "Sebutkan setiap klaim/angka/data di draft skripsi, lalu identifikasi dari source mana klaim tersebut berasal. Format: [Klaim] → [Source, halaman]. Tandai klaim yang TIDAK memiliki sumber."
```

**Workflow validasi statement (cek akurasi vs sumber):**
```bash
notebooklm ask --json "Validasi: apakah setiap pernyataan di draft skripsi akurat dibandingkan dengan paper sumber aslinya? Identifikasi: (a) pernyataan akurat, (b) pernyataan melenceng dari sumber, (c) pernyataan tanpa dasar."
```

**Catatan:**
- Pakai `--json` untuk mendapat `references[]` (source_id + cited_text) → ini yang memberi reverse citation mapping.
- Prompt panjang → simpan ke file, pakai `--prompt-file ./prompt.txt`.
- Untuk output terstruktur: `notebooklm generate report --format custom "..."`.
- Jika ada sumber PDF yang gagal terindeks, periksa apakah PDF rusak/terenkripsi lalu unduh ulang atau repair PDF sebelum audit ulang.
