# Kontrak Format & Penulisan — PPKI IPB v4

Bagian dari `AGENTS.md` §6. **Baca file ini sebelum menulis, menyunting, atau mengaudit bagian apa pun dari naskah laporan.** Ini acuan *format* (bagaimana naskah harus terlihat & terstruktur); acuan *taste* bahasa ada di `docs/learned/gaya-penulisan.md`, acuan *kebenaran klaim* di `docs/learned/akurasi-substansi.md`, dan mekanik edit Word di `docs/learned/docx-word-bridge.md`.

## 0. Sumber otoritatif (jangan pakai ingatan/skill sebagai ganti)

| Sumber | Lokasi | Status |
|---|---|---|
| Ekstraksi teks PPKI v4 (Perrek IPB No. 27/IT3/PP/2019, grep-able) | `non-Technical/Dokumentasi/ppki-v4-official.txt` | **Otoritatif** (verifikasi ke PDF resmi PPKI v4 kampus bila ragu) |
| CSL sitasi IPB | `non-Technical/Dokumentasi/ipb.csl` | Dipakai Zotero di naskah |
| Skill eksternal `ipb-ppki-v4` (jika terpasang) | `~/.claude/skills/ipb-ppki-v4/` | **Sekunder** — LaTeX-sentris & punya beberapa poin yang bertentangan dengan PPKI v4 resmi, lihat §6 |

Aturan: kalau skill, ingatan, atau agen eksternal bertentangan dengan `ppki-v4-official.txt` / PDF resmi PPKI v4, **pedoman resmi menang**. Kutip nomor Lampiran/butirnya saat mengklaim aturan format, mis. "(Lampiran 16 butir 5)".

> Sesuaikan jenis dokumen proyek Anda di `AGENTS.md` (mis. **laporan akhir** Sekolah Vokasi mengacu **Lampiran 11a**, atau **skripsi/tesis/disertasi** sesuai jenjang program studi).

## 1. Ketentuan pengetikan (Lampiran 16)

| Elemen | Ketentuan | Butir |
|---|---|---|
| Kertas | HVS 80 g, putih, A4 (21,0 × 29,7 cm) | Bahan & Ukuran |
| Fon | Times New Roman 12 pt (teks), **14 pt judul bab** | 1 |
| Pias (margin) | **kiri 4 cm**; kanan, atas, bawah masing-masing 3 cm | 2 |
| Nomor halaman | Pojok atas kanan **atau kiri (mirror)**, batas kanan/kiri 3 cm, **batas atas 2 cm** | 3 |
| Cetak | Bolak-balik termasuk bagian awal, kecuali lembar pengesahan (halaman gasal) | 4 |
| Jarak baris | **1 spasi** (bukan 1,5) | 5 |
| Baris pertama paragraf | Menjorok **1 cm**, teks rata kanan-kiri (justified) | 6 |
| Paragraf bertingkat | Menjorok **0,5 cm** dari paragraf di atasnya, bertingkat lagi +0,5 cm | 7 |
| Pengebaban | Bab angka Romawi, subbab angka Arab, **maksimal 3 tingkat**; rincian pakai a, b, c → 1), 2), 3) → a), b), c) → (1), (2), (3) | 8, Lamp. 17 |
| Judul bab | KAPITAL, **tebal**, tanpa titik, tanpa garis bawah, **rata tengah**, nomor Romawi tanpa titik | 9 |
| Judul subbab | Kapital tiap awal kata *kecuali* kata hubung (dan, serta, oleh, dengan, untuk) & kata depan (di, ke, dari, pada); **tebal**; tanpa titik; rata kiri; jarak 2 spasi dari atas, 1 spasi ke paragraf bawah | 10 |
| Judul sub-subbab | Sama seperti subbab **tetapi TIDAK tebal**; jarak 1,5 spasi dari paragraf atas, 1 spasi ke bawah | 11 |
| Halaman baru | Setiap bab baru mulai halaman baru, termasuk Daftar Pustaka | 12 |
| Nomor halaman awal | Abstrak → Daftar Lampiran: i, ii, iii, … | 13 |
| Nomor halaman utama | Mulai bab Pendahuluan: 1, 2, 3, … | 14 |

**Penulisan judul bab: `I PENDAHULUAN`, bukan `BAB I PENDAHULUAN`.** Kata "BAB" tidak dipakai di PPKI v4 (Lampiran 11a/11b/17 dan contoh-contoh di dalamnya). Boleh menyebut "Bab III" dalam kalimat prosa sebagai rujukan, tapi bukan sebagai judulnya.

## 2. Tabel & gambar (Bab VI Ilustrasi)

- **Judul tabel di ATAS tabel; judul gambar di BAWAH gambar, rata tengah terhadap gambar.**
- Judul tabel/gambar adalah **frasa, bukan kalimat**, berdiri sendiri (bisa dipahami tanpa membaca teks), **hanya huruf pertama kapital** kecuali nama/istilah yang memang kapital, **tanpa titik akhir** kecuali ada keterangan tambahan.
- Nomor gambar tanpa titik, diikuti **dua ketukan** sebelum huruf pertama judul.
- Judul >1 baris: baris kedua lurus di bawah huruf pertama judul (hanging indent), 1 spasi.
- Tabel/gambar ditempatkan dekat tempat pertama kali **diacu**; setiap tabel & gambar **wajib dirujuk di teks sebelum muncul**.
- Garis tabel seperlunya; catatan kaki tabel TNR 10 pt, penanda huruf kecil superscript, urut abjad; baris "Sumber:" ditulis sebelum catatan kaki lain.
- Grafik: bentuk terbuka (tanpa garis batas atas & kanan), sumbu diberi nama + satuan.

