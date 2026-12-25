# Protokol Anotasi NER Keluhan Penipuan Online (untuk penulis)

**Versi**: v0.5 (DRAF, **belum dikunci**) | **Tanggal**: 10 Desember 2026
**Program Studi**: Teknik Informatika S2, Universitas Hasanuddin
**Dokumen induk**: `DRAF/RENCANA_TESIS/RENCANA_SINGKAT_TESIS.md` rev8.6 (jika berbeda dengan set ini, dokumen induk menang, kecuali pada butir yang ditandai usulan, lihat `PROTOKOL_ANOTASI.md` Bagian 0.2)

**Isi berkas ini**: status keputusan, prosedur anotasi oleh AI, pengukuran kualitas, pengendalian versi, dan log. Berkas ini **tidak** diberikan kepada anotator AI.

**Peta berkas.** Penomoran bagian dipertahankan di seluruh set. Rujukan "Bagian N" tanpa nama berkas menunjuk set ini; "dokumen induk" menunjuk `DRAF/RENCANA_TESIS/RENCANA_SINGKAT_TESIS.md`.

| Berkas | Isi | Pembaca | Masuk instruksi AI? |
|---|---|---|---|
| `PANDUAN_ANOTASI.md` | Bagian 1 sampai 8 dan Lampiran A: aturan penandaan | Anotator AI; dosen sebagai rujukan | **Ya**, seluruh isi berkas |
| `PROTOKOL_ANOTASI.md` | Bagian 0, 9, 11, 12, 13 dan Rujukan: keputusan, prosedur, pengukuran, versi | Penulis | Tidak |
| `PANDUAN_DOSEN.md` | Lembar ringkas dan Bagian 10: cara memeriksa label | Dosen | Tidak |

Aturan hanya ditulis lengkap di `PANDUAN_ANOTASI.md`. Lembar ringkas dosen merujuk nomor bagian dan tidak menyalin aturan.

---

## Daftar Isi

0. Status dokumen, keputusan terbuka, dan temuan pada dokumen induk
9. Prosedur anotasi oleh AI (untuk penulis)
11. Pengukuran kualitas
12. Pengendalian versi dan pencegahan kebocoran
13. Log perubahan dan putusan kasus
- Rujukan

---

## 0. Status dokumen, keputusan terbuka, dan temuan pada dokumen induk

### 0.1 Peta berkas

Lihat tabel "Peta berkas" di bagian atas berkas ini. Satu aturan, satu tempat: aturan penandaan hanya ditulis lengkap di `PANDUAN_ANOTASI.md`, supaya yang dibaca dosen identik dengan yang diberikan kepada AI. Jangan menyalin aturan ke berkas lain, karena salinan akan menyimpang.

### 0.2 Keputusan

**Ditetapkan oleh dokumen induk** (dipakai apa adanya):

| ID | Keputusan | Sumber dokumen induk |
|---|---|---|
| T1 | Lima tipe entitas: PELAKU, NOMINAL, PLATFORM, MODUS, OBJEK | Bagian 1 |
| T2 | Tumpukan terbatas: PLATFORM di dalam PELAKU, NOMINAL di dalam MODUS | Bagian 1, Lampiran A.5 |
| T3 | PELAKU mencakup bentuk deskriptif dan pengenal | Lampiran A.5 |
| T4 | Anotasi per dokumen; teks tidak dinormalkan | Lampiran A.5, Bagian 8 |
| T5 | Target MODUS 2 sampai 5 kata (batas keras 8); PELAKU berupa frasa nomina | Bagian 3.8 (rev8.3; rev8.2: "sekitar 5 kata; tanpa kata kerja") |
| T6 | Pilot anotasi ganda, diukur sebelum eksperimen utama; ukuran 1.000 dokumen (rev8.6, lihat KP-08) | Lampiran A.5, Bagian 8 |
| T7 | Label AI hanya label awal; seluruh data uji diperiksa manusia, data latih diperiksa pada sampel acak dan sisanya berlabel perak; kesepakatan diukur | Bagian 11 (diselaraskan pada rev8.6 dengan `PANDUAN_DOSEN.md` 10.2) |
| T8 | Metrik utama F1 *micro strict span* | Bagian 4.4 |
| T9 | Pembagian data per kelompok duplikat, stratifikasi sumber; data uji tidak disentuh sebelum susunan dikunci | Bagian 8 |

**Usulan yang membutuhkan keputusan penulis dan dosen.** Semua isi Bagian 3 sampai 5 di `PANDUAN_ANOTASI.md` yang bergantung pada butir ini berstatus usulan sampai kolom Status berisi DISETUJUI.

