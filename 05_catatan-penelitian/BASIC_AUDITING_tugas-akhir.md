# Alur Kerja Dasar: Audit & Perbaikan Naskah TA lewat MCP Word Bridge

Pola kerja berbasis bukti untuk: mengaudit satu sub-bab, menerapkan perbaikan ke dokumen Word yang hidup, lalu memverifikasinya. Baca ini **sebelum** menyentuh `.docx` mana pun.

Terkait: `revisi/PROTOCOL.md` (orkestrasi multi-chat), `AGENTS.md` §8, `docs/learned/docx-word-bridge.md`.

Prinsip induk: **buktikan dulu, baru ubah.** Hampir semua kerusakan mahal di naskah berasal dari mengerjakan asumsi yang tidak diverifikasi — bukan dari kesalahan menulis.

---

## Fase 0 — Kunci ground truth (JANGAN dilewati)

Jika naskah disunting penulis **sambil** agen bekerja, audit yang berdiri di atas berkas usang akan menghasilkan temuan yang sudah tidak berlaku saat dilaporkan.

1. **Pilih instance yang benar.**
   `word_list_instances` → `word_select_instance`. Kalau lebih dari satu instance tersambung, semua tool dokumen dapat menolak jalan.
   **`documentUrl` di registri bisa basi** setelah Save As — ia merekam path saat taskpane menyambung, bukan path sekarang. Yang menentukan adalah `word_get_document_properties.path`.

2. **Samakan disk dengan memori Word.** Bandingkan `lastSaveTime` dengan mtime berkas. Kalau beda → `word_save` dulu. Analisis berbasis berkas **haram** dijalankan sebelum ini.

3. **Beri jeda ±5 detik sesudah `word_save`** sebelum membaca berkas. Word menulis asinkron; membaca terlalu cepat memberi hasil lama yang tampak meyakinkan.

4. **Cek silang jumlah paragraf.** `word_get_word_count.paragraphs` (Word) vs jumlah `w:p` di `word/document.xml`. Selisih normal berasal dari paragraf dalam textbox; jika menyimpang dari selisih normal dokumen Anda → masih ada suntingan tak tersimpan.

5. **Cadangan `cp` dari disk BUKAN titik pulih** untuk pekerjaan yang masih di memori Word. Katakan ini terang-terangan waktu melaporkan cadangan.

---

## Fase 1 — Audit (read-only)

Ekstrak `word/document.xml` dan analisis dengan skrip, **jangan** dengan puluhan panggilan MCP. Dari XML kita dapat teks, gaya paragraf, perataan, gambar, **dan format run-level (miring/tebal)** sekaligus — gratis dan presisi.

`word_get_font_info` intensif/paralel dapat **meruntuhkan WebSocket** (`Transport closed`). Kalau format bisa dibaca dari berkas, jangan tanya Word.

Lensa yang terbukti berguna:

| Lensa | Cara mendeteksi |
|---|---|
| Rujukan silang basi | tiap `Gambar N`/`Tabel N` di prosa vs caption tepat di bawahnya |
| Huruf miring tidak konsisten | topeng miring per karakter → tabel istilah: berapa miring vs tegak |
| Istilah tidak seragam | grup varian (`client`/`klien`, `Host`/`host`, kapitalisasi kode) |
| Tipografi | kutip lurus vs tipografis, hubung vs tanda pisah, spasi menggantung, spasi ganda |
| Gaya paragraf | pembawa gambar, caption, paragraf kosong yatim |
| Redundansi | kemiripan kata isi (Jaccard) antar paragraf panjang |
| Placeholder | sisa `/PLACE HOLDER`, `/Request to agent`, `<...>` |

---

## Fase 2 — Rencana yang eksekutabel

**Jangkar teks, bukan indeks.** Indeks paragraf bergeser saat penulis menyunting. Tiap patch ditulis `LAMA → BARU` dengan jangkar yang **sudah diverifikasi unik 1× se-dokumen**.