## 3. Sitasi & Daftar Pustaka

- Sistem **nama-tahun (author–date)**, bukan numerik. Implementasi yang disarankan di naskah DOCX: **field Zotero/Mendeley + `ipb.csl`** — jangan mengetik sitasi sebagai teks biasa dan jangan mengubah gaya jadi `[1]`.
- Bentuk: 1 penulis `Syuaib (2017)`/`(Syuaib 2017)`; 2 penulis `Sutiawan dan Hernowo (2017)`; ≥3 penulis `Darusman et al. (2017)`; lembaga `(IPB 2017)`.
- **Paragraf yang memuat field sitasi tidak boleh ditulis-ulang utuh** (`word_replace_paragraph_text` merusak field) — sunting di tingkat kalimat/frasa. Lihat `docs/learned/docx-word-bridge.md`.
- Daftar Pustaka: urut abjad, mulai halaman baru.

## 4. Struktur naskah (Lampiran 11a — laporan akhir)

Bagian awal (nomor i, ii, iii): sampul → halaman judul → pernyataan & pelimpahan hak cipta → **ABSTRAK** (Indonesia) → **ABSTRACT** (Inggris) → halaman hak cipta → judul dalam → lembar pengesahan → **PRAKATA** → **DAFTAR ISI** → **DAFTAR TABEL** → **DAFTAR GAMBAR** → **DAFTAR LAMPIRAN**.

Tubuh tulisan (nomor 1, 2, 3):

```text
I   PENDAHULUAN        1.1 Latar Belakang · 1.2 Rumusan Masalah · 1.3 Tujuan ·
                       1.4 Manfaat · 1.5 Ruang Lingkup (opsional)
II  TINJAUAN PUSTAKA   (opsional)
III METODE             3.1 Waktu dan Tempat · 3.2 Alat dan Bahan ·
                       3.3 Prosedur Kerja · 3.4 Analisis Data
IV  HASIL DAN PEMBAHASAN   (terpisah atau digabung)
V   SIMPULAN DAN SARAN     5.1 Simpulan · 5.2 Saran
```

Bagian akhir: **DAFTAR PUSTAKA** → **LAMPIRAN** → **RIWAYAT HIDUP**.

Abstrak: satu halaman, **1 spasi**, tanpa *before/after*, tanpa rujukan/gambar/tabel; kata kunci maksimal 5, urut abjad (Lampiran 4a/4b).

## 5. Angka, satuan, dan istilah

Aturan PPKI yang beririsan dengan `gaya-penulisan.md` (keduanya harus dipatuhi):

- Ada spasi antara nilai numerik dan satuan (`180 mL`, `20 °C`); desimal pakai koma (`14,29`).
- Nama takson ilmiah miring, termasuk di kedua abstrak.
- Istilah asing dimiringkan; istilah yang sudah diserap dan baku di naskah jangan dimiringkan sepotong-sepotong — verifikasi kebiasaan naskah dulu.

## 6. Koreksi terhadap skill eksternal `ipb-ppki-v4`

Jika memakai skill eksternal `ipb-ppki-v4`, waspadai poin-poin berikut yang bertentangan dengan PPKI v4 resmi / workflow DOCX repo ini:

| Klaim skill | Fakta PPKI v4 / template ini |
|---|---|
| "Bibliography uses numeric citations [1], [2]" | **Salah** — PPKI v4 nama-tahun; naskah pakai Zotero + `ipb.csl`. |
| "Caption position: **top** for both figures and tables" | **Salah** — judul gambar di **bawah** gambar; hanya judul tabel di atas. |
| Judul bab "BAB I PENDAHULUAN" | **Salah** — PPKI v4 menulis `I PENDAHULUAN` tanpa kata "BAB". |
| Template/perintah LaTeX (`\chapter`, biblatex, Makefile) | Opsional jika tidak memakai LaTeX — template ini berfokus pada DOCX via MCP Word Bridge. |

## 7. Cara mengaudit format DOCX tanpa membuka Word

Naskah bisa diperiksa read-only lewat `python-docx` tanpa mengganggu sesi Word yang sedang terbuka — berguna untuk cek massal margin, gaya, dan posisi caption:
- `PYTHONIOENCODING=utf-8 python non-Technical/Dokumentasi/scripts/audit_format_ppki.py "<naskah.docx>"`
- `PYTHONIOENCODING=utf-8 python non-Technical/Dokumentasi/scripts/audit_format_ppki_caption.py "<naskah.docx>"`

Perubahan format yang berdampak ke naskah tetap tunduk `revisi/PROTOCOL.md`: tulis kontribusi ke `revisi/YYYY-MM-DD/`, **jangan** mengedit DOCX kanonik tanpa izin user.
