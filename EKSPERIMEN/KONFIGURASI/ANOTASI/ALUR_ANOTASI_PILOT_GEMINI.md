# Alur Anotasi Pilot dengan Gemini (Mulai Ulang dari Batch 1)

**Untuk**: penulis (LIP) | **Tanggal**: 20 Desember 2026 | **Panduan**: v0.5 (tidak berubah)
**Status**: rencana. Berlaku setelah penulis memutuskan pindah ke Gemini dan mengisi Bagian 2.
**Dasar**: `PROTOKOL_ANOTASI.md` 9.3, 9.4, 11.2, 12.7

---

## 1. Ringkasan keputusan

| Hal | Sebelum | Sesudah |
|---|---|---|
| Anotator AI | Claude Sonnet 5.5, sub-agen di Claude | Satu model Gemini dengan versi tetap |
| Batch yang sudah selesai | 1 sampai 12 (Claude) | Diarsipkan, tidak dipakai sebagai label AI utama |
| Panduan, templat, validator | v0.5 | **Sama, tidak diubah** |
| Pilot | 40 batch × 25 dokumen | Diulang dari batch 1 sampai 40 |

Alasan mulai ulang: satu pilot hanya boleh memakai satu model. Mencampur Claude (batch 1 sampai 12) dan Gemini (batch 13 sampai 40) membuat label tidak sebanding dan F1 AI tidak dapat ditafsirkan.

**Yang tidak berubah**: jumlah token per dokumen kira-kira sama, karena setiap dokumen tetap membaca seluruh panduan. Yang berubah hanya kuota mana yang terpakai.

---

## 2. Keputusan yang harus diisi penulis sebelum mulai

| No | Keputusan | Isi |
|---|---|---|
| K1 | Jalur | **A** Antigravity (sub-agen) atau **B** Gemini API (skrip) |
| K2 | Model, nama persis | ___ (contoh bentuk: nama di *model picker* Antigravity, atau ID model di AI Studio) |
| K3 | Tanggal mulai | ___ |

Larangan: jangan memilih pilihan otomatis yang dapat berganti model sendiri (misalnya "Orchestrator" atau "Auto").

### Perbandingan jalur

| Hal | A. Aplikasi Antigravity | B. Gemini API |
|---|---|---|
| Cara kerja | Agen orkestrator, satu sub-agen per dokumen | Skrip `ANOTASI_GEMINI_API.py`, satu panggilan API per dokumen |
| Model tercatat persis | Hanya nama yang tampil; sub-agen mewarisi model orkestrator lewat `model: inherit` | Ya, API melaporkan versi model per panggilan |
| Suhu dapat diatur | Tidak | Ya (bawaan 0) |
| Biaya | Kuota paket Google AI | Bayar per token atau kuota gratis AI Studio (belum diperiksa) |
| Kekuatan untuk bab metode | Sedang, sama seperti Claude desktop | **Paling kuat**, karena dapat diulang |
| Kerja penulis | Ketik "Kerjakan batch N" | Jalankan tiga perintah per batch di terminal |

---

## 3. Langkah persiapan (sekali, untuk A dan B)

### 3.1 Hentikan pilot Claude

1. Di Project ANOTASI PILOT di Claude, **jangan** minta batch berikutnya.
2. Pastikan tidak ada chat yang masih menjalankan batch.

### 3.2 Arsipkan hasil Claude

Di terminal, di folder repo:

```
git pull
git mv EKSPERIMEN/HASIL/ANOTASI/PILOT EKSPERIMEN/HASIL/ANOTASI/PILOT_ARSIP_CLAUDE
git commit -m "Arsip anotasi pilot Claude batch 1 sampai 12 sebelum pindah ke Gemini"
git push origin main
```

Pastikan commit memakai email **alifqadry@gmail.com** dan tanpa Co-Authored-By.

Hasil Claude tidak dihapus (Protokol 12.7). Label ini tetap berguna sebagai pasangan AI-1 dan AI-2 untuk **prioritas** pemeriksaan (Protokol 11.2), bukan sebagai penentu benar atau salah. Batch 1 sampai 6 tetap himpunan label ganda: jangan buka isi arsip itu sebelum Anda dan dosen selesai melabeli dari awal.