**Periksa keseragaman format tiap jangkar.** `word_search_and_replace` **meratakan format seluruh rentang yang cocok**. Kalau jangkar memotong run miring, huruf miringnya hilang diam-diam — tanpa error. Dua penawar:
- pendekkan jangkar sampai seragam formatnya (cek dengan topeng miring), **atau**
- kalau perataan tak terhindarkan, jadikan pemulihan format sebagai butir tersendiri di fase format berikutnya.

**Bagi jadi tiga tingkat:**

| Tingkat | Isi | Boleh dikerjakan agen? |
|---|---|---|
| 1 — mekanis | nomor rujukan, huruf miring, tipografi, gaya paragraf | ya |
| 2 — redaksional ringan | istilah, kalimat yang teksnya sudah disediakan penuh | ya |
| 3 — keputusan penulis | isi baru, pemangkasan, pemindahan, kebijakan gaya | **tidak** — tanyakan |

**Simulasikan kering dulu.** Terapkan seluruh patch ke teks di memori, lalu cek apakah sasaran fase berikutnya masih terpetakan. Ini yang menangkap patch yang saling menabrak.

---

## Fase 3 — Terapkan

**Urutan wajib**, dengan `word_save` + turun-ulang di antara tiap fase:

```text
jangkar (pra-terbang) → patch teks → save → turunkan ULANG occurrence
  → pas format → save → ambil ULANG indeks → operasi berbasis indeks → save → verifikasi
```

**`word_batch` untuk operasi massal.** Eksekusi berurutan di sisi server, satu perjalanan, tanpa risiko paralel.

### Aturan `occurrence` (paling sering salah)

`word_format_text.occurrence` mengikuti **Word Find**: se-dokumen, **substring**, tanpa peduli besar-kecil huruf. Akibatnya token pendek seperti `role` cocok di dalam `memperoleh`, dan `cooldown` cocok di dalam `START_COOLDOWN_MS`. Menghitung dengan batas kata menghasilkan angka yang **meleset** dari yang dipakai Word.

Cara yang benar:
1. Hitung occurrence dengan semantik substring yang sama.
2. **Di bawah `TrackAll`, hitung atas teks "All Markup"** — teks terhapus pindah ke `w:delText` dan **masih dihitung Word Find**.
3. **Patok sasaran lewat posisi absolut** kata di dalam penanda konteks unik, **dan batasi kandidat pada rentang sub-bab** — kalau tidak, salinan teks caption di Daftar Gambar/Tabel ikut jadi kandidat.
4. Validasi silang ke `word_search` sebelum menerapkan format.

**Jangan pakai occurrence untuk token sangat pendek** (mis. 2 huruf seperti `si` yang muncul di dalam *sistem*, *presisi*, *posisi*). Serahkan ke manual.

---

## Fase 4 — Verifikasi

**Kirimkan skrip verifikasi sebagai bagian dari pekerjaan**, bukan pemeriksaan sekali pakai (lihat contoh skrip audit di `non-Technical/Dokumentasi/scripts/`).

Yang wajib dicetak di header tiap pemeriksaan: nama berkas, jumlah paragraf, **mtime + SHA**, jumlah tanda paragraf bertanda hapus terlacak. Kalau angka ini tidak berubah sesudah `word_save`, berarti masih membaca berkas usang.

Sesudah pas format, **buktikan tidak ada kerusakan sampingan**: pindai seluruh rentang untuk kata fungsi Indonesia yang ikut termiringkan (`dan`, `atau`, `yang`, `untuk`, `pada`, …).

---

## Jebakan MCP Word Bridge

| Hal | Kenyataan |
|---|---|
| `insertTable` / `insertOoxml` / `insertHtml` | `body.insert*(…, 'Start'\|'End')` — **hanya awal/akhir badan dokumen**. Tidak bisa menyisipkan tabel di tengah. |
| Medan (`SEQ`, `REF`) | **tidak ada** tool penyisip medan di banyak versi bridge. Caption ber-medan sebaiknya dibuat di Word (*References → Insert Caption*). |
| `word_delete_paragraph` di bawah `TrackAll` | tanda paragraf ditandai hapus, paragraf **tetap ada**; balasan "cleared but not removed" itu normal. |
| Indeks paragraf | Word **mengecualikan** tanda paragraf bertanda hapus; XML memasukkannya. Jangan samakan begitu saja — buktikan dengan probe. |
| `word_get_tracked_changes` | bisa melaporkan jumlah parsial/0 palsu untuk `w:del`. Jangan jadikan satu-satunya bukti; baca `w:ins`/`w:del` dari XML. |
| `Ctrl+A` + `F9` | tidak ada tool pemutakhir medan — harus penulis yang menekan di Word. |