| ID | Isu | Usulan (rujukan ke `PANDUAN_ANOTASI.md`) | Dampak bila berubah | Status |
|---|---|---|---|---|
| KP-01 | **OBJEK tidak didefinisikan** di dokumen induk rev8.2; v0.3 memuat usulan penyempitan | Bagian 3.5: uji tiga pertanyaan (dapat dijual atau dipesan terpisah; jenis, merek, atau model disebut; disebut sebagai benda yang ditawarkan, dipesan, dijanjikan, atau dibeli dalam peristiwa yang diceritakan). Istilah uang umum, kata benda generik, dan tema penipuan (`investasi`, `pinjaman`, `lowongan kerja`) bukan OBJEK. Sejak v0.5: barang pengganti yang diterima korban bukan OBJEK; kemunculan ulang barang yang dibeli tetap ditandai; akun atau langganan digital menjadi OBJEK bila jenisnya disebut dan PLATFORM bila hanya nama layanan. Uji awal oleh dua sub-agen lolos (9.1 butir 6) | Mengubah jumlah dan batas OBJEK; label awal 254 OBJEK pada 1.000 dokumen X (Lampiran A.5 dokumen induk) memakai pola lain dan tidak sebanding lagi | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-02 | PELAKU "tanpa kata kerja" (Bagian 3.8 dokumen induk) bertentangan dengan contoh yang berisi kata kerja (lihat 0.3) | Rentang PELAKU berupa frasa nomina; kata isyarat penyamar di luar rentang; dua rujukan pelaku dalam satu kalimat menjadi dua rentang | Contoh di Bagian 7 dokumen induk disesuaikan pada rev8.3 (lihat 0.4) | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-03 | Cakupan PLATFORM | Termasuk *marketplace*, media sosial dan pesan, dompet digital, bank, pinjaman daring, transportasi daring, dan *game*. Institusi yang bukan layanan digital (kepolisian, dinas) tidak pernah PLATFORM | Jumlah PLATFORM dan jumlah tumpukan | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-04 | Nama aplikasi yang diulas (muncul di 47% ulasan Play Store, Lampiran A.5 dokumen induk) | Tetap PLATFORM bila disebut di teks | Dominasi PLATFORM di Play Store; subset varian ejaan | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-05 | Cakupan NOMINAL | Semua ungkapan jumlah uang, apa pun perannya (kerugian, harga, biaya, tawaran) | Jumlah NOMINAL; subset nominal informal | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-06 | Panjang MODUS | Target 2 sampai 5 kata; batas keras 8 kata; ditinjau setelah pilot | Rata-rata panjang rentang MODUS | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-07 | Tumpukan di luar dua pola | Tahap PILOT merekam dengan penanda; tahap PRODUKSI dikunci pada dua pola | Angka tumpang tindih sejati (Bagian 3.6 dokumen induk) bisa terukur atau bias | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-08 | Satuan pilot: dokumen induk menulis "per dokumen" dan "300 sampai 500 kalimat" | **Keputusan penulis 10 Desember 2026: 1.000 dokumen** (500 Play Store, 500 X), diambil dari atas `KONFIGURASI/SAMPEL/URUTAN_PILOT_V1.json`; sebelumnya diusulkan 300 sampai 500. Satuan **dokumen**, kira-kira setengah Play Store dan setengah X, acak berstrata sumber dan kategori utama, diambil hanya dari data bukan uji | Ukuran dan komposisi pilot | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-09 | Atribut tambahan PLATFORM | `varian` dan `kanonik` (Bagian 8), hanya untuk analisis subset | Kemampuan menghitung F1 subset varian ejaan (H2) | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-10 | Bidang yang diberikan ke AI | Hanya `doc_id` dan `nerText`. `source` (sejak v0.4), `evidence`, `kw_hits`, `tierDetail`, `primaryCategory`, `categories`, `victimRelation` **tidak** diberikan | Risiko sirkularitas (Lampiran A.3 dokumen induk); label yang tidak dapat diputuskan dari teks, padahal model hanya membaca teks (prinsip 1.4 butir 7 `PANDUAN_ANOTASI.md`) | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-11 | Ambang penerimaan kesepakatan | F1 *strict* per tipe minimal 0,80 untuk lulus, 0,67 sampai di bawah 0,80 lulus bersyarat, di bawah 0,67 gagal; rincian dan dasar di 11.5 | Kriteria lulus pilot | DISETUJUI PENULIS (10 Desember 2026, sebelum pilot); dosen mengonfirmasi atau mengubah sebelum F1 pertama dihitung (9.1 butir 5) |
| KP-12 | Alat anotasi untuk dosen | Dipilih penulis. Syarat: mendukung rentang bertumpuk dan impor label awal. Label Studio, doccano, dan INCEpTION adalah kandidat yang **belum diuji** dalam penyusunan panduan ini; periksa dulu dukungan rentang bertumpuk | Cara dosen bekerja | TERBUKA: belum ada usulan; diputuskan penulis bersama dosen sebelum pemeriksaan label oleh dosen |
| KP-13 | Persona yang hanya nama platform (`menyamar sebagai OVO`) | PLATFORM saja, tanpa PELAKU (Bagian 3.1 dan 5.15), karena rentang identik dua tipe tidak diizinkan pada PRODUKSI | Pola ini cocok pada 91 dokumen (79 Play Store, 12 X) menurut `AUDIT_PANDUAN_DATA.py`; PELAKU akan kurang terhitung pada dokumen peniruan platform. Alternatif: izinkan pola ketiga (PLATFORM identik PELAKU) | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-14 | Awalan *di-/ke-/dr-* menempel pada nama platform (`dishopeepay`) | Rentang PLATFORM dimulai setelah awalan (Bagian 2.4) | 44 dokumen Play Store menurut pola; menyimpang dari aturan batas kata biasa, sehingga tokenisasi *subword* dan penyelarasan rentang ke token perlu diuji | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |
| KP-15 | Angka tanpa satuan setelah kata transaksi (`dp 400`) | NOMINAL dengan `RAGU_ADA` (Bagian 3.2 butir 6) | 16 dokumen menurut pola (6 Play Store, 10 X); jumlah NOMINAL informal | DISETUJUI PENULIS (10 Desember 2026); menunggu dosen |

### 0.3 Temuan pada dokumen induk

Temuan ini ditulis langsung karena memengaruhi aturan anotasi.

| No | Temuan | Dampak |
|---|---|---|
| 1 | Pada rev8.2, Bagian 3.8 dokumen induk menyatakan PELAKU tanpa kata kerja. Namun contoh alur di Bagian 7 dokumen induk menandai *ngaku CS buka lapak* sebagai PELAKU, dan Lampiran A.5 dokumen induk menyebut *oknum yang mengaku CS*. Keduanya memuat kata kerja | Tanpa keputusan, dua anotator akan menarik batas berbeda. Usulan: KP-02 |
| 2 | Pada rev8.2, pilot ditulis "300 sampai 500 kalimat" padahal anotasi dilakukan per dokumen | KP-08 |
| 3 | Pada rev8.2, OBJEK disebut sebagai tipe kelima tetapi tidak didefinisikan di bagian mana pun, termasuk Lampiran A dokumen induk | KP-01. Ini butir paling mendesak, karena OBJEK adalah tipe paling subjektif |
| 4 | Berkas label awal 1.000 dokumen X (sumber angka 2.586 entitas dan 107 pasangan bertumpuk) tidak ada di repositori. Angka itu tidak dapat diperiksa ulang dari repo | Mohon berkas itu ditambahkan, atau angkanya ditandai belum terverifikasi. Definisi OBJEK dan PELAKU yang dipakai saat itu perlu dicatat. Sejak rev8.6, dokumen induk menandai angka 107 pasangan sebagai ilustrasi, bukan bukti |
| 5 | Dokumen induk di repo memakai "keluhan penipuan", sedangkan instruksi proyek dan nama folder memakai "kandidat korban" | Panduan memakai istilah netral **dokumen kandidat**. Sampai pelabelan V/W/T/O selesai, tidak ada dokumen yang disebut "korban terverifikasi" |


