# Alur Anotasi Pilot: dari Project Baru sampai Satu Berkas JSON

**Untuk**: penulis (LIP) | **Tanggal**: 11 Desember 2026 | **Panduan aktif**: v0.5
**Dasar**: `PROTOKOL_ANOTASI.md` Bagian 9.3 dan 11.5, `PETUNJUK_ORKESTRATOR.md`

---

## Ringkasan

| Hal | Nilai |
|---|---|
| Jumlah dokumen | 1.000 (500 Play Store, 500 X), dari LATIH dan VALIDASI saja |
| Pembagian kerja | 40 batch × 25 dokumen (`KONFIGURASI/SAMPEL/BATCH_PILOT/BATCH_001` sampai `040`) |
| Penganotasi | Claude desktop, satu sub-agen per dokumen |
| Pemeriksa otomatis | Validator V1 sampai V13; gagal diulang sekali, lalu GAGAL_FINAL |
| Hasil akhir | `HASIL/ANOTASI/PILOT/PILOT_LABEL_V0_5.jsonl` dan `RINGKASAN_GABUNG.json` |

```
Project baru ──► Batch 1 ──► Batch 2 ... Batch 40 ──► gabung ──► satu berkas JSONL
                  │
                  └─ per dokumen: berkas tugas ► sub-agen ► JSON ► validator ► LABEL/
```

---

## Langkah 1. Buat Project anotasi (sekali saja)

1. Di Claude desktop, buat Project baru, misalnya **ANOTASI PILOT**.
2. **Jangan** unggah dokumen tesis apa pun ke Project ini.
3. Di halaman Project, atur memori menjadi **terpisah**.
4. Buka `EKSPERIMEN/KONFIGURASI/ANOTASI/INSTRUKSI_PROJECT_ANOTASI.md` di repo, salin teks di dalam kotaknya, lalu tempel ke kolom instruksi Project.

Alasan: anotator tidak boleh melihat rencana tesis, hipotesis, atau data uji. Project terpisah mencegah kebocoran itu.

## Langkah 2. Mulai chat dan pilih model

1. Buka chat baru di Project anotasi.
2. Pilih satu model, lalu **pakai model yang sama sampai batch 40**.
3. Ketik:

   > Kerjakan batch 1.

## Langkah 3. Yang dikerjakan Claude untuk setiap batch

Anda tidak perlu melakukan apa pun pada tahap ini. Claude akan:

| No | Kegiatan | Perintah |
|---|---|---|
| 1 | Menambahkan repo dengan akses tulis, *clone*, membaca petunjuk | `git clone ...` |
| 2 | Menyiapkan 25 berkas tugas | `python KODE/ANOTASI_BATCH.py siapkan --batch N` |
| 3 | Menjalankan satu sub-agen per dokumen (maksimal 5 bersamaan); tiap sub-agen menulis satu JSON | alat Agent |
| 4 | Memeriksa semua JSON dengan validator | `python KODE/ANOTASI_BATCH.py periksa --batch N --model "..."` |
| 5 | Mengulang sekali dokumen berstatus ULANG | ulangi no. 2 sampai 4 |
| 6 | Menyimpan ke repo atas nama Anda | `git commit` dan `git push` |

Yang Anda terima hanya laporan singkat, misalnya:

> batch 001: LOLOS 24, ULANG 0, GAGAL_FINAL 1

## Langkah 4. Lanjutkan batch 2 sampai 40

1. Ketik "Kerjakan batch 2", dan seterusnya.
2. Buka chat baru setiap beberapa batch agar percakapan tidak terlalu panjang. Instruksi Project membuat Claude mengambil ulang repo sendiri.

**Berhenti dan laporkan ke Project tesis bila:**

- banyak dokumen gagal dengan pesan validator yang sama;
- nama model yang tampil berubah;
- Claude mencoba membuka folder `DRAF/`, data UJI, atau `KONFIGURASI/SPLIT/`;
- Claude tidak berhasil menambahkan repo dengan akses tulis atau tidak punya alat sub-agen.

## Langkah 5. Gabungkan menjadi satu berkas

Setelah batch 40 selesai, ketik:

> Jalankan gabung.

Claude menjalankan `python KODE/ANOTASI_BATCH.py gabung` lalu menyimpan hasilnya ke repo.

| Berkas | Isi |
|---|---|
| `PILOT_LABEL_V0_5.jsonl` | Satu baris JSON per dokumen yang lolos, urut batch |
| `RINGKASAN_GABUNG.json` | Jumlah lolos, daftar GAGAL_FINAL, daftar yang belum diproses, sha256 berkas |
| `LABEL/` | Satu berkas JSON per dokumen (sumber gabungan) |
| `STATUS/` dan `LOG_PROSES.jsonl` | Status per batch dan catatan proses (model, waktu, sha256 panduan dan templat) |

---

## Bentuk hasil

Contoh rekaan, sudah lolos validator. Di berkas asli satu dokumen ditulis dalam satu baris.

Teks: `Ada CS Shopee palsu chat saya, suruh tf 500rb biar akun gak diblokir`