---

## Penomoran caption & rujukan silang

Jika caption memakai medan `SEQ` (menomori ulang sendiri), tetapi rujukan `Gambar N`/`Tabel N` di prosa berupa **teks mati** (bukan `REF _Ref`):
1. Satu gambar/tabel disisipkan → seluruh caption sesudahnya bergeser → **semua rujukan prosa jadi basi sekaligus**.
2. **Caption hasil salin membawa medan `SEQ` dengan hasil cache lama** → muncul dua caption bernomor sama sampai `F9` ditekan.
3. **Caption "(lanjutan)" dengan `SEQ Tabel \* ARABIC` akan MENAMBAH nomor** saat `F9` → seluruh tabel sesudahnya bergeser +1. Continuation harus `SEQ Tabel \c` (mengulang nomor sebelumnya) **atau** teks biasa.
4. `TOC \a "Tabel"` mengumpulkan **berdasarkan medan `SEQ`**, bukan gaya. Caption bernomor ketikan tangan tidak masuk Daftar Tabel; caption "(lanjutan)" ber-medan masuk ganda.

**Aturan kerja:**
- **Betulkan penomoran PALING AKHIR**, sesudah seluruh penyisipan gambar/tabel selesai **dan** penulis menekan `Ctrl+A` + `F9`.
- Sebelum menyatakan "rujukan sudah benar", **cek dulu ada tidaknya nomor caption ganda**.
- Jangan pernah mengetik nomor caption secara manual.

---

## Aturan isi

- **Jangan mengarang fakta teknis.** Nama fungsi, field, payload, nilai parameter: ambil dari sumber kode/data aktual di repositori (`Technical/`, `RESEARCH.md`, atau sumber primer terverifikasi), lalu **sebutkan sumbernya** di laporan.
- Kalau isi tidak bisa diverifikasi, **tahan butirnya dan tanyakan**. Lebih baik satu butir tertunda daripada satu kalimat karangan lolos ke naskah.
- Placeholder `/Request to agent …/` **bukan** izin menebak isinya.

---

## Sikap terhadap laporan agen lain

Hasil sub-agen **diverifikasi, bukan diterima**. Selalu cek ulang: jumlah yang diklaim, SHA berkas, dan atribusi perubahan (bedakan lewat timestamp `w:ins`/`w:del`).

---

## Pelaporan

Ke `revisi/YYYY-MM-DD/` sesuai `revisi/PROTOCOL.md`:
- keluaran verifikator **apa adanya**, termasuk yang masih gagal;
- daftar butir yang **ditahan** menunggu penulis, supaya sesi merge tidak mengira selesai;
- SHA-256 berkas sesudah pekerjaan;
- satu baris di `revisi/MERGE-LOG.md`.

Tanpa commit, tanpa push, kecuali diminta.

---

## Checklist ringkas

```text
[ ] word_select_instance + cek .path (bukan documentUrl registri)
[ ] lastSaveTime == mtime? kalau tidak: word_save, tunggu 5 detik
[ ] jumlah paragraf Word == XML (+ textbox)?
[ ] audit read-only dari XML (teks + gaya + format sekaligus)
[ ] tiap jangkar LAMA unik 1x se-dokumen
[ ] tiap jangkar seragam formatnya (atau pemulihan format dijadwalkan)
[ ] ada nomor caption ganda? kalau ya, penomoran BELUM stabil
[ ] simulasi kering kumulatif lolos
[ ] terapkan per fase, save + turun-ulang di antaranya
[ ] verifikasi + pindai kerusakan sampingan
[ ] butir Tingkat 3 ditahan dan ditanyakan, bukan ditebak
[ ] laporan + baris MERGE-LOG
```