### 0.4 Penyelarasan dokumen induk (rev8.3 sampai rev8.6)

Permintaan penulis: panduan, dokumen induk, dan data harus saling cocok. Perubahan berikut dibuat pada `RENCANA_SINGKAT_TESIS.md`. Semuanya masih **menunggu persetujuan dosen**; bila ditolak, panduan dan dokumen induk dikembalikan bersama.

| No | Letak di dokumen induk | Sebelum | Sesudah | Alasan |
|---|---|---|---|---|
| 1 | Bagian 3.8, baris uraian panjang | "batas MODUS sekitar 5 kata; PELAKU tanpa kata kerja" | "target MODUS 2 sampai 5 kata dengan batas keras 8; PELAKU berupa frasa nomina, kata isyarat penyamar di luar rentang" | KP-02 dan KP-06 |
| 2 | Contoh alur, langkah 6 | "*ngaku CS buka lapak* → PELAKU" | "*CS buka lapak* → PELAKU" | *ngaku* adalah kata isyarat di luar rentang (KP-02) |
| 3 | Lampiran A.5, "Keputusan anotasi" | "300 sampai 500 kalimat" | "300 sampai 500 dokumen" | KP-08, anotasi per dokumen |
| 4 | Bagian 4.4, Batasan istilah | OBJEK tidak didefinisikan | Baris definisi OBJEK (rev8.3), disempitkan menjadi uji tiga pertanyaan pada rev8.4, ditandai usulan | KP-01 |
| 5 | Lampiran A.5, tabel | Tidak ada | Baris "Audit pola untuk panduan" yang menunjuk `AUDIT_PANDUAN_DATA.py`, berstatus hitungan pola | Kesesuaian data dengan panduan |
| 6 | Header | rev8.2 | rev8.3 | Pelacakan |
| 7 | Lampiran A.5, baris entitas bertumpuk | Angka OBJEK 254 tanpa catatan | Diberi catatan bahwa angka memakai pola OBJEK sebelum penyempitan | KP-01 |
| 8 | Bagian 3.1, 11, dan Lampiran A.5 (rev8.6) | 107 pasangan bertumpuk dipakai sebagai bukti | Ditandai ilustrasi karena dihitung dengan aturan sebelum v0.3; dasar kuantitatif EGP adalah pilot | KP-07, KP-13 |
| 9 | Bagian 7 dan Tahap 3 (rev8.6) | Leksikon memuat "singkatan umum seperti *tokped*, *wa*, *ig*" | Hanya sumber eksternal yang dapat diaudit, dibekukan dengan tanggal dan *hash* sebelum pembagian data | Mencegah kebocoran (12.6) |
| 10 | Lampiran A.1 (rev8.6) | Peran V/W/T/O tidak dinyatakan | V/W/T/O hanya mengukur ketepatan seleksi; dokumen bukan penipuan tetap di dataset | Selaras dengan `PANDUAN_ANOTASI.md` 5.5 |
| 11 | Bagian 4.4 (rev8.6) | OBJEK tanpa "dijanjikan"; `SAMA_RENTANG` tidak dibahas | Disamakan dengan `PANDUAN_ANOTASI.md` 3.5 dan 4.3 | KP-01, KP-07 |
| 12 | Tahap 3 (rev8.6) | Pembanding normalisasi dijanjikan di 4.5, tidak ada di tabel | Susunan A-Norm dengan aturan keputusan sebelum *run* | Konsistensi internal |
| 13 | Bagian 11, "Label dari AI?" (rev8.6) | "Setiap dokumen diperiksa anotator manusia" | Data uji diperiksa penuh; data latih sampel acak, sisanya berlabel perak | Selaras dengan T7 dan `PANDUAN_DOSEN.md` 10.2 |

Tidak ada angka hasil anotasi yang ditambahkan ke dokumen induk.
---


## 9. Prosedur anotasi oleh AI (untuk penulis)

### 9.1 Prasyarat, berurutan