```json
{"batch": 1, "doc_id": "CONTOH:0003", "versi_panduan": "v0.5", "tahap": "PILOT",
 "entitas": [
  {"id": "e1", "tipe": "PELAKU",   "mulai": 4,  "akhir": 13, "teks": "CS Shopee",         "varian": null,   "kanonik": null,     "penanda": [], "alasan": null},
  {"id": "e2", "tipe": "PLATFORM", "mulai": 7,  "akhir": 13, "teks": "Shopee",            "varian": "BAKU", "kanonik": "Shopee", "penanda": [], "alasan": null},
  {"id": "e3", "tipe": "MODUS",    "mulai": 31, "akhir": 45, "teks": "suruh tf 500rb",    "varian": null,   "kanonik": null,     "penanda": [], "alasan": null},
  {"id": "e4", "tipe": "NOMINAL",  "mulai": 40, "akhir": 45, "teks": "500rb",             "varian": null,   "kanonik": null,     "penanda": [], "alasan": null},
  {"id": "e5", "tipe": "MODUS",    "mulai": 51, "akhir": 68, "teks": "akun gak diblokir", "varian": null,   "kanonik": null,     "penanda": [], "alasan": null}
 ],
 "penanda_dokumen": [], "catatan": null, "peringatan_validator": []}
```

| Bidang | Arti |
|---|---|
| `mulai`, `akhir` | Posisi karakter; `teks` selalu sama dengan potongan teks pada posisi itu |
| `varian`, `kanonik` | Hanya untuk PLATFORM (subset varian ejaan, H2) |
| `penanda`, `alasan` | Diisi bila AI ragu; menjadi prioritas pemeriksaan manusia |
| `peringatan_validator` | Pelanggaran ringan yang tidak menggagalkan dokumen |

### Aturan tumpukan

| Bentuk | Contoh | PILOT | PRODUKSI |
|---|---|---|---|
| PLATFORM di dalam PELAKU | `[CS [Shopee]]` | Boleh | Boleh |
| NOMINAL di dalam MODUS | `[suruh tf [500rb]]` | Boleh | Boleh |
| Tumpukan lain (misalnya OBJEK di dalam MODUS) | `[jual [iphone 13] murah]` | Boleh, `TUMPANG_LAIN` pada **kedua** entitas | Tidak boleh |
| Bersilang sebagian | 10 sampai 20 dan 15 sampai 25 | Boleh, `TUMPANG_LAIN` | Tidak boleh |
| Rentang identik dua tipe | 7 sampai 13 dua kali | Boleh, `SAMA_RENTANG` | Tidak boleh |

PILOT merekam bentuk di luar dua pola untuk mengukur seberapa sering tumpang tindih sejati terjadi (Protokol 11.3). Angka ini menjadi dasar kuantitatif pemakaian Efficient GlobalPointer.

---

## Langkah 6. Setelah JSON jadi (di luar Project anotasi)

| No | Kegiatan | Siapa | Syarat |
|---|---|---|---|
| 1 | Dosen mengonfirmasi atau mengubah ambang KP-11 | Penulis dan dosen | **Sebelum** dosen mulai melabeli dan sebelum F1 pertama dihitung |
| 2 | Pilih alat anotasi yang mendukung rentang bertumpuk (KP-12) | Penulis dan dosen | Sebelum dosen memeriksa label |
| 3 | Label ganda batch 001 sampai 006 (150 dokumen) dari awal, terpisah, **tanpa melihat label AI** | Penulis dan dosen | Simpan label sendiri sebelum melihat label AI |
| 4 | Tambah batch 007 dst. bila ada tipe dengan kurang dari 30 entitas (maksimal 300 dokumen) | Penulis dan dosen | Hanya menghitung jumlah entitas, bukan kesepakatan |
| 5 | Labeli dokumen GAGAL_FINAL dari awal | Penulis | |
| 6 | Periksa label AI pada sisa pilot | Penulis dan dosen | |
| 7 | Hitung F1 *strict* per tipe dan bandingkan dengan KP-11 | Penulis | Ambang sudah beku |

**Ambang KP-11** (Protokol 11.5):

| Ukuran | Lulus | Lulus bersyarat | Gagal |
|---|---|---|---|
| F1 *strict* penulis dan dosen, per tipe | ≥ 0,80 | 0,67 sampai < 0,80 | < 0,67 |
| F1 *strict* AI dan label akhir, per tipe | ≥ 0,80 | | < 0,80 |

Paling banyak dua putaran revisi, selalu dengan dokumen baru. Tipe yang tetap di bawah ambang dilaporkan sebagai hasil negatif.

---

## Larangan selama pilot

1. Jangan mengubah panduan, templat, atau skrip di tengah pilot tanpa menaikkan versi dan mengulang seluruh putaran (Protokol 9.4 butir 2).
2. Jangan memperbaiki JSON sub-agen dengan tangan; yang gagal diulang lewat sub-agen baru.
3. Jangan membuka atau menganalisis data UJI.
4. Jangan mengubah ambang KP-11 setelah F1 pertama terlihat.
5. Jangan menyebut dokumen sebagai "korban"; gunakan "kandidat korban" sampai pelabelan V/W/T/O selesai.

## Daftar periksa

- [ ] Project anotasi dibuat, kosong, memori terpisah
- [ ] Instruksi Project ditempel
- [ ] Model dipilih dan dicatat
- [ ] Batch 001 berhasil, repo dapat di-*push*
- [ ] Batch 002 sampai 040 selesai
- [ ] `gabung` dijalankan, `RINGKASAN_GABUNG.json` diperiksa
- [ ] KP-11 dikonfirmasi dosen
- [ ] KP-12 alat anotasi dipilih
- [ ] Label ganda 150 dokumen selesai
- [ ] F1 dihitung dan dilaporkan apa adanya
