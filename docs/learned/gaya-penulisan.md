# Learned Rules — Gaya Penulisan & Taste Karya Ilmiah

Bagian dari `AGENTS.md` §9 (Learned Rules). Domain ini: **taste** penulisan laporan — register/nada, gagasan & wadah, kedalaman, ejaan/PUEBI, dan batas klaim ilmiah. Beda dari `akurasi-substansi.md` (soal *kebenaran* sitasi/klaim); ini soal *bagaimana* menuliskannya dengan lugas dan tepat. Format fisik (pias, fon, penomoran, posisi judul tabel/gambar) ada di `docs/agents/ppki-v4-format.md`.

## 1. Prinsip Dasar

- Kriteria utama penulisan ilmiah yang baik adalah **lugas**, runut, dan proporsional terhadap data.
- Append entri/preferensi gaya baru di file ini (bukan di `AGENTS.md`). Format: `- [YYYY-MM-DD] <aturan>`.

## 2. Kaidah Lintas-Bab

### 2.1 Register & Suara
- **Kalimat aktif diutamakan di atas pasif berpelaku samar** (*dilakukan, digunakan, dilaksanakan, diperoleh, ditunjukkan, dapat dilihat*). Ganti dengan subjek konkret nonpersonal: **penelitian ini, pengujian, sistem, perangkat, modul, Tabel n, Gambar n**. Contoh: *"Pengujian dilakukan dengan mengukur latensi"* → *"Pengujian mengukur latensi"*; *"Data ditunjukkan pada Tabel 8"* → *"Tabel 8 menyajikan data"*.
- **Pengecualian untuk bagian keterbatasan/kekurangan pengujian:** kalimat keterbatasan umumnya lebih tepat ditulis **pasif** (mis. *"Pengujian operasi berkelanjutan selama delapan jam belum dilakukan dan ditetapkan sebagai uji lanjutan"*).
- **Hindari kata ganti orang ("penulis"/"peneliti") sebagai subjek di batang tubuh Bab I–V** (gunakan hanya di **Prakata**).
- Pangkas kemubaziran (*dilakukan proses, merupakan suatu hal yang, dapat dikatakan bahwa*, *dimana* sebagai kata hubung, dan pleonasme seperti *naik ke atas*, *agar supaya*).
- Hindari penilaian diri yang berlebihan (*sangat krusial, sangat inovatif, terbukti sempurna*).

### 2.2 Gagasan & Wadah
- **Satu paragraf = satu gagasan pokok.** Jangan menyelipkan pernyataan kebaruan/usulan di ekor paragraf tinjauan literatur; pecah menjadi paragraf baru agar alurnya runut.
- **Wadah mengikuti bentuk isi:**
  - Enumerasi nilai/parameter yang setara → **Tabel**, lalu dirujuk dari prosa.
  - Beberapa hal setara yang cukup dinamai → **Butir bernomor** singkat dan padat (jangan jadikan mini-paragraf).
  - Satu gagasan yang perlu diurai → **Paragraf prosa** dengan gagasan pokok yang jelas.
- **Satu konsep, satu tabel.** Tabel parameter/definisi tinggal di **Metode**; Hasil merujuknya tanpa menduplikasi tabel yang sama (kecuali tabel perbandingan sebelum–sesudah dengan data uji baru).
- Kalimat >35 kata atau beranak kalimat terlalu panjang → pecah agar mudah dibaca. Konektor sebab-akibat (*sehingga, namun, oleh karena itu*) hanya dipakai jika hubungan sebab-akibatnya nyata.

### 2.3 Kedalaman: Fokus pada Kepemilikan & Ranah Penelitian
- **Uji kepemilikan:** spesifikasi rancangan sendiri boleh dijelaskan rinci, sedangkan teori/standar umum bidang lain diringkas seperlunya dengan rujukan.
- **Uji ranah:** bahas domain pendukung secukupnya untuk mengantar masalah, lalu arahkan kembali ke fokus utama penelitian.

### 2.4 Ejaan, PUEBI/EYD V & Konsistensi Istilah
Acuan: **PUEBI / EYD Edisi V**, **KBBI**, dan konvensi PPKI IPB v4.

