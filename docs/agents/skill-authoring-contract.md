# Kontrak Pembuatan Skill yang Belajar dari Masa Lalu

Bagian dari `AGENTS.md` §10, dipindah 14 Agustus 2026 supaya `AGENTS.md` tetap ringkas. Kontrak perilaku WAJIB untuk setiap sesi yang membuat atau mengedit skill. Sumber pelajaran terakumulasi: skill `writing-skills` (TDD untuk dokumentasi: RED-GREEN-REFACTOR) + Learned Rules repo ini (lihat `docs/learned/`). Tujuan: agent TIDAK mengulang kesalahan masa lalu dan menghasilkan skill yang benar-benar dipakai, bukan sekadar ditulis.

**Baca file ini sebelum membuat/mengedit skill apa pun di repo ini — tanpa pengecualian.**

## 1. Sebelum membuat skill (fase RED — baseline)
- **Iron Law: TIDAK ADA skill tanpa failing test dulu** — berlaku untuk skill baru DAN edit skill lama. Menulis/mengedit skill sebelum uji = hapus hasilnya, mulai ulang dari nol. Tanpa pengecualian ("simple addition", "documentation update", "saya yakin sudah benar" = tetap wajib uji).
- Cek dulu yang SUDAH ada sebelum membuat: `~/.claude/skills/` (Claude Code), `~/.agents/skills/` (Codex), dan skill user proyek. Jangan duplikasi — jika ada yang mirip, EDIT yang lama, bukan bikin baru.
- Jalankan skenario tekanan (pressure scenario) dengan subagent TANPA skill → dokumentasikan perilaku & rationalization agent secara verbatim. Ini "watch the test fail" — dasar dari semua isi skill.
- JANGAN buat skill untuk: solusi one-off, praktik standar yang sudah terdokumentasi baik, konvensi spesifik proyek (taruh di `AGENTS.md`, bukan skill), constraint mekanis yang bisa di-enforce dengan regex/validasi (automate, bukan dokumentasi).
- Jangan berasumsi — kalau ada ambiguitas kebutuhan skill, konfirmasi via `AskUserQuestion` (`AGENTS.md` §6).

## 2. Saat menulis skill (fase GREEN)
- Frontmatter YAML: `name` (huruf/angka/hyphen saja) + `description` (max 1024 karakter).
- `description` = HANYA kondisi pemicu, mulai "Use when...", orang ketiga. **JANGAN ringkas workflow skill di description** — pengujian membuktikan agent mengikuti description dan MELEWATKAN isi skill. Description yang menceritakan proses = jebakan.
- Nama verb-first aktif (gerund): `creating-skills`, bukan `skill-creation`.
- Hemat token: skill yang sering dimuat <200 kata, skill lain <500. Pindahkan detail ke `--help`/tool help atau cross-reference, bukan inline. Tidak ada `@`-link (force-load membakar konteks) — pakai marker `**REQUIRED SUB-SKILL:**` / `**REQUIRED BACKGROUND:**`.
- Satu contoh bagus (lengkap, bisa dijalankan, berkomentar WHY) > banyak contoh medioker. Jangan implementasi multi-bahasa.
- Flowchart HANYA untuk keputusan non-obvious — pakai konvensi Graphviz (`writing-skills` → `graphviz-conventions.dot`). DILARANG kode di flowchart, label generik (`step1`, `helper2`).
- File pendukung hanya untuk: tool reusable (script/utility) atau referensi berat (>100 baris).

## 3. Uji & tutup loophole (GREEN → REFACTOR)
- Jalankan skenario yang SAMA dengan skill terpasang → agent harus patuh. Skill disiplin: patuh di bawah tekanan maksimum (waktu + sunk cost + authority + exhaustion).
- Tangkap rationalization baru dari hasil uji → tambah counter eksplisit → bangun tabel rationalization + daftar red flags ("STOP and Start Over").
- Tutup SETIAP loophole secara eksplisit ("No exceptions:" + daftar workaround terlarang: jangan disimpan sebagai referensi, jangan diadaptasi sambil uji, hapus berarti hapus).
- VERIFIKASI = sesi subagent sungguhan yang memakai skill. Baca ≠ menggunakan; review akademik bukan bukti kepatuhan.

## 4. Setelah selesai
- DILARANG batch-create skill tanpa menguji masing-masing. STOP per skill: deploy → verifikasi → baru lanjut ke skill berikutnya.
- Simpan di direktori agent yang benar: `~/.claude/skills` atau `~/.agents/skills` (skill user meng-override built-in).
- Kalau muncul pelajaran baru yang durable, append ke file domain yang sesuai di `docs/learned/` (lihat `AGENTS.md` §9), format `- [YYYY-MM-DD] <aturan/temuan>`.

## 5. Pelajaran khusus repo ini (distilasi Learned Rules)
- Skripsi/riset: kutip/sintesis HANYA dari sumber terindeks RAG (`RESEARCH.md` §5.1), jangan dari ingatan — berlaku juga saat membuat skill yang memuat klaim teknis.
- [2026-07-27] Diagram (skill maupun skrip repo): SVG dirakit manual dengan koordinat EKSPLISIT, BUKAN auto-layout Graphviz (hasilnya label bertumpuk/panah menyilang). Teks bergaya campuran (miring/subskrip) dipecah jadi elemen `<text>` terpisah dengan lebar diukur `PIL.ImageFont.getlength` — jangan `<tspan>` (perender salah menempatkannya pada teks rata tengah).
- [2026-07-26] Edit massal Word/COM: selalu uji pada SALINAN dokumen + nyalakan Track Changes dulu — berlaku analog untuk uji skill: selalu uji pada salinan/environment terpisah sebelum menyentuh yang kanonik.