### 3.3 Catat perubahan di Protokol

Minta di Project TESIS TERCINTA: "Catat perpindahan anotator ke Gemini di Protokol 9.3 dan log." Isinya: model lama dan baru, batch yang diarsipkan, alasan (kuota), tanggal, dan bahwa panduan tidak berubah. Lakukan **sebelum** batch 1 Gemini dijalankan.

---

## 4. Jalur A: Antigravity

### 4.1 Siapkan project di aplikasi Antigravity (sekali)

Jalur ini memakai **aplikasi Antigravity**, bukan IDE atau CLI.

1. *Clone* repo ke komputer Anda dan jalankan `git pull` supaya folder `.agents/agents/ANOTATOR_NER.md` ikut terunduh.
2. Di aplikasi Antigravity, buat project baru, misalnya **ANOTASI PILOT GEMINI**, lalu tambahkan **hanya** folder repo itu.
3. **Percayai folder** saat diminta (*workspace trust*). Selama folder masih *Restricted Mode*, sub-agen khusus seperti `ANOTATOR_NER` diblokir.
4. Jangan memilih preset izin yang membuka akses ke seluruh komputer (misalnya *Turbo*). Akses cukup di folder repo.
5. Buka `PETUNJUK_ORKESTRATOR_ANTIGRAVITY.md`, ganti semua `<MODEL>` dengan nama model K2, lalu commit:
   ```
   git add EKSPERIMEN/KONFIGURASI/ANOTASI/PETUNJUK_ORKESTRATOR_ANTIGRAVITY.md
   git commit -m "Petunjuk Antigravity: model <MODEL>"
   git push origin main
   ```
6. Pilih model K2 di pemilih model (Ctrl + /). Jangan ganti sampai batch 40.

**Kenapa ada sub-agen khusus.** Berkas `.agents/agents/ANOTATOR_NER.md` membatasi sub-agen hanya pada `read_file` dan `write_file`, mematikan perintah terminal (`commandExecutionPolicy: off`), membuang alat bawaan (`excludeDefaultComponents: true`), dan mewarisi model orkestrator (`model: inherit`). Dengan begitu penyimpangan seperti di batch 3 Claude (sub-agen memakai terminal) tidak bisa terjadi, dan model sub-agen sama dengan model yang Anda pilih.

**Belum teruji:** nama alat `read_file` dan `write_file` diambil dari contoh di dokumentasi Antigravity; dokumentasinya memperingatkan bahwa nama alat yang salah dapat membuat sub-agen macet. Batch 1 adalah ujiannya.

### 4.2 Uji batch 1

Buka percakapan baru di project itu, tempel teks dari `ATURAN_ANTIGRAVITY.md`, lalu tambahkan di baris terakhir:

> Kerjakan batch 1.

Periksa laporannya:

| Cek | Harus |
|---|---|
| Sub-agen yang dipakai | `ANOTATOR_NER`, bukan sub-agen lain; bila tidak tersedia atau macet, **berhenti** dan pindah ke jalur B |
| Commit | Atas nama Anda, tanpa Co-Authored-By |
| Laporan | Hanya angka, kode validator, model, penyimpangan |
| `LOG_PROSES.jsonl` | `model` = K2, `antarmuka` = "Antigravity, sub-agen per dokumen" |

### 4.3 Batch 2 sampai 40

1. Ketik "Kerjakan batch 2 sampai 5, laporkan per batch".
2. Buka percakapan baru sekitar setiap 5 batch, dan tempel lagi teks `ATURAN_ANTIGRAVITY.md` di awal.
3. Setelah batch 40: "Jalankan gabung."

---

## 5. Jalur B: Gemini API

### 5.1 Persiapan (sekali)