1. Semua butir KP berstatus DISETUJUI PENULIS atau secara sadar diubah, dan panduan dinaikkan versinya. **Ketentuan (keputusan penulis, 10 Desember 2026):** pilot boleh berjalan dengan persetujuan penulis, karena pilot justru menguji usulan-usulan ini; persetujuan dosen wajib sebelum panduan dikunci menjadi v1.0 (12.1). Pengecualian: KP-11 (ambang) wajib dikonfirmasi dosen sebelum F1 pertama dihitung (butir 5), dan KP-12 (alat) sebelum dosen memeriksa label.
2. **Bekukan pembagian** latih, validasi, dan uji (benih acak dicatat, pembagian per kelompok duplikat `dup_group`, stratifikasi sumber). Pilot diambil hanya dari data **bukan uji**. Alasannya, aturan akan disetel dengan data pilot; bila dokumen pilot ikut menjadi data uji, itu kebocoran. **Status (10 Desember 2026): selesai.** `KONFIGURASI/SPLIT/SPLIT_V1.json` (`KODE/BEKUKAN_SPLIT.py`), sha256 peta `e85b26b3…`, benih 20261210, 70/15/15 menurut dokumen, stratifikasi sumber x `primaryCategory`, dibuat setelah Leksikon V3 beku. Play Store 2.473/529/529 dan X 1.750/376/375 (latih/validasi/uji). Urutan pilot dan 30 sampel OBJEK dibuat oleh `KODE/PILIH_SAMPEL.py` dari LATIH dan VALIDASI saja.
3. **Samarkan data pribadi** (nomor telepon, rekening, nama asli) dengan format setara, lalu jadikan teks tersamarkan itu satu-satunya teks yang dianotasi dan dilatihkan. Hitungan pola `EKSPERIMEN/KODE/AUDIT_PANDUAN_DATA.py` menemukan nomor telepon atau deret angka panjang (rekening) yang tampak pada 227 dari 2.501 dokumen X (9,1%) dan 0 dokumen Play Store; kolom `pii` menandai PHONE pada 180 dokumen X (seluruhnya sama dengan telepon yang tampak menurut pola), tetapi hanya menandai dan tidak menyamarkan teks; 45 dokumen memuat deret angka 9 digit atau lebih tanpa tanda PHONE (kemungkinan rekening, belum dipastikan). Karena itu kolom `pii` tidak boleh dijadikan satu-satunya dasar penyamaran. Lampiran A.5 dokumen induk juga mencatat teks X masih memuat nomor HP dan rekening asli, dan data dikirim ke layanan pihak ketiga. Posisi karakter hanya valid terhadap teks yang persis sama. **Status (10 Desember 2026): selesai.** Tahap 1 (`KODE/SAMARKAN_DATA_PRIBADI.py`) mengganti nomor telepon dan rekening dengan format setara tanpa mengubah panjang teks; tahap 2 (`KODE/SAMARKAN_NAMA_AKUN.py`) mengganti nama orang hasil tinjauan manual, akun `@userNNNNN`, surel, alamat, dan tanggal lahir dengan rekaan yang beragam. **Satu-satunya berkas sumber anotasi, latih, validasi, dan uji adalah `ULASAN_KORBAN_PENIPUAN_SAMAR_FINAL.jsonl`.** Kunci `SAMAR_KUNCI` dan daftar tinjauan `PRIBADI_LOKAL/` tidak disimpan di repo. Nama yang tidak didahului kata pengantar (misalnya *si tania*) belum tentu tertangkap; anotator menandainya dengan `DATA_PRIBADI_TERLIHAT` (`PANDUAN_ANOTASI.md` 5.12) dan dokumen itu disamarkan ulang sebelum dipakai. **Tahap 3 (25 Desember 2026, sesudah anotasi pilot):** `KODE/SAMARKAN_TAHAP3.py` mengganti nama orang dan akun yang lolos tahap 2 pada 60 dokumen pilot dan 1 dokumen lain, dengan rekaan sama panjang sehingga posisi label tidak bergeser. Sidik berkas sesudahnya ada di `HASIL/SAMAR_LOG_TAHAP3.json`; `berkas_sumber.sha256` di `SPLIT_V1.json` merujuk isi sebelum tahap 3, sedangkan peta pembagian tidak berubah. **Belum selesai:** dokumen di luar pilot masih memuat nama yang lolos dan wajib disamarkan sebelum dianotasi.
4. *(Dihapus pada v0.4 atas keputusan penulis, 10 Desember 2026.)* Pemeriksaan kebijakan penyimpanan data layanan AI tidak lagi menjadi prasyarat, karena teks yang dikirim ke AI sudah disamarkan (butir 3). Nomor butir dipertahankan agar rujukan butir 5 dan 6 tidak bergeser.
5. Tetapkan ambang penerimaan (KP-11) dan catat dengan tanggal **sebelum** pilot dijalankan. **Status (10 Desember 2026): ditetapkan penulis** (11.5), sebelum satu pun label pilot dibuat. Dosen mengonfirmasi atau mengubahnya sebelum dosen mulai melabeli dan sebelum F1 pertama dihitung. Perubahan oleh dosen dicatat dengan tanggal di 11.5 dan di log; perubahan setelah F1 pertama terlihat tidak diperbolehkan.
6. **Uji definisi OBJEK (KP-01)**: setelah pembagian data dibekukan (butir 2), ambil 30 dokumen acak dari data **latih** yang memuat kata beli, pesan, jual, atau tawar. Penulis dan satu orang lain menandai OBJEK dengan uji tiga pertanyaan (3.5), terpisah. Bandingkan, lalu perketat uji bila banyak yang berbeda. Sampel ini hanya menguji definisi: tidak diukur sebagai kesepakatan, tidak berasal dari data uji, dan **dikeluarkan dari sampel pilot** supaya kesepakatan pilot tidak terlalu bagus karena definisi disetel pada dokumen yang sama. **Status (10 Desember 2026): uji awal oleh dua sub-agen AI selesai** dalam tiga putaran (30 dokumen awal, lalu dua kali 30 dokumen baru dari LATIH di luar 1.000 dokumen pilot), lolos pada putaran 2 dengan kriteria yang ditetapkan sebelum uji. Dua sub-agen adalah model yang sama sehingga kesepakatannya cenderung terlalu tinggi; uji oleh penulis dan satu orang lain sebelum pilot **dilewati atas keputusan penulis (10 Desember 2026)**; sebagai gantinya, keandalan OBJEK antarmanusia diukur di pilot lewat dokumen yang dilabeli penulis dan dosen dari awal secara terpisah (Bagian 11.3, `PANDUAN_DOSEN.md` 10.2). Konsekuensi: bila F1 OBJEK antara penulis dan dosen di bawah ambang KP-11, definisi direvisi dan label OBJEK pada batch yang sudah dianotasi diulang. Di bab metode, uji oleh dua sub-agen ini disebut uji awal AI, bukan uji antaranotator. Ke-90 dokumen uji tercatat di `HASIL/UJI_DEFINISI_OBJEK/` dan tidak boleh masuk pilot bila ukuran pilot diperbesar.

### 9.2 Pemilihan pilot

| Parameter | Usulan |
|---|---|
| Jumlah | 1.000 dokumen (KP-08, keputusan penulis; menunggu dosen) |
| Komposisi | Kira-kira setengah Play Store dan setengah X; acak berstrata menurut sumber dan kategori utama; kategori kecil digabung |
| Benih acak | Dicatat |
| Asal | Hanya dari data bukan uji |
| Dokumen di luar topik | Hitungan kata kunci kasar menemukan 969 dari 2.501 dokumen X (38,7%) dan 751 dari 3.531 dokumen Play Store (21,3%) tanpa satu pun isyarat daring. Angka ini batas atas yang berisik dan **bukan** penilaian relevansi. Pilot tidak menyaring dokumen seperti itu supaya estimasi kepadatan entitas tidak bias; ketepatan seleksi tetap diukur terpisah lewat sampel cek V/W/T/O |
| Sasaran X | Dokumen X memiliki kepadatan entitas lebih tinggi menurut label awal AI (2.586 entitas per 1.000 dokumen), sehingga komposisi setengah demi setengah memberi cukup entitas per tipe |

