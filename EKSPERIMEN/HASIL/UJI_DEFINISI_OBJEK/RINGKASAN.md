# Uji Awal Definisi OBJEK oleh Dua Sub-agen AI

Dasar: `PROTOKOL_ANOTASI.md` 9.1 butir 6. **Bukan pengganti uji manusia**: kedua anotator adalah model yang sama (sub-agen Claude terpisah, masing-masing hanya membaca `PANDUAN_ANOTASI.md` dan sampelnya), sehingga kesepakatan cenderung terlalu tinggi.

## Kriteria lolos (ditetapkan sebelum putaran 1)

1. F1 *strict* antara anotator A dan B minimal 0,90.
2. Tidak ada pola beda berulang (jenis kasus yang sama di dua dokumen atau lebih). Kasus tunggal tidak ditambal agar definisi tidak menyesuaikan diri dengan sampel.
3. Nol kesalahan posisi karakter.
4. Setiap putaran memakai 30 dokumen baru dari LATIH, di luar 1.000 dokumen pilot dan bukan UJI. Maksimal 4 putaran.

## Hasil

| Putaran | Sampel | Panduan | A | B | Sama | F1 *strict* | Posisi salah | Pola berulang | Status |
|---|---|---|---|---|---|---|---|---|---|
| 0 | `SAMPEL_OBJEK_30` | v0.4 | 28 | 34 | 28 | 0,903 | 0 | Barang pengganti yang diterima korban (5 dokumen) | Gagal |
| 1 | 30 baru | v0.5 + aturan barang pengganti | 23 | 25 | 22 | 0,917 | 0 | Akun atau langganan digital (2 dokumen) | Gagal |
| 2 | 30 baru | v0.5 + aturan akun digital | 27 | 25 | 24 | 0,923 | 0 | Tidak ada | **Lolos** |

## Kasus tunggal yang tidak ditambal (dipantau di pilot)

- Barang dalam pengandaian (`siapa tau bisa buat beli lauk`), putaran 1.
- Barang yang dibeli tetapi rusak saat diterima (`beli nomor cantik, yang dikirim kartu yang sudah mati`), putaran 2.
- Batas model atau varian (`ls` lawan `ls plv`), putaran 2.
- Barang sebagai dalih pelaku (`minta uang untuk beli obat DBD`), putaran 2.

Bila salah satunya muncul berulang di pilot, catat sebagai putusan kasus (`PROTOKOL_ANOTASI.md` Bagian 13).