- Kata tidak baku → padanan KBBI: *praktek→praktik, analisa→analisis, sistim→sistem, resiko→risiko, teoritis→teoretis, ijin→izin, nafas→napas, handal→andal, connector→konektor, adapter→adaptor*.
- `di`/`ke` sebagai kata depan ditulis terpisah (*di lapangan*); sebagai awalan serangkai (*dilakukan*).
- Bentuk terikat `antar-`/`non-`/`sub-` dirangkai (*antarperangkat, nonkomersial, subbab, subbagian*) jika diikuti kata dasar bahasa Indonesia.
- Seragamkan penggunaan tanda kutip (lurus `"` atau tipografis `“ ”` — jangan dicampur) dan hindari *em-dash* (`—`) berlebihan jika preferensi naskah memakai koma/titik.
- Istilah asing dimiringkan; nama takson ilmiah wajib miring (*Genus species* / *spp.*), termasuk di abstrak Indonesia dan Inggris. Istilah yang sudah diserap baku ke KBBI tidak perlu dimiringkan.
- Satu konsep = satu ejaan di seluruh naskah (mis. konsisten memilih *purwarupa* atau *prototipe*, *nirkabel* atau *wireless*).
- Angka & satuan: desimal pakai **koma** (`14,29`); spasi antara angka dan satuan (`180 mL`, `31 m`, `5 s`); rentang pakai **en dash** (`31–50`); persen rapat (`80%`).

## 3. Peran & Kaidah per Bab

| Bab | Kaidah khas |
|---|---|
| **Pendahuluan** | Satu gagasan per paragraf; pisahkan tinjauan masalah dengan pernyataan tujuan/kebaruan. |
| **Tinjauan Pustaka** | Setiap argumen wajib bersandar pada sitasi terverifikasi. Pola efektif: definisi → penerapan pada domain → perbandingan/celah. |
| **Metode** | Menyatakan rancangan dan prosedur sebagaimana dirancang/dijalankan. Hindari menempatkan keluhan/kekurangan desain di sini. Enumerasi parameter → tabel. |
| **Hasil dan Pembahasan** | Kalimat pembuka langsung menamai objek/data yang diuji. Pembahasan menginterpretasikan angka, membandingkan dengan literatur, dan menyebut batas validitas data. |
| **Simpulan dan Saran** | Simpulan menjawab langsung tujuan penelitian (Bab I) berdasarkan data Bab IV. Saran menindaklanjuti batas penelitian secara konstruktif. |
| **Abstrak** | Kompresi ringkas Bab I–V dalam satu paragraf sesuai batas kata PPKI v4 (Lampiran 4a/4b), 1 spasi, tanpa rujukan/gambar/tabel. |
| **Prakata** | Tempat yang sah untuk menggunakan kata ganti "penulis" dan suara personal. |

## 4. Batas Klaim & Framing Ilmiah

- **Jangan melebih-lebihkan klaim (*no overclaim*).** Kata seperti *membuktikan, menjamin, efektif 100%, tervalidasi penuh* hanya boleh dipakai jika data eksperimen benar-benar mengujinya secara langsung.
- Jangan menyiratkan angka parameter internal atau hasil asumsi sebagai standar industri/literatur eksternal.
- Jika suatu klaim tidak memiliki data uji atau sumber pustaka terindeks setelah ditelusuri, **hapus atau perlunak** agar sepadan dengan bukti yang ada.
- Kalimat pembatas klaim sebaiknya ditempatkan di **Hasil dan Pembahasan** atau **Simpulan**, bukan di **Metode**.

## 5. Alat Diagnosis Kuantitatif (Opsional)

Untuk memeriksa kepadatan kalimat, jumlah kata per kalimat, dan frekuensi pola pasif/konektor secara read-only pada naskah DOCX:

```bash
PYTHONIOENCODING=utf-8 python non-Technical/Dokumentasi/scripts/profil_gaya.py "<naskah.docx>"
```

Gunakan angka statistik hanya sebagai alat bantu menemukan kandidat kalimat untuk ditinjau, **bukan** sebagai kuota mekanis.

## 6. Mekanik Edit Terkait Gaya

- **Paragraf yang mengandung field sitasi Zotero/Mendeley tidak boleh ditulis ulang utuh** lewat `word_replace_paragraph_text`. Sunting di tingkat frasa agar field sitasi tidak rusak (`docs/learned/docx-word-bridge.md`).
- Caption bernomor adalah field `SEQ`; jangan menimpa nomor field secara manual.
