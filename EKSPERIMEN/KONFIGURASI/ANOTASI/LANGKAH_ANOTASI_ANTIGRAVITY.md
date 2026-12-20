# Langkah Anotasi Pilot di Aplikasi Antigravity

**Untuk**: penulis (LIP) | **Tanggal**: 21 Desember 2026 | **Panduan anotasi**: v0.5
**Antarmuka**: aplikasi Google Antigravity (bukan IDE, bukan CLI)
**Dasar**: `PROTOKOL_ANOTASI.md` 9.3, 9.4, 11.5, 12.7

---

## 1. Gambaran

| Hal | Nilai |
|---|---|
| Dokumen | 1.000 (500 Play Store, 500 X), dari LATIH dan VALIDASI saja |
| Pembagian | 40 batch × 25 dokumen (`KONFIGURASI/SAMPEL/BATCH_PILOT/BATCH_001` sampai `040`) |
| Orkestrator | Agen Antigravity; menyiapkan, memanggil sub-agen, memeriksa, menyimpan |
| Anotator | Sub-agen `ANOTATOR_NER`, satu per dokumen, hanya baca dan tulis berkas, tanpa terminal, model sama dengan orkestrator |
| Pemeriksa otomatis | Validator V1 sampai V13; gagal diulang sekali, lalu GAGAL_FINAL |
| Hasil akhir | `HASIL/ANOTASI/PILOT/PILOT_LABEL_V0_5.jsonl` dan `RINGKASAN_GABUNG.json` |

```
Pesan pembuka ──► orkestrator: git pull ► siapkan ► 25 × ANOTATOR_NER ► periksa ► commit ► lapor
                                                                       │
                                        (batch 1 sampai 40) ──────────►  gabung ► satu berkas JSONL
```

Pilot sebelumnya (Claude, batch 1 sampai 12) sudah dihapus dari versi terbaru repo dan hanya tersimpan di riwayat Git (commit `5079501`). Pilot ini dimulai lagi dari batch 1.

### Berkas yang dipakai

| Berkas | Fungsi | Diubah penulis? |
|---|---|---|
| `EKSPERIMEN/KONFIGURASI/ANOTASI/LANGKAH_ANOTASI_ANTIGRAVITY.md` | Panduan ini | Tidak |
| `.agents/rules/ORKESTRATOR_ANOTASI.md` | Aturan orkestrator, dimuat otomatis di setiap giliran (`always_on`) | Tidak |
| `EKSPERIMEN/KONFIGURASI/ANOTASI/PESAN_PEMBUKA_ANTIGRAVITY.md` | Pesan singkat di awal setiap percakapan: nama model dan nomor batch | Isi saat mengirim |
| `EKSPERIMEN/KONFIGURASI/ANOTASI/PETUNJUK_ORKESTRATOR_ANTIGRAVITY.md` | Prosedur yang dibaca orkestrator | Tidak |
| `.agents/agents/ANOTATOR_NER.md` | Definisi sub-agen anotator | Tidak |
| `EKSPERIMEN/KONFIGURASI/ANOTASI/TEMPLAT_PROMPT.txt` | Templat berkas tugas | Tidak |
| `EKSPERIMEN/KODE/ANOTASI_BATCH.py` | Perintah `siapkan`, `periksa`, `gabung` | Tidak |
| `EKSPERIMEN/KODE/VALIDASI_ANOTASI.py` | Validator V1 sampai V13 | Tidak |
| `DRAF/PANDUAN_ANOTASI/PANDUAN_ANOTASI.md` | Aturan anotasi; dimasukkan skrip ke setiap berkas tugas | Tidak |

---

## 2. Sebelum mulai (sekali)

### 2.1 Siapkan komputer

1. Pasang **Git** dan **Python 3** bila belum ada. Cek di terminal:
   ```
   git --version
   python --version
   ```
   Di Windows, bila `python` tidak dikenal, coba `py --version`.
2. *Clone* repo (atau `git pull` bila sudah ada):
   ```
   git clone https://github.com/LippyyDev/My-Thesis.git
   cd My-Thesis
   git pull
   ```
3. Atur identitas Git di repo ini:
   ```
   git config user.name "Muhammad Alif Qadri"
   git config user.email "alifqadry@gmail.com"
   ```
4. Pastikan Anda bisa `git push` dari komputer ini (sudah login ke GitHub).

### 2.2 Pilih model

1. Pilih **satu** model di pemilih model Antigravity (Ctrl + /). Catat namanya persis.
2. **Jangan** memilih pilihan otomatis yang dapat berganti model sendiri (misalnya "Orchestrator" atau "Auto").
3. Model ini dipakai dari batch 1 sampai 40. Bila diganti di tengah jalan, semua batch harus diulang.

### 2.3 Buat project di aplikasi Antigravity