### 9.3 Menjalankan AI

**Antarmuka (keputusan penulis, 21 Desember 2026, menggantikan keputusan 10 Desember 2026):** anotasi dijalankan lewat **aplikasi Google Antigravity** (bukan IDE atau CLI) dengan model Gemini yang dipilih penulis dan dicatat di `LOG_PROSES.jsonl`, mengikuti `KONFIGURASI/ANOTASI/LANGKAH_ANOTASI_ANTIGRAVITY.md` dan `PETUNJUK_ORKESTRATOR_ANTIGRAVITY.md`. Agen orkestrator tidak menganotasi; setiap dokumen dikerjakan satu sub-agen baru `ANOTATOR_NER` (`.agents/agents/ANOTATOR_NER.md`) yang hanya memiliki alat baca dan tulis berkas, tanpa perintah terminal, dan mewarisi model orkestrator. **Riwayat:** pilot pertama memakai Claude Sonnet 5.5 lewat Claude desktop sampai batch 12 (commit `5079501`), lalu dihentikan karena pemakaian kuota. Hasilnya dihapus dari versi terbaru repo atas keputusan penulis dan tetap tersimpan di riwayat Git pada commit itu; label tersebut tidak dipakai sebagai label AI utama. Pilot diulang dari batch 1 dengan panduan, templat, dan validator yang sama (v0.5). Keterbatasan yang wajib dilaporkan di bab metode: suhu dan parameter lain tidak dapat diatur di aplikasi, dan versi model hanya tercatat dari nama yang tampil, sehingga hasil tidak dapat diulang persis seperti lewat API. Uji awal definisi OBJEK (9.1 butir 6) memakai sub-agen Claude, bukan model yang menganotasi pilot.

1. **Satu dokumen per sub-agen.** Jangan menumpuk beberapa dokumen dalam satu sub-agen agar label tidak saling memengaruhi.
2. **Instruksi** = seluruh isi `PANDUAN_ANOTASI.md` apa adanya, di dalam templat, beserta nilai `tahap` dan `versi_panduan`.
3. **Masukan** = `doc_id` dan `nerText` tersamarkan, dirakit oleh `KODE/ANOTASI_BATCH.py` ke dalam `KONFIGURASI/ANOTASI/TEMPLAT_PROMPT.txt`. **Bidang lain tidak diberikan** (KP-10): `source` tidak diberikan karena label harus dapat diputuskan dari teks saja (prinsip 1.4 butir 7 `PANDUAN_ANOTASI.md`); `evidence` dan `kw_hits` memuat kata yang dipakai aturan seleksi dan akan menjadi jangkar bagi AI.
4. **Contoh (*few-shot*)** hanya dari Bagian 7 `PANDUAN_ANOTASI.md`.
5. **Catat per proses**: nama model yang tampil, antarmuka, tanggal dan waktu, hash SHA256 panduan dan templat, versi panduan, tahap, percobaan, dan hasil validator. `KODE/ANOTASI_BATCH.py` menulisnya otomatis ke `HASIL/ANOTASI/PILOT/LOG_PROSES.jsonl`. Suhu tidak dapat dicatat karena tidak dapat diatur (lihat keterbatasan di atas).
6. Jalankan validator (Bagian 8.3 `PANDUAN_ANOTASI.md`). Gagal: ulangi sekali. Masih gagal: tandai dokumen gagal.
7. **Opsional**: jalankan dua anotator AI dengan model atau pengaturan berbeda. Dokumen yang keduanya tidak sepakat diprioritaskan untuk pemeriksaan manusia. Ketidaksepakatan dipakai sebagai petunjuk **prioritas**, bukan sebagai penentu benar atau salah.

### 9.4 Larangan

1. Jangan menyetel instruksi atau panduan dengan melihat data uji.
2. Jangan mengubah panduan atau instruksi di tengah satu putaran tanpa menaikkan versi dan mengulang seluruh putaran.
3. Jangan memakai AI sebagai validator akhir. Validator akhir adalah manusia (T7).
4. Jangan menyebut dokumen kandidat sebagai "korban" sampai pelabelan V/W/T/O selesai.

---


## 11. Pengukuran kualitas

### 11.1 Ukuran utama

Kesepakatan antar dua penanda dihitung dengan **F1 *strict span*** pada pasangan, bukan kappa. Hripcsak dan Rothschild (2005) menunjukkan bahwa pada tugas yang tidak memiliki jumlah kasus negatif terdefinisi, kappa sulit dipakai, bahwa rata-rata F-measure antar pasangan penilai secara numerik sama dengan *positive specific agreement*, dan bahwa ukuran inilah yang tepat untuk reliabilitas pada studi semacam itu. Penandaan rentang teks diperlakukan sebagai kategori ini; alasannya adalah penalaran penyusun panduan, bukan klaim makalah: jumlah "bukan entitas" tidak terdefinisi karena bergantung pada cara teks dipotong.

Ketat (*strict*): rentang dan tipe harus sama persis.

### 11.2 Pasangan yang dibandingkan

| Pasangan | Untuk apa |
|---|---|
| Penulis dan dosen (pilot, dari awal) | Keandalan antarmanusia (K1 mengklaim "ukuran reliabilitas") |
| AI dan label akhir manusia (pilot dan sampel) | Mutu label awal AI |
| AI-1 dan AI-2 (opsional) | Dasar prioritas pemeriksaan |

### 11.3 Rincian wajib

