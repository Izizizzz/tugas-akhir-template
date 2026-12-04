# Orkestrasi Revisi Multi-Chat (Kumpul di Satu Folder → Merge di Akhir)

Bagian dari `AGENTS.md` §8. **Baca file ini sebelum menulis kontribusi revisi kalau task ini bagian dari revisi laporan yang dibahas paralel di beberapa chat/agent.**

Prinsip: **revisi laporan bisa dibahas paralel di banyak chat/agent, tapi hasilnya berkumpul di satu folder dan digabung di akhir lewat satu sesi merge.** JANGAN membuat docx paralel per chat (mis. `..._rev-metode.docx`, `..._rev2-bab3.docx`) — itu justru menciptakan pekerjaan merge manual yang mahal.

## 1. Satu base kanonik
- Ada **SATU** file laporan kanonik pada satu waktu. Base aktif dicatat di baris pertama `revisi/MERGE-LOG.md` (`BASE: <namafile.docx>`).
- Chat/agent **tidak mengedit langsung** file base. Setiap chat menaruh hasilnya sebagai **kontribusi terpisah** di folder `revisi/`. File base baru berubah HANYA saat sesi merge (§4), dengan izin user.
- Alasan teknis: file yang sedang dibuka Microsoft Word bisa terkunci eksklusif oleh OS (`docs/learned/docx-word-bridge.md`). Menulis berkas revisi terpisah per chat menghindari lock DAN konflik antar-chat sekaligus.

## 2. Struktur folder per tanggal revisi
- Kontribusi dikelompokkan per **folder tanggal**: `revisi/YYYY-MM-DD/` (mis. `revisi/2026-08-19/`). Semua revisi yang dibahas di tanggal itu berkumpul di satu folder.
- Di dalam folder tanggal:
  - `NOTES.md` — catatan revisi hari itu (markdown): konteks, keputusan lintas-bagian, apa yang sedang dikejar, referensi. Ini "kepala" folder yang dibaca sesi merge lebih dulu.
  - `<bagian>.md` — satu file kontribusi per bagian, dinamai isinya (mis. `tinjauan-pustaka.md`, `metode.md`). Satu chat = satu bagian = satu file. **Jangan menyentuh file kontribusi chat lain.**
  - `aset/` (opsional) — potongan gambar/tabel pendukung; rujuk path-nya dari file kontribusi.
- Ringkasnya:
  ```text
  revisi/
    PROTOCOL.md           # protokol ini
    MERGE-LOG.md          # base kanonik + indeks kontribusi (semua tanggal)
    _TEMPLATE.md          # template file kontribusi
    YYYY-MM-DD/
      NOTES.md            # catatan revisi tanggal ini
      tinjauan-pustaka.md
      metode.md
      aset/
    arsip/                # kontribusi yang sudah termerge (di-gitignore)
  ```

## 3. Template file kontribusi (WAJIB, supaya merge cepat & lossless)
Lihat `revisi/_TEMPLATE.md`:
```markdown
# Revisi: <Bagian, mis. Bab II Tinjauan Pustaka>
- Base: <namafile.docx yang jadi acuan saat menulis>
- Target: <lokasi persis di laporan — bab/sub-bab/tabel/persamaan>
- Status: draft | siap-merge

## Perubahan (konkret, bukan ringkasan kabur)
- <patch 1: kalimat/nilai LAMA → BARU, atau instruksi sisip/hapus yang tak ambigu>
- <patch 2 ...>

## Keputusan terbuka (butuh penulis)
- <hal yang belum bisa dipastikan; kalau tidak ada, tulis "tidak ada">

## Catatan untuk merge
- <konflik potensial dgn bagian lain, urutan penomoran yang bergeser, dsb.>
```
Aturan isi: perubahan harus **eksekutabel** — nilai lama→baru, atau instruksi sisip/hapus yang tak ambigu. Hindari "diperbaiki gaya bahasanya" tanpa teks konkret.

## 4. Papan koordinasi + sesi merge
- Sebelum sesi selesai, tiap chat **append 1 baris** ke `revisi/MERGE-LOG.md`:
  `- [YYYY-MM-DD HH:MM] <bagian> — <status> — file: revisi/YYYY-MM-DD/<bagian>.md — 1 baris ringkas`
- **Merge = satu sesi khusus.** User cukup bilang "merge". Sesi merge:
  1. Baca `revisi/MERGE-LOG.md` (base kanonik + daftar kontribusi).
  2. Baca semua file kontribusi `siap-merge`, kumpulkan `Keputusan terbuka` → tanyakan ke user sekaligus (pakai `AskUserQuestion`).
  3. Terapkan semua patch ke base kanonik → hasilkan SATU docx final; resolusi penomoran/persamaan/rujukan silang dilakukan di sini.
  4. Verifikasi (buka docx, cek part/persamaan/caption utuh) lalu catat ke `PROGRESS.md`.
  5. Arsipkan file kontribusi yang sudah termerge ke `revisi/arsip/` dan update `BASE:` di MERGE-LOG.
- Selalu kunci SATU base DOCX dan satu artefak sumber teknis sebelum memulai gelombang revisi baru agar tidak terjadi divergensi versi.