1. Buat project baru, misalnya **ANOTASI PILOT**.
2. Tambahkan **hanya** folder repo `My-Thesis`.
3. **Percayai folder** itu saat diminta (*workspace trust*). Selama folder masih *Restricted Mode*, sub-agen `ANOTATOR_NER` diblokir.
4. Pakai preset izin yang membatasi akses ke folder project. **Jangan** memilih preset yang membuka akses ke seluruh komputer (misalnya *Turbo*).
5. Bila aplikasi meminta izin menjalankan perintah seperti `python` atau `git`, izinkan untuk folder ini.

---

## 3. Menjalankan batch

### 3.1 Batch 1 (sekaligus uji)

1. Buka percakapan baru di project ANOTASI PILOT.
2. Pastikan model yang terpilih sesuai 2.2.
3. Kirim pesan singkat sesuai `PESAN_PEMBUKA_ANTIGRAVITY.md`:
   ```
   Model yang kupakai: Gemini Neon High

   Kerjakan batch 1.
   ```
   Aturan orkestrator tidak perlu ditempel; aplikasi memuatnya otomatis dari `.agents/rules/ORKESTRATOR_ANOTASI.md`.
4. Tunggu laporannya, lalu periksa:

| Cek | Harus |
|---|---|
| Sub-agen | `ANOTATOR_NER`, satu per dokumen. Bila tidak tersedia atau macet, **berhenti** (lihat Bagian 5) |
| Laporan | Hanya jumlah LOLOS, ULANG, GAGAL_FINAL, kode validator, model, hash commit |
| Commit di GitHub | Atas nama Muhammad Alif Qadri, tanpa Co-Authored-By |
| `HASIL/ANOTASI/PILOT/LOG_PROSES.jsonl` | `model` sesuai pilihan Anda; `antarmuka` = "Aplikasi Antigravity, sub-agen ANOTATOR_NER per dokumen" |

**Jangan membuka isi `LABEL/` batch 1 sampai 6.** Batch itu adalah himpunan label ganda: Anda dan dosen melabelinya dari awal tanpa melihat label AI.

### 3.2 Batch 2 sampai 40

| Percakapan | Baris permintaan di pesan pembuka |
|---|---|
| 1 | Kerjakan batch 2 sampai 5, laporkan per batch. |
| 2 | Kerjakan batch 6 sampai 10, laporkan per batch. |
| 3 | Kerjakan batch 11 sampai 15, laporkan per batch. |
| ... | ... |
| 8 | Kerjakan batch 36 sampai 40, laporkan per batch, lalu jalankan gabung. |

* Setiap percakapan baru dimulai dengan pesan pembuka singkat (nama model dan batch).
* Pembagian 5 batch per percakapan hanya patokan. Buka percakapan baru lebih cepat bila agen mulai melanggar aturan atau respons melambat.
* Bila kuota habis di tengah batch, lanjutkan nanti dengan batch yang sama. Skrip hanya menyiapkan dokumen yang belum lolos.

---

## 4. Hasil akhir

| Berkas | Isi |
|---|---|
| `HASIL/ANOTASI/PILOT/PILOT_LABEL_V0_5.jsonl` | Satu baris JSON per dokumen yang lolos |
| `HASIL/ANOTASI/PILOT/RINGKASAN_GABUNG.json` | Jumlah lolos, daftar GAGAL_FINAL, daftar yang belum diproses, sha256 |
| `HASIL/ANOTASI/PILOT/LABEL/` | Satu JSON per dokumen |
| `HASIL/ANOTASI/PILOT/STATUS/` | Status per batch |
| `HASIL/ANOTASI/PILOT/LOG_PROSES.jsonl` | Model, antarmuka, waktu, sha256 panduan dan templat, hasil validator per percobaan |

Jumlah baris di berkas JSONL = 1.000 dikurangi GAGAL_FINAL. Lolos + gagal final + belum diproses selalu 1.000.

Contoh satu baris (rekaan, diurai agar terbaca):

```json
{"batch": 1, "doc_id": "CONTOH:0003", "versi_panduan": "v0.5", "tahap": "PILOT",
 "entitas": [
  {"id": "e1", "tipe": "PELAKU",   "mulai": 4,  "akhir": 13, "teks": "CS Shopee",      "varian": null,   "kanonik": null,     "penanda": [], "alasan": null},
  {"id": "e2", "tipe": "PLATFORM", "mulai": 7,  "akhir": 13, "teks": "Shopee",         "varian": "BAKU", "kanonik": "Shopee", "penanda": [], "alasan": null},
  {"id": "e3", "tipe": "MODUS",    "mulai": 31, "akhir": 45, "teks": "suruh tf 500rb", "varian": null,   "kanonik": null,     "penanda": [], "alasan": null},
  {"id": "e4", "tipe": "NOMINAL",  "mulai": 40, "akhir": 45, "teks": "500rb",          "varian": null,   "kanonik": null,     "penanda": [], "alasan": null}
 ],
 "penanda_dokumen": [], "catatan": null, "peringatan_validator": []}
```