| Rincian | Isi |
|---|---|
| Per tipe | F1 untuk lima tipe dipisah |
| Per sumber | Play Store dan X dipisah |
| Tiga tingkat kelonggaran, hanya sebagai diagnosis | (a) *strict*: rentang dan tipe sama; (b) tipe diabaikan: rentang sama; (c) batas longgar: tumpang tindih rentang. Selisih (a) dan (b) menunjukkan masalah definisi tipe; selisih (a) dan (c) menunjukkan masalah batas. Hanya (a) yang menjadi ukuran utama |
| Tingkat koreksi AI | Persentase entitas AI yang `UBAH_*` atau `HAPUS`; persentase entitas yang `TAMBAH`; per tipe |
| Tumpang tindih sejati | Proporsi entitas yang berada di dalam entitas lain, dan jumlah pasangan bersilang. Angka ini menjadi dasar kuantitatif dekoder berbasis rentang (Bagian 3.6 dokumen induk) dan menentukan perlunya memperluas istilah "bertumpuk" |
| Dampak aturan v0.2 | Jumlah dan proporsi: MODUS yang dipotong atau dibatalkan karena memuat PLATFORM, PELAKU, atau OBJEK (penanda `TUMPANG_LAIN` pada PILOT); dokumen persona hanya nama platform (KP-13); rentang dengan awalan menempel (KP-14); NOMINAL tanpa satuan (KP-15). Angka ini menentukan apakah aturan PRODUKSI dikunci atau direvisi |
| Interval kepercayaan | *Bootstrap* atas dokumen, 1.000 ulangan (seperti Lampiran A.1 dokumen induk) |

### 11.4 Perkiraan jumlah entitas pada pilot

Perkiraan kasar dengan mengekstrapolasi label awal AI pada 1.000 dokumen X (Lampiran A.5 dokumen induk), **bukan hasil anotasi**. Untuk 150 dokumen label ganda (11.5 butir 1): PELAKU sekitar 131, MODUS 78, NOMINAL 71, PLATFORM 70, OBJEK 38. Angka OBJEK memakai pola sebelum v0.3, sehingga jumlah sebenarnya hampir pasti lebih kecil dan bisa di bawah 30. Karena itu 11.5 butir 2 menetapkan aturan penambahan dokumen berdasarkan jumlah entitas, bukan berdasarkan nilai F1. Interval kepercayaan per tipe akan lebar, terutama OBJEK dan MODUS; laporkan intervalnya, jangan hanya titik. Angka Play Store dapat berbeda.

### 11.5 Ambang penerimaan (KP-11)

Ditetapkan penulis pada 10 Desember 2026, sebelum satu pun label pilot dibuat. Dosen mengonfirmasi atau mengubahnya sebelum F1 pertama dihitung (9.1 butir 5).

**Dasar angka.**

1. Untuk NER, F1 antara dua anotator setara dengan *positive specific agreement*, dan *kappa* mendekati nilai itu bila kasus negatif sangat banyak; F1 karena itu dipakai sebagai ukuran keandalan pada tugas penandaan frasa yang tidak punya jumlah kasus negatif yang jelas [Hripcsak dan Rothschild 2005, doi:10.1197/jamia.M1733].
2. Batas 0,80 dan 0,667 berasal dari Krippendorff (*Content Analysis*, edisi ke-2, 2004, Bab 11) untuk koefisien α: 0,80 sebagai syarat lazim, 0,667 sebagai batas terendah untuk kesimpulan sementara. Survei Artstein dan Poesio (2008, *Computational Linguistics* 34(4), doi:10.1162/coli.07-034-R2) membahas penerapannya di linguistik komputasional.
3. **Keterbatasan yang harus ditulis di tesis:** angka itu dirumuskan untuk α, bukan untuk F1, dan Reidsma dan Carletta (2008, *Computational Linguistics* 34(3), ACL Anthology J08-3001) menunjukkan bahwa 0,80 pun tidak menjamin data bebas masalah. Jadi angka ini konvensi yang dipinjam, bukan batas yang terbukti untuk skema ini. OntoNotes menargetkan kesepakatan 90% [Hovy dkk. 2006, ACL Anthology N06-2015], tetapi untuk anotasi yang lebih matang; angka itu tidak dipakai sebagai syarat di sini.

**Aturan.**

1. **Himpunan label ganda.** Batch pilot 001 sampai 006 (150 dokumen pertama dari `URUTAN_PILOT_V1.json`, sudah beku) dilabeli penulis dan dosen dari awal, terpisah, tanpa melihat label AI. Batch ini tetap dianotasi AI juga, supaya pasangan AI dan label akhir dapat dihitung pada dokumen yang sama.
2. **Jumlah entitas minimal.** Setiap tipe harus memiliki minimal 30 entitas pada label akhir himpunan ganda sebelum F1 dihitung. Bila kurang, tambahkan batch berikutnya (007, 008, dan seterusnya, maksimal sampai 300 dokumen) dan dilabeli ganda dengan cara yang sama. Hanya jumlah entitas yang dihitung pada tahap ini, bukan kesepakatan. Bila sampai 300 dokumen masih kurang dari 30, F1 tipe itu dilaporkan sebagai tidak dapat diputuskan, bukan lulus.
3. **Keputusan berdasarkan nilai titik**, dengan interval *bootstrap* 95% (1.000 ulangan atas dokumen) selalu dilaporkan di sampingnya.

| Ukuran | Ambang | Tindakan | Tanggal ditetapkan |
|---|---|---|---|
| F1 *strict* penulis dan dosen, per tipe | ≥ 0,80: lulus. 0,67 sampai < 0,80: lulus bersyarat. < 0,67: gagal | Lulus: aturan tipe itu dikunci untuk PRODUKSI. Lulus bersyarat: aturan tipe itu direvisi berdasarkan daftar beda, tanpa mengulang pilot penuh; revisi dicek pada putaran berikutnya. Gagal: aturan direvisi dan putaran diulang | 10 Desember 2026 |
| F1 *strict* AI dan label akhir, per tipe | ≥ 0,80 | Di bawah ambang: instruksi dan aturan untuk tipe itu direvisi, lalu batch berikutnya dianotasi ulang oleh AI dan diukur lagi. Data uji tetap diperiksa manusia penuh apa pun hasilnya | 10 Desember 2026 |
| Putaran ulang | Paling banyak dua putaran revisi | Setiap putaran memakai dokumen pilot **baru** yang belum pernah dipakai mengukur, bukan dokumen yang sama, supaya aturan tidak disetel pada dokumen yang diukur. Bila sesudah dua putaran tipe tertentu masih di bawah ambang, tipe itu tetap dipertahankan dan hasilnya dilaporkan apa adanya sebagai hasil negatif. Menghapus atau menggabung tipe hanya boleh sebagai perubahan skema yang dicatat dengan alasan, dan hasil sebelum perubahan tetap dilaporkan | 10 Desember 2026 |
| Kesepakatan keseluruhan (*micro* F1 lima tipe) | Dilaporkan, **bukan** dasar keputusan | Keputusan per tipe, karena PELAKU yang jumlahnya besar dapat menutupi OBJEK yang rendah | 10 Desember 2026 |

