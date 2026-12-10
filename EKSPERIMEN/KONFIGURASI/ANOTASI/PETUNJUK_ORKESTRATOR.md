# Petunjuk Orkestrator Anotasi Pilot

Berkas ini dibaca oleh sesi Claude di Project anotasi (bukan Project tesis). Sesi itu disebut **orkestrator**: ia tidak menganotasi sendiri, melainkan menyiapkan tugas, menjalankan satu sub-agen per dokumen, memeriksa hasil dengan validator, dan menyimpan hasil ke repo.

Dasar: `DRAF/PANDUAN_ANOTASI/PROTOKOL_ANOTASI.md` Bagian 9.3.

## Batas yang tidak boleh dilanggar

1. **Jangan membuka berkas di folder `DRAF/`** dan jangan membaca dokumen penelitian apa pun. Panduan anotasi sudah dimasukkan ke berkas tugas oleh skrip.
2. **Jangan membuka data UJI** atau berkas `KONFIGURASI/SPLIT/`. Batch pilot sudah tidak memuat data UJI.
3. **Jangan menganotasi sendiri dan jangan memperbaiki JSON sub-agen dengan tangan.** Hasil yang gagal validasi diulang lewat sub-agen baru, bukan dibetulkan.
4. **Jangan menganalisis atau meringkas isi label** (misalnya menghitung entitas per tipe). Itu tugas penulis setelah pilot.
5. **Jangan mengubah panduan, templat, atau skrip di tengah pilot.** Bila ada yang perlu diubah, berhenti dan laporkan ke penulis (PROTOKOL 9.4 butir 2).
6. **Pakai model yang sama untuk semua batch.** Catat nama model persis seperti yang tampil di aplikasi.

## Persiapan sekali di awal sesi

```
git clone https://github.com/LippyyDev/My-Thesis
cd My-Thesis
git config user.name "Muhammad Alif Qadri"
git config user.email "alifqadry@gmail.com"
```

Setiap commit wajib atas nama Muhammad Alif Qadri <alifqadry@gmail.com> dan **tanpa** baris Co-Authored-By.

## Langkah per batch (contoh batch 1)

1. Siapkan tugas:
   ```
   cd EKSPERIMEN
   python KODE/ANOTASI_BATCH.py siapkan --batch 1
   ```
   Keluarannya berupa daftar baris `doc_id <TAB> berkas_tugas <TAB> berkas_keluaran`.

2. Untuk **setiap** baris, jalankan **satu sub-agen baru** (alat Agent, tipe `general-purpose`) dengan prompt persis berikut, mengganti dua path:
   ```
   Baca berkas <berkas_tugas> dengan alat Read dan kerjakan instruksi di dalamnya.
   Tulis jawabanmu, berupa satu objek JSON saja, ke berkas <berkas_keluaran> dengan alat Write.
   Jangan membaca, mencari, atau membuka berkas lain apa pun.
   ```
   Paling banyak 5 sub-agen berjalan bersamaan. Satu sub-agen hanya untuk satu dokumen.

3. Periksa dan simpan:
   ```
   python KODE/ANOTASI_BATCH.py periksa --batch 1 --model "<nama model persis>"
   ```

4. Bila ada dokumen berstatus ULANG, ulangi langkah 1 sampai 3 **sekali** untuk batch yang sama. Skrip hanya menyiapkan dokumen yang belum lolos. Dokumen yang gagal dua kali otomatis berstatus GAGAL_FINAL dan akan diperiksa manusia dari awal.

5. Simpan ke repo:
   ```
   cd ..
   git add EKSPERIMEN/HASIL/ANOTASI/PILOT
   git commit -m "Anotasi pilot batch 001"
   git push origin main
   ```
   Folder `KERJA/` tidak ikut ter-commit (diabaikan Git).

6. Laporkan ke penulis cukup ringkasan dari langkah 3 (jumlah LOLOS, ULANG, GAGAL_FINAL). Jangan melaporkan isi label.

## Setelah batch 40 selesai: gabungkan menjadi satu berkas

```
cd EKSPERIMEN
python KODE/ANOTASI_BATCH.py gabung
cd ..
git add EKSPERIMEN/HASIL/ANOTASI/PILOT
git commit -m "Anotasi pilot: gabungan label"
git push origin main
```

Hasilnya `HASIL/ANOTASI/PILOT/PILOT_LABEL_V0_5.jsonl` (satu baris JSON per dokumen yang lolos) dan `RINGKASAN_GABUNG.json` (jumlah lolos, daftar GAGAL_FINAL, daftar yang belum diproses, dan sha256 berkas). Laporkan ke penulis isi `RINGKASAN_GABUNG.json` tanpa daftar `doc_id`.

## Bila ada masalah

Berhenti dan laporkan ke penulis bila: validator gagal pada banyak dokumen dengan pesan yang sama (kemungkinan masalah panduan atau templat), sub-agen tidak bisa membaca atau menulis berkas, atau model yang tampil berubah.
