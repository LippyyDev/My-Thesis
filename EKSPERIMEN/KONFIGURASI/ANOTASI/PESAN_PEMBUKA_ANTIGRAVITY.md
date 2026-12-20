# Pesan Pembuka untuk Agen Antigravity

Aturan orkestrator dimuat otomatis di setiap giliran dari `.agents/rules/ORKESTRATOR_ANOTASI.md` (`trigger: always_on`), jadi tidak perlu ditempel lagi. Di awal setiap percakapan baru, cukup kirim teks di dalam kotak, dengan nama model dan nomor batch diisi.

```
Model yang kupakai: <NAMA MODEL PERSIS SEPERTI DI PEMILIH MODEL>

Kerjakan batch <N> sampai <M>, laporkan per batch.
```

Contoh:

```
Model yang kupakai: Gemini Neon High

Kerjakan batch 1.
```

Bila agen tampak tidak mengenal aturannya (misalnya menganotasi sendiri tanpa ANOTATOR_NER), hentikan, pastikan folder sudah dipercaya dan `git pull` sudah dijalankan, lalu buka percakapan baru.