### 11.6 Pelaporan di tesis

1. Nyatakan bahwa data latih berlabel perak sebagian (keterbatasan, Bagian 10.2 tahap IV di `PANDUAN_DOSEN.md`).
2. Laporkan hasil negatif apa adanya, termasuk bila kesepakatan rendah pada tipe tertentu.
3. Tidak menyebut data "terbukti berkualitas" tanpa angka pada Bagian 11.3.
4. Tidak menyebut dokumen kandidat sebagai "korban" sebelum pelabelan V/W/T/O.

---


## 12. Pengendalian versi dan pencegahan kebocoran

| No | Aturan |
|---|---|
| 12.1 | **Versi**: `v0.x` draf; `v1.0` dikunci setelah pilot selesai dan KP-01 sampai KP-15 diputuskan. Setiap perubahan mencatat tanggal, alasan, dan dampaknya pada label di Bagian 13 |
| 12.2 | **Penguncian**: panduan dikunci **sebelum** anotasi penuh. Setelah v1.0, perubahan hanya berupa erata yang tidak mengubah label. Bila suatu perubahan akan mengubah label, buat versi baru dan anotasi ulang seluruh data yang terdampak |
| 12.3 | **Pilot bukan uji**: dokumen pilot tidak boleh masuk data uji. Pembagian dibekukan sebelum pilot (9.1) |
| 12.4 | **Tidak menyetel pada data uji**: dilarang melihat kesalahan pada data uji lalu merevisi aturan, instruksi, atau leksikon. Itu *leakage* dan *HARKing* |
| 12.5 | **Hipotesis dan ambang ditetapkan lebih dulu**: ambang 11.5 dan daftar subset F1 (varian ejaan nama, nominal informal, entitas bertumpuk, entitas di luar data latih, kata ambigu) ditetapkan sebelum melihat hasil model |
| 12.6 | **Leksikon beku V3 (10 Desember 2026, menggantikan V1 dan V2)**: `KONFIGURASI/LEKSIKON/LEKSIKON_TOLERAN_V3.json`, 301 entri dengan label risiko (198 NAMA_KHAS, 35 KATA_UMUM, 68 FRASA_UMUM), sha256 `5e352e75…`, dibangun oleh `KODE/BANGUN_LEKSIKON.py` dari Direktori LPBBTI OJK Juli 2026, 27 aplikasi Play Store, Daftar Peserta BI-FAST (BI, 24 September 2026), kode *channel* bank Xendit, aplikator transportasi daring dalam evaluasi Kemenhub, dan daftar kata KBBI edisi 3 (hanya untuk label risiko). *Game* dan PSE belum tercakup. Versi inilah yang dipakai; perubahan berikutnya wajib menjadi V4 **sebelum** pembagian data. **`kanonik` dan contoh varian bukan sumber leksikon**: Leksikon Toleran hanya dibangun dari sumber eksternal yang dapat diaudit dan dibekukan dengan tanggal dan *hash* berkas **sebelum pembagian data** (Bagian 7 dokumen induk). Atribut `kanonik` dan contoh varian di Lampiran A.5 `PANDUAN_ANOTASI.md` tidak boleh dipakai |
| 12.7 | **Anotasi ulang**: bila panduan naik versi sesudah anotasi penuh, seluruh label yang terdampak diulang dan hasil lama diarsipkan, tidak ditimpa |
| 12.8 | **Jejak**: catatan proses AI (9.3 butir 5) dan lembar putusan dosen disimpan bersama versi panduannya |

---


## 13. Log perubahan dan putusan kasus

### 13.1 Log perubahan