Tumpukan yang sah: PLATFORM di dalam PELAKU dan NOMINAL di dalam MODUS. Tumpukan lain di tahap PILOT harus ditandai `TUMPANG_LAIN` pada kedua entitas; rentang identik ditandai `SAMA_RENTANG`.

---

## 5. Bila ada masalah

| Masalah | Tindakan |
|---|---|
| `ANOTATOR_NER` tidak muncul atau diblokir | Pastikan folder sudah dipercaya (2.3 butir 3) dan `git pull` sudah mengunduh `.agents/agents/ANOTATOR_NER.md`. Buka percakapan baru |
| Sub-agen macet atau tidak menulis berkas | Berhenti. Kemungkinan nama alat `read_file` atau `write_file` di `ANOTATOR_NER.md` tidak cocok dengan versi aplikasi Anda. Laporkan di Project TESIS TERCINTA beserta pesan galatnya |
| Banyak dokumen gagal dengan kode validator sama | Berhenti dan laporkan kodenya. Jangan ubah panduan di tengah pilot |
| Model berubah | Berhenti. Batch dengan model berbeda harus diulang |
| `git push` ditolak | Jalankan `git pull`, lalu push lagi. Bila tetap gagal, laporkan |
| Agen membuka `DRAF/`, menampilkan isi label, atau menganotasi sendiri | Hentikan percakapan, pastikan `.agents/rules/ORKESTRATOR_ANOTASI.md` ada dan folder dipercaya, lalu buka percakapan baru |

---

## 6. Setelah pilot AI selesai (di luar Antigravity)

| No | Kegiatan | Syarat |
|---|---|---|
| 1 | Dosen mengonfirmasi atau mengubah ambang KP-11 | Sebelum dosen melabeli dan sebelum F1 pertama dihitung |
| 2 | Pilih alat anotasi untuk dosen (KP-12) | Mendukung rentang bertumpuk |
| 3 | Anda dan dosen melabeli batch 1 sampai 6 (150 dokumen) dari awal, terpisah, tanpa melihat label AI | Tambah batch 7 dst. bila ada tipe dengan kurang dari 30 entitas (maksimal 300 dokumen) |
| 4 | Labeli dokumen GAGAL_FINAL dari awal, simpan terpisah dari label AI | Untuk F1 AI, entitasnya dihitung terlewat oleh AI |
| 5 | Periksa label AI pada sisa pilot | |
| 6 | Hitung F1 *strict* per tipe terhadap ambang KP-11 | Laporkan apa adanya, termasuk hasil negatif |

Ambang KP-11 (Protokol 11.5): F1 penulis dan dosen per tipe ≥ 0,80 lulus, 0,67 sampai < 0,80 lulus bersyarat, < 0,67 gagal. F1 AI dan label akhir per tipe ≥ 0,80.

---

## 7. Setelah pilot selesai

Aturan `ORKESTRATOR_ANOTASI.md` aktif di setiap percakapan Antigravity di repo ini. Setelah batch 40 dan `gabung` selesai, ubah `trigger: always_on` menjadi `trigger: manual` (atau hapus berkasnya) supaya aturan ini tidak ikut berlaku untuk pekerjaan lain, misalnya eksperimen model.

## 8. Larangan selama pilot

1. Jangan mengubah panduan, templat, skrip, atau `.agents/` tanpa menaikkan versi dan mengulang seluruh putaran.
2. Jangan memperbaiki JSON sub-agen dengan tangan dan jangan mengulang dokumen lebih dari sekali.
3. Jangan membuka atau menganalisis data UJI.
4. Jangan mengubah ambang KP-11 setelah F1 pertama terlihat.
5. Jangan menyebut dokumen sebagai "korban"; gunakan "kandidat korban" sampai pelabelan V/W/T/O selesai.

## 9. Daftar periksa

- [ ] Git dan Python terpasang, repo terbaru di komputer
- [ ] Identitas Git: Muhammad Alif Qadri, alifqadry@gmail.com
- [ ] Model dipilih dan dicatat
- [ ] Project ANOTASI PILOT dibuat, hanya folder repo, folder dipercaya
- [ ] Batch 1 lolos cek 3.1
- [ ] Batch 2 sampai 40 selesai
- [ ] Aturan `ORKESTRATOR_ANOTASI.md` diubah ke `manual` setelah pilot
- [ ] `gabung` dijalankan, `RINGKASAN_GABUNG.json` diperiksa
- [ ] KP-11 dikonfirmasi dosen, KP-12 dipilih
- [ ] Label ganda 150 dokumen selesai
- [ ] F1 dihitung dan dilaporkan apa adanya
