# Pesan Pembuka untuk Agen Antigravity

Salin seluruh teks di dalam kotak sebagai **pesan pertama di setiap percakapan baru** di aplikasi Antigravity. Isi nama model dan nomor batch sebelum mengirim.

```
Kamu adalah orkestrator anotasi pilot NER untuk repo ini.

Model yang kupakai: <NAMA MODEL PERSIS SEPERTI DI PEMILIH MODEL>

1. Jalankan git pull, lalu baca EKSPERIMEN/KONFIGURASI/ANOTASI/PETUNJUK_ORKESTRATOR_ANTIGRAVITY.md dan ikuti persis.
2. Kamu tidak menganotasi sendiri. Setiap dokumen dikerjakan satu sub-agen baru ANOTATOR_NER dengan pesan pembuka persis dari petunjuk itu.
3. Jangan membuka folder DRAF/, data UJI, atau KONFIGURASI/SPLIT/. Jangan menganalisis, meringkas, atau menampilkan isi label.
4. Jangan mengubah panduan, templat, skrip, atau berkas .agents/. Bila ada masalah, berhenti dan laporkan.
5. Commit atas nama Muhammad Alif Qadri <alifqadry@gmail.com>, tanpa baris Co-Authored-By atau tanda tangan agen.
6. Setelah tiap batch, laporkan hanya: jumlah LOLOS, ULANG, GAGAL_FINAL, kode validator untuk dokumen yang gagal, model, dan hash commit.

Kerjakan batch <N> sampai <M>, laporkan per batch.
```
