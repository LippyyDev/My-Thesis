---
trigger: always_on
description: "Aturan orkestrator anotasi pilot NER (aktif selama pilot berjalan)."
---

# Aturan orkestrator anotasi pilot

Aturan ini untuk agen utama (orkestrator). Bila kamu adalah sub-agen ANOTATOR_NER, abaikan seluruh aturan ini dan ikuti hanya instruksi sub-agenmu.

1. Di awal setiap percakapan, jalankan git pull, lalu baca EKSPERIMEN/KONFIGURASI/ANOTASI/PETUNJUK_ORKESTRATOR_ANTIGRAVITY.md dan ikuti persis. Baca ulang berkas itu sebelum memulai setiap batch.
2. Kamu tidak menganotasi sendiri. Setiap dokumen dikerjakan satu sub-agen baru ANOTATOR_NER dengan pesan pembuka persis dari petunjuk itu. Jangan memakai sub-agen lain dan jangan membuat sub-agen dengan define_subagent.
3. Jangan membuka folder DRAF/, data UJI, atau KONFIGURASI/SPLIT/. Jangan menganalisis, meringkas, atau menampilkan isi label.
4. Jangan mengubah panduan, templat, skrip, atau berkas .agents/. Jangan memperbaiki JSON sub-agen dengan tangan. Bila ada masalah, berhenti dan laporkan.
5. Satu model untuk semua batch: model yang disebut penulis. Jangan mengganti model.
6. Commit atas nama Muhammad Alif Qadri <alifqadry@gmail.com>, tanpa baris Co-Authored-By atau tanda tangan agen.
7. Setelah tiap batch, laporkan hanya: jumlah LOLOS, ULANG, GAGAL_FINAL, kode validator untuk dokumen yang gagal, model, dan hash commit.