1. Buat kunci API di Google AI Studio. **Jangan** tulis kunci ke berkas apa pun di repo.
2. Di terminal:
   ```
   pip install google-genai
   set GEMINI_API_KEY=kunci_anda          (Windows CMD)
   $env:GEMINI_API_KEY="kunci_anda"       (Windows PowerShell)
   ```
3. Uji alur tanpa memanggil API:
   ```
   cd EKSPERIMEN
   python KODE/ANOTASI_BATCH.py siapkan --batch 1
   python KODE/ANOTASI_GEMINI_API.py --batch 1 --model UJI --kering
   ```
   Lalu **hapus** hasil uji kering sebelum anotasi sungguhan:
   ```
   rmdir /s /q HASIL\ANOTASI\PILOT          (Windows CMD)
   ```

### 5.2 Per batch (contoh batch 1)

```
cd EKSPERIMEN
python KODE/ANOTASI_BATCH.py siapkan --batch 1
python KODE/ANOTASI_GEMINI_API.py --batch 1 --model <MODEL>
python KODE/ANOTASI_BATCH.py periksa --batch 1 --model <MODEL> --antarmuka "Gemini API, suhu 0, satu panggilan per dokumen"
```

Bila `periksa` menampilkan dokumen ULANG, jalankan **sekali lagi** tiga perintah yang sama untuk batch itu. Skrip hanya mengirim dokumen yang belum lolos.

Simpan:

```
cd ..
git add EKSPERIMEN/HASIL/ANOTASI/PILOT
git commit -m "Anotasi pilot Gemini batch 001"
git push origin main
```

Berhenti bila skrip mencetak **PERINGATAN: lebih dari satu versi model**.

### 5.3 Setelah batch 40

```
cd EKSPERIMEN
python KODE/ANOTASI_BATCH.py gabung
```

---

## 6. Hasil akhir (sama untuk A dan B)

| Berkas | Isi |
|---|---|
| `HASIL/ANOTASI/PILOT/PILOT_LABEL_V0_5.jsonl` | Satu baris JSON per dokumen yang lolos |
| `HASIL/ANOTASI/PILOT/RINGKASAN_GABUNG.json` | Jumlah lolos, daftar GAGAL_FINAL, sha256 |
| `HASIL/ANOTASI/PILOT/LOG_PROSES.jsonl` | Model, antarmuka, waktu, sha256 panduan dan templat per dokumen |
| `HASIL/ANOTASI/PILOT/PENYIMPANGAN.jsonl` | Penyimpangan prosedur (jalur A) |
| `HASIL/ANOTASI/PILOT_ARSIP_CLAUDE/` | Label Claude batch 1 sampai 12 |

Format JSON sama persis dengan contoh di `ALUR_ANOTASI_PILOT.md`.

---

## 7. Hal yang tetap berlaku

1. Paling banyak 1 kali ulang per dokumen; gagal lagi berarti GAGAL_FINAL dan dilabeli manusia dari awal.
2. Batch 1 sampai 6 adalah himpunan label ganda: Anda dan dosen melabeli dari awal tanpa melihat label AI, Claude maupun Gemini.
3. Ambang KP-11 tidak berubah dan dikonfirmasi dosen sebelum F1 pertama dihitung.
4. Jangan menyetel panduan agar cocok untuk Gemini di tengah pilot. Bila perlu diubah: berhenti, naikkan versi, ulangi semua batch.
5. Uji definisi OBJEK dahulu memakai sub-agen Claude. Tingkat GAGAL_FINAL dan F1 Gemini bisa berbeda; laporkan apa adanya.

## 8. Daftar periksa

- [ ] Pilot Claude dihentikan
- [ ] K1, K2, K3 diisi
- [ ] Hasil Claude diarsipkan ke `PILOT_ARSIP_CLAUDE/`
- [ ] Protokol 9.3 dan log diperbarui
- [ ] Jalur A: folder dipercaya, `<MODEL>` diganti, batch 1 lolos cek 4.2 dengan `ANOTATOR_NER`
- [ ] Jalur B: kunci API diatur, uji kering lolos dan dihapus
- [ ] Batch 1 sampai 40 selesai
- [ ] `gabung` dijalankan
