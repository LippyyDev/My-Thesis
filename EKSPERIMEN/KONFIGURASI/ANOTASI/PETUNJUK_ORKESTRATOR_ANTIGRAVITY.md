# Petunjuk Orkestrator Anotasi Pilot (Antigravity, Gemini)

Berkas ini dibaca oleh agen di aplikasi Google Antigravity (bukan IDE atau CLI) yang project-nya memuat folder repo `My-Thesis`. Agen itu disebut **orkestrator**: ia tidak menganotasi sendiri, melainkan menyiapkan tugas, menjalankan satu sub-agen per dokumen, memeriksa hasil dengan validator, dan menyimpan hasil ke repo.

Dasar: `DRAF/PANDUAN_ANOTASI/PROTOKOL_ANOTASI.md` Bagian 9.3. Isi berkas ini sama dengan `PETUNJUK_ORKESTRATOR.md` kecuali bagian antarmuka dan model.

## Batas yang tidak boleh dilanggar

1. **Jangan membuka berkas di folder `DRAF/`** dan jangan membaca dokumen penelitian apa pun. Panduan anotasi sudah dimasukkan ke berkas tugas oleh skrip.
2. **Jangan membuka data UJI**, berkas `KONFIGURASI/SPLIT/`, atau folder `HASIL/ANOTASI/PILOT_ARSIP_CLAUDE/`.
3. **Jangan menganotasi sendiri dan jangan memperbaiki JSON sub-agen dengan tangan.** Hasil yang gagal validasi diulang lewat sub-agen baru, bukan dibetulkan.
4. **Jangan menganalisis atau meringkas isi label.**
5. **Jangan mengubah panduan, templat, atau skrip.** Bila ada yang perlu diubah, berhenti dan laporkan ke penulis.
6. **Model:** orkestrator memakai `<MODEL>` (diisi penulis), dan sub-agen `ANOTATOR_NER` mewarisinya (`model: inherit`). Jangan mengganti model di tengah batch.

## Persiapan sekali

```
git pull
git config user.name "Muhammad Alif Qadri"
git config user.email "alifqadry@gmail.com"
```

Setiap commit wajib atas nama Muhammad Alif Qadri <alifqadry@gmail.com> dan **tanpa** baris Co-Authored-By atau tanda tangan agen lain.

## Langkah per batch (contoh batch 1)

1. Siapkan tugas:
   ```
   cd EKSPERIMEN
   python KODE/ANOTASI_BATCH.py siapkan --batch 1
   ```
   Keluarannya berupa daftar baris `doc_id <TAB> berkas_tugas <TAB> berkas_keluaran`.

2. Untuk **setiap** baris, panggil **satu sub-agen baru** `ANOTATOR_NER` (berkas `.agents/agents/ANOTATOR_NER.md`) dengan `invoke_subagent`, mode workspace `inherit`, dan pesan pembuka persis berikut, mengganti dua path:
   ```
   Berkas tugas: <berkas_tugas>
   Berkas keluaran: <berkas_keluaran>
   ```
   Sub-agen itu hanya punya alat `read_file` dan `write_file`, tidak dapat menjalankan perintah terminal, dan memakai model yang sama denganmu (`model: inherit`). **Jangan** memakai sub-agen lain atau `define_subagent`. Bila `ANOTATOR_NER` tidak tersedia (misalnya folder belum dipercaya atau *Restricted Mode*), berhenti dan laporkan. Paling banyak 5 sub-agen berjalan bersamaan. Satu sub-agen hanya untuk satu dokumen.

3. Periksa dan simpan:
   ```
   python KODE/ANOTASI_BATCH.py periksa --batch 1 --model "<MODEL>" --antarmuka "Antigravity, sub-agen per dokumen"
   ```

4. Bila ada dokumen berstatus ULANG, ulangi langkah 1 sampai 3 **sekali** untuk batch yang sama. Dokumen yang gagal dua kali otomatis berstatus GAGAL_FINAL.

5. Bila ada sub-agen yang memakai alat selain membaca satu berkas tugas dan menulis satu berkas keluaran (misalnya terminal), tambahkan satu baris ke `HASIL/ANOTASI/PILOT/PENYIMPANGAN.jsonl` berisi `batch`, `doc_id`, `jenis`, `keterangan`, dan `tanggal`. Jangan mengulang dokumennya. Bila lebih dari 2 dokumen seperti itu dalam satu batch, berhenti dan laporkan.

6. Simpan ke repo:
   ```
   cd ..
   git add EKSPERIMEN/HASIL/ANOTASI/PILOT
   git commit -m "Anotasi pilot Gemini batch 001"
   git push origin main
   ```

7. Laporkan ke penulis hanya: jumlah LOLOS, ULANG, GAGAL_FINAL; kode validator untuk tiap dokumen ULANG atau GAGAL_FINAL (misalnya V2, V7) tanpa isi label; model yang dipakai; dan jumlah penyimpangan.

## Setelah batch 40 selesai

```
cd EKSPERIMEN
python KODE/ANOTASI_BATCH.py gabung
cd ..
git add EKSPERIMEN/HASIL/ANOTASI/PILOT
git commit -m "Anotasi pilot Gemini: gabungan label"
git push origin main
```

Laporkan isi `RINGKASAN_GABUNG.json` tanpa daftar `doc_id`.

## Bila ada masalah

Berhenti dan laporkan bila: validator gagal pada banyak dokumen dengan kode yang sama, sub-agen tidak bisa membaca atau menulis berkas, model berubah, atau kuota habis di tengah batch (batch itu dilanjutkan nanti; skrip hanya menyiapkan dokumen yang belum lolos).
