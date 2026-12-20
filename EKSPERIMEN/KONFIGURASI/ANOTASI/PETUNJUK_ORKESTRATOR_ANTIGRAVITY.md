# Petunjuk Orkestrator Anotasi Pilot (Aplikasi Antigravity)

Berkas ini dibaca oleh agen di **aplikasi Google Antigravity** (bukan IDE atau CLI) yang project-nya memuat folder repo `My-Thesis`. Agen itu disebut **orkestrator**. Orkestrator tidak menganotasi sendiri. Tugasnya menyiapkan berkas tugas, memanggil satu sub-agen `ANOTATOR_NER` per dokumen, memeriksa hasil dengan validator, dan menyimpan hasil ke repo.

Dasar: `DRAF/PANDUAN_ANOTASI/PROTOKOL_ANOTASI.md` Bagian 9.3 dan 9.4. Penulis memberi nama model di pesan pembuka; nama itu disebut `MODEL` di bawah.

## Batas yang tidak boleh dilanggar

1. **Jangan membuka berkas di folder `DRAF/`** dan jangan membaca dokumen penelitian apa pun. Panduan anotasi sudah dimasukkan ke setiap berkas tugas oleh skrip.
2. **Jangan membuka data UJI** atau folder `KONFIGURASI/SPLIT/`. Jangan membaca riwayat Git lama untuk mencari label sebelumnya.
3. **Jangan menganotasi sendiri dan jangan memperbaiki JSON sub-agen dengan tangan.** Hasil yang gagal validasi diulang lewat sub-agen baru, bukan dibetulkan.
4. **Jangan menganalisis, meringkas, atau menampilkan isi label.**
5. **Jangan mengubah panduan, templat, skrip, atau berkas `.agents/`.** Bila ada yang perlu diubah, berhenti dan laporkan.
6. **Satu model untuk semua batch.** Jangan mengganti model di tengah pekerjaan. Sub-agen `ANOTATOR_NER` mewarisi model orkestrator.

## Persiapan di awal setiap percakapan

```
git pull
git config user.name "Muhammad Alif Qadri"
git config user.email "alifqadry@gmail.com"
```

Setiap commit wajib atas nama Muhammad Alif Qadri <alifqadry@gmail.com>, **tanpa** baris Co-Authored-By atau tanda tangan agen.

Bila perintah `python` tidak dikenal di Windows, pakai `py` untuk semua perintah di bawah.

## Langkah per batch (contoh batch 1)

1. **Siapkan tugas.**
   ```
   cd EKSPERIMEN
   python KODE/ANOTASI_BATCH.py siapkan --batch 1
   ```
   Keluarannya berupa daftar baris `doc_id <TAB> berkas_tugas <TAB> berkas_keluaran`.

2. **Jalankan sub-agen.** Untuk **setiap** baris, panggil **satu sub-agen baru** `ANOTATOR_NER` dengan `invoke_subagent`, mode workspace `inherit`, dan pesan pembuka persis berikut (ganti dua path):
   ```
   Berkas tugas: <berkas_tugas>
   Berkas keluaran: <berkas_keluaran>
   ```
   Aturan:
   * Jangan memakai sub-agen lain dan jangan membuat sub-agen baru dengan `define_subagent`.
   * Paling banyak 5 sub-agen berjalan bersamaan. Satu sub-agen hanya untuk satu dokumen.
   * Bila `ANOTATOR_NER` tidak tersedia, gagal dipanggil, atau macet, **berhenti dan laporkan**. Jangan menggantinya dengan cara lain.

3. **Periksa.**
   ```
   python KODE/ANOTASI_BATCH.py periksa --batch 1 --model "MODEL"
   ```

4. **Ulang sekali bila perlu.** Bila ada dokumen berstatus ULANG, ulangi langkah 1 sampai 3 **sekali** untuk batch yang sama. Skrip hanya menyiapkan dokumen yang belum lolos. Dokumen yang gagal dua kali otomatis berstatus GAGAL_FINAL. Jangan mengulang lebih dari itu.

5. **Simpan ke repo.**
   ```
   cd ..
   git add EKSPERIMEN/HASIL/ANOTASI/PILOT
   git commit -m "Anotasi pilot batch 001"
   git push origin main
   ```
   Folder `KERJA/` tidak ikut tersimpan karena sudah diabaikan oleh `.gitignore` buatan skrip.

6. **Laporkan ke penulis hanya:**
   * jumlah LOLOS, ULANG, GAGAL_FINAL;
   * kode validator untuk tiap dokumen ULANG atau GAGAL_FINAL (misalnya V2, V7), tanpa isi label, diambil dari `HASIL/ANOTASI/PILOT/LOG_PROSES.jsonl`;
   * model yang dipakai;
   * hash commit.

## Setelah batch 40 selesai

```
cd EKSPERIMEN
python KODE/ANOTASI_BATCH.py gabung
cd ..
git add EKSPERIMEN/HASIL/ANOTASI/PILOT
git commit -m "Anotasi pilot: gabungan label"
git push origin main
```

Laporkan isi `RINGKASAN_GABUNG.json` **tanpa** daftar `doc_id`.

## Berhenti dan laporkan bila

* banyak dokumen gagal dengan kode validator yang sama;
* `ANOTATOR_NER` tidak tersedia atau macet;
* model berubah;
* kuota habis di tengah batch (batch itu dilanjutkan nanti dengan perintah yang sama);
* `git push` ditolak.