| Versi | Tanggal | Perubahan |
|---|---|---|
| v0.1 | 2 November 2026 | Draf awal. Semua usulan KP-01 sampai KP-12 belum diputuskan |
| v0.2 | 2 November 2026 | Uji terhadap korpus (`AUDIT_PANDUAN_DATA.py`). Koreksi: teman atau keluarga boleh menjadi PELAKU bila teks menyatakan ia menipu (sebelumnya selalu bukan PELAKU; 16 dokumen X berpola ini). Usulan baru: KP-13 persona hanya platform, KP-14 awalan menempel, KP-15 angka tanpa satuan. Aturan nomor telepon dan rekening (2.12). Contoh 14 sampai 17. Penjelasan 5.5 untuk dokumen luar topik. Dokumen induk diselaraskan ke rev8.3 (0.4) |
| v0.3 | 6 November 2026 | OBJEK disempitkan: uji tiga pertanyaan menggantikan kata "spesifik" (Bagian 3.5). Produk keuangan abstrak dan lowongan kerja bukan OBJEK. Uji 3 tidak mensyaratkan peristiwanya penipuan, supaya selaras dengan 5.5. Contoh 18 dan 19. Langkah uji definisi 30 dokumen (9.1 butir 6). Dokumen induk rev8.4 |
| v0.4 | 10 Desember 2026 | Penyelarasan empat berkas dengan dokumen induk rev8.6. `source` tidak lagi diberikan ke AI dan tidak boleh dipakai memutus kata ambigu (KP-10; `PANDUAN_ANOTASI.md` 1.4 butir 7, 3.3, 8.1). Dokumen bukan penipuan tetap masuk dataset; V/W/T/O hanya untuk sampel cek (5.5). T7 diselaraskan: data uji diperiksa penuh, data latih sampel. Rujukan KP diperluas sampai KP-15 (9.1, 12.1). *Split* SPLIT_V1 dibekukan (9.1 butir 2). Ukuran pilot 1.000 dokumen (KP-08). Anotasi lewat Claude desktop dengan sub-agen per dokumen (9.3). Repositori tetap publik atas keputusan penulis; data asli sebelum penyamaran masih ada di berkas lama dan riwayat Git. Aturan leksikon 12.6 diperketat. Prasyarat 9.1 butir 4 (kebijakan layanan AI) dihapus atas keputusan penulis. Penyamaran tahap 1 dan 2 selesai (9.1 butir 3). Leksikon V1, V2, lalu V3 dibekukan (12.6); V2 menambah label risiko entri, V3 menambah bank dan transportasi daring. Catatan: tanggal v0.3 di log ini (6 November) berbeda dengan kepala berkas v0.3 (2 November); tanggal yang benar belum dipastikan |
| v0.5 | 10 Desember 2026 | KP-01 sampai KP-10 dan KP-13 sampai KP-15 disetujui penulis; KP-11 dan KP-12 terbuka (KP-11 kemudian ditetapkan, lihat baris berikut); pilot boleh berjalan dengan persetujuan penulis (9.1 butir 1). Uji awal definisi OBJEK oleh dua sub-agen AI pada 30 dokumen (9.1 butir 6; bukan pengganti uji manusia) menemukan satu pola beda yang berulang: barang pengganti yang diterima korban. Aturan ditambahkan di `PANDUAN_ANOTASI.md` 3.5 (uji 3, kemunculan ulang, tabel Bukan OBJEK) dan contoh 20 dan 21. Putaran 1 (30 dokumen baru) menemukan pola kedua: akun atau langganan digital; aturan ditambahkan di tabel 3.5 dan contoh 22. Putaran 2 (30 dokumen baru) lolos kriteria yang ditetapkan sebelum uji: F1 *strict* antara dua anotator 0,923 (minimal 0,90), nol kesalahan posisi, dan tanpa pola beda berulang. Bukti di `HASIL/UJI_DEFINISI_OBJEK/`. |
| v0.5 (tambahan) | 10 Desember 2026 | KP-11 ditetapkan penulis sebelum pilot (11.5): F1 *strict* per tipe ≥ 0,80 lulus, 0,67 sampai < 0,80 lulus bersyarat, < 0,67 gagal; himpunan label ganda batch 001 sampai 006 (150 dokumen) dengan minimal 30 entitas per tipe; paling banyak dua putaran revisi pada dokumen baru. Dosen mengonfirmasi sebelum F1 pertama dihitung. 11.4 diselaraskan dengan pilot 1.000 dokumen. `PANDUAN_ANOTASI.md` tidak berubah, jadi instruksi AI tetap v0.5 |
| v0.5 (tambahan 2) | 21 Desember 2026 | Anotator pilot diganti dari Claude Sonnet 5.5 (Claude desktop) ke Gemini lewat aplikasi Antigravity karena pemakaian kuota (9.3). Label Claude batch 1 sampai 12 dihapus dari versi terbaru repo, tersimpan di riwayat Git pada commit `5079501`, dan tidak dipakai sebagai label AI utama. Pilot diulang dari batch 1. `PANDUAN_ANOTASI.md`, templat, dan validator tidak berubah |
| v0.5 (tambahan 3) | 25 Desember 2026 | Pemeriksaan V4 pada validator diselaraskan dengan `PANDUAN_ANOTASI.md` 2.2 (lambang mata uang selain `$` dan garis bawah di akhir nama akun), sesudah 40 batch selesai. Tiga dokumen GAGAL_FINAL (batch 19, 29, 33) diperiksa ulang dari keluaran AI percobaan 2 yang sama, tanpa anotasi ulang. Ini penyimpangan dari 9.3 butir 6 (dokumen gagal diperiksa manusia dari awal); ketiganya tetap wajib diperiksa manusia. Hasil validasi 997 label lain tidak berubah |
| v0.5 (tambahan 4) | 25 Desember 2026 | Penyamaran tahap 3 (9.1 butir 3): 77 entri daftar, 88 penggantian pada 61 dokumen, teks 71 entitas PELAKU ikut berubah. Posisi, tipe, dan penanda semua entitas tidak berubah, dan 1.000 label lolos validator. Keterbatasan: AI menganotasi teks sebelum tahap 3, jenis kelamin nama rekaan tidak dijaga, dan nama yang tidak tertangkap label PELAKU, pola pengantar, atau daftar nama umum masih mungkin tersisa. `PANDUAN_ANOTASI.md` tidak berubah |

### 13.2 Putusan kasus (diisi saat pilot)

| No | Kasus | Putusan | Aturan yang diubah | Versi | Tanggal |
|---|---|---|---|---|---|
| | | | | | |

---


## Rujukan

1. K. Fort and B. Sagot, "Influence of pre-annotation on POS-tagged corpus development," in *Proc. 4th Linguistic Annotation Workshop (LAW IV)*, Uppsala, Sweden, 2010, pp. 56–63. [Online]. Available: https://aclanthology.org/W10-1807/ (Temuan dibaca dari PDF ACL Anthology; halaman ACL Anthology tidak mencantumkan DOI, sehingga DOI tidak ditulis.)
2. G. Hripcsak and A. S. Rothschild, "Agreement, the F-measure, and reliability in information retrieval," *J. Am. Med. Inform. Assoc.*, vol. 12, no. 3, pp. 296–298, 2005, doi: 10.1197/jamia.M1733. (Metadata dan abstrak diperiksa lewat Europe PMC; teks lengkap belum dibaca.)
3. K. Krippendorff, *Content Analysis: An Introduction to Its Methodology*, 2nd ed. Thousand Oaks, CA, USA: Sage, 2004, ch. 11, pp. 211–256. (Batas 0,800 dan 0,667 dikutip dari sumber sekunder; halaman tepat batas itu belum diperiksa langsung di buku.)
4. R. Artstein and M. Poesio, "Inter-coder agreement for computational linguistics," *Comput. Linguist.*, vol. 34, no. 4, pp. 555–596, 2008, doi: 10.1162/coli.07-034-R2.
5. D. Reidsma and J. Carletta, "Reliability measurement without limits," *Comput. Linguist.*, vol. 34, no. 3, 2008. [Online]. Available: https://aclanthology.org/J08-3001/ (Halaman dan DOI belum diverifikasi.)
6. E. Hovy, M. Marcus, M. Palmer, L. Ramshaw, and R. Weischedel, "OntoNotes: The 90% solution," in *Proc. HLT-NAACL, Companion Volume: Short Papers*, New York, NY, USA, 2006, pp. 57–60. [Online]. Available: https://aclanthology.org/N06-2015/
