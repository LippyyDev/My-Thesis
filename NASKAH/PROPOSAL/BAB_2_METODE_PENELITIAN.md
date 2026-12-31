# BAB II METODE PENELITIAN

## 2.1 Jenis Penelitian

Penelitian ini merupakan penelitian kuantitatif dengan metode eksperimen, yaitu dengan membandingkan beberapa susunan model ekstraksi entitas pada data, pembagian data, dan cara penilaian yang sama, sehingga perbedaan F1 yang muncul dapat dihubungkan dengan komponen yang ditambahkan atau diganti. Karena data yang dibutuhkan belum tersedia dalam bentuk berlabel, penelitian ini juga mencakup penyusunan *dataset* sebelum eksperimen dijalankan.

## 2.2 Waktu dan Lokasi Penelitian

Penelitian ini direncanakan berlangsung dari Januari sampai Maret 2027 di Departemen Teknik Informatika, Fakultas Teknik, Universitas Hasanuddin. Data dikumpulkan secara daring, sedangkan pelatihan model dijalankan pada Kaggle dan Google Colaboratory. Sebagian kegiatan awal sudah dikerjakan sebagai prapenelitian sampai Desember 2026, sehingga kegiatan tersebut ditampilkan dalam kolom tersendiri pada Tabel 2.1.

**Tabel 2.1 Rencana Jadwal Penelitian**

| Kegiatan | Prapenelitian (sampai Desember 2026) | Januari 2027 | Februari 2027 | Maret 2027 |
|---|:---:|:---:|:---:|:---:|
| Studi literatur | ✓ | ✓ | | |
| Pengumpulan, pembersihan, dan penyamaran data Play Store dan X | ✓ | ✓ | | |
| Pengumpulan, pembersihan, dan penyamaran data Facebook | | ✓ | | |
| Penyusunan leksikon | ✓ | | | |
| Pembagian data | ✓ (Play Store dan X) | ✓ (Facebook) | | |
| Penyusunan panduan dan label awal untuk uji coba anotasi | ✓ | | | |
| Uji kesepakatan, anotasi, dan pemeriksaan label | | ✓ | ✓ | |
| Perancangan dan implementasi model | | | ✓ | |
| Pengujian dan evaluasi | | | ✓ | ✓ |
| Analisis hasil dan penyusunan laporan | | | | ✓ |

## 2.3 Tahapan Penelitian

Penelitian ini dikerjakan melalui delapan tahap yang berurutan, seperti yang ditunjukkan pada Gambar 2.1. Pada tahap keenam terdapat putaran perbaikan, karena panduan anotasi akan direvisi jika kesepakatan antarpelabel belum tercapai.

![](GAMBAR/GAMBAR_2_1_TAHAPAN_PENELITIAN.png)

**Gambar 2.1 Tahapan Penelitian**

### 2.3.1 Studi Literatur dan Prapenelitian

Peneliti mengkaji penelitian tentang NER pada teks informal, entitas bertumpuk, fitur karakter, leksikon, dan dekoder berbasis *span*. Hasil kajian tersebut dipakai untuk menentukan celah penelitian dan rancangan awal model, kemudian dilanjutkan dengan prapenelitian pada kandidat keluhan dari Play Store dan X untuk memeriksa apakah empat karakteristik pada rumusan masalah memang ditemukan pada keluhan penipuan online. Pada prapenelitian ini juga disiapkan data awal dari Play Store dan X, leksikon, pembagian kedua data tersebut, serta label awal dari model kecerdasan buatan untuk uji coba anotasi.

### 2.3.2 Pengumpulan Data

Data dikumpulkan dari tiga sumber, yaitu ulasan aplikasi di Google Play Store, unggahan di X, dan unggahan di Facebook yang dapat diakses oleh publik. Ulasan yang diambil adalah ulasan berbintang satu dan dua, karena keluhan lebih mungkin ditemukan pada nilai yang rendah. Adapun unggahan di X dan Facebook akan dicari dengan kata kunci yang berkaitan dengan penipuan online, dan seluruh hasilnya disimpan bersama nama sumber serta tanggal pengambilannya.

### 2.3.3 Pembersihan dan Penyamaran Data

Pada tahap ini, teks yang sama atau hampir sama akan dikelompokkan sebagai duplikat, sedangkan teks yang terlalu pendek dan teks di luar bahasa Indonesia dibuang. Keluhan penipuan lalu dipilih dengan aturan yang mensyaratkan adanya cerita kejadian, pihak yang menipu, dan kerugian atau upaya yang mengarah pada kerugian, sedangkan ketepatan aturan tersebut akan diukur pada sampel acak yang diperiksa oleh manusia. Data pribadi seperti nama, nomor telepon, dan nomor rekening disamarkan dengan format yang setara sebelum teks dianotasi. Kata tidak baku sengaja tidak dinormalisasi, karena bentuk aslinya merupakan bagian dari masalah yang diteliti.

### 2.3.4 Penyusunan Leksikon Toleran

Leksikon disusun dari sumber di luar data penelitian, yaitu daftar penyelenggara pinjaman daring dari Otoritas Jasa Keuangan, daftar bank peserta BI-FAST dari Bank Indonesia, kode bank pada dokumentasi Xendit, nama penyedia transportasi daring yang disebut dalam berita tentang evaluasi Kementerian Perhubungan, dan nama aplikasi di Google Play Store yang ulasannya dikumpulkan. Peneliti sudah membaca sebagian data keluhan pada prapenelitian, sehingga nama yang hanya diketahui dari data tersebut tidak ditambahkan ke dalam leksikon supaya isinya tidak menyesuaikan diri dengan data uji. Setiap entri diberi tanda apakah namanya khas atau berupa kata umum menurut daftar kata KBBI, misalnya *dana*, supaya model dapat membedakan kecocokan yang kuat dan yang meragukan, kemudian isi leksikon ini dikunci sebelum data dibagi. Setelah itu, yang masih dapat disetel hanya ambang kemiripan pada Persamaan (1.3), yaitu dengan nilai awal 0,7 dan nilai akhir yang ditetapkan pada data validasi.

### 2.3.5 Pembagian Data

Data dibagi menjadi 70% data latih, 15% data validasi, dan 15% data uji dengan proporsi setiap sumber yang dijaga agar tetap serupa. Pembagian ini dilakukan menurut kelompok duplikat, sehingga teks yang hampir sama tidak akan tersebar ke data latih dan data uji.

Pembagian data Play Store dan X sudah dikunci pada prapenelitian dan tidak akan diubah. Data Facebook yang dikumpulkan setelahnya dibagi secara terpisah dengan proporsi yang sama, lalu ditambahkan ke setiap bagian. Jika suatu teks Facebook hampir sama dengan teks yang sudah ada, teks tersebut mengikuti bagian tempat kelompok lamanya berada. Dengan cara ini, dokumen yang sudah dipakai untuk uji coba anotasi tidak akan berpindah ke data uji.

Data uji baru dipakai setelah seluruh pengaturan model ditetapkan dengan data validasi. Setiap model dilatih dengan tiga benih acak (*random seed*), dan hasil dari setiap benih dinilai satu kali pada data uji tanpa dipakai lagi untuk mengubah model maupun pengaturannya.

### 2.3.6 Penyusunan Panduan dan Anotasi Data

Tahap ini dimulai dengan penyusunan panduan anotasi yang memuat definisi, batas rentang, dan contoh untuk lima tipe entitas pada Tabel 1.1. Panduan tersebut kemudian diuji pada tahap percobaan (*pilot*), yaitu ketika peneliti dan pemeriksa kedua melabeli dokumen yang sama secara terpisah tanpa melihat label dari model kecerdasan buatan. Dokumen untuk percobaan ini hanya diambil dari luar data uji, supaya aturan anotasi tidak disesuaikan dengan data yang akan dinilai. Kesepakatan keduanya dihitung dengan F1, karena pada penandaan rentang teks jumlah kasus negatifnya tidak dapat ditentukan sehingga koefisien kappa sulit untuk dipakai (Hripcsak & Rothschild, 2005).

Batas kelulusan ditetapkan sebelum kesepakatan dihitung dan berlaku untuk setiap tipe entitas. Suatu tipe dinyatakan lulus jika F1 mencapai 0,80, sedangkan tipe dengan F1 dari 0,67 sampai di bawah 0,80 dinyatakan lulus bersyarat sehingga aturannya diperbaiki tanpa mengulang seluruh percobaan. Jika F1 di bawah 0,67, aturan untuk tipe tersebut diperbaiki dan percobaan diulang pada dokumen yang baru, paling banyak dua putaran. Tipe yang tetap tidak mencapai batas setelah dua putaran akan dipertahankan, dan nilai kesepakatannya dilaporkan apa adanya.

Setelah panduan dikunci, label awal untuk seluruh data dibuat oleh model kecerdasan buatan berdasarkan panduan tersebut, kemudian diperiksa oleh manusia. Pemeriksaan ini mencakup seluruh dokumen pada data uji, sedangkan pada data latih hanya dilakukan pada sampel acak. Persentase label yang dikoreksi oleh pemeriksa akan dilaporkan sebagai ukuran mutu label, sehingga keterbatasan data latih dapat dinilai secara terbuka. Pemeriksa yang melihat label awal dapat cenderung mengikuti label tersebut, sehingga kesepakatan pada tahap percobaan diukur dari label yang dibuat tanpa bantuan model.

### 2.3.7 Perancangan dan Implementasi Model

Arsitektur dirancang berdasarkan MGBERT-Pointer (L. Zhang et al., 2024) dengan perubahan pada Tabel 1.4. Peneliti kemudian menulis model tersebut dengan bahasa Python dan pustaka PyTorch, lalu memeriksa setiap komponen secara terpisah sebelum digabungkan menjadi model yang utuh seperti yang diuraikan pada Bagian 2.5.

### 2.3.8 Pengujian, Analisis, dan Penyusunan Laporan

Semua model dilatih dan diuji sesuai dengan skenario pada Bagian 2.5.3, lalu hasilnya dianalisis untuk menjawab hipotesis penelitian. Kesalahan model terbaik juga akan dikelompokkan menjadi batas rentang yang keliru, tipe yang keliru, entitas yang terlewat, dan entitas yang seharusnya tidak ada. Seluruh hasil, termasuk hasil yang tidak mendukung hipotesis, dituliskan di dalam laporan tesis.

## 2.4 Instrumen Penelitian

### 2.4.1 Perangkat Keras

Perangkat keras yang dipakai terdiri atas laptop untuk pengolahan data dan penulisan kode, serta GPU pada layanan komputasi awan untuk pelatihan model, seperti yang dirinci pada Tabel 2.2, sedangkan perangkat lunak yang dipakai disajikan pada Tabel 2.3.

**Tabel 2.2 Perangkat Keras Penelitian**

| No | Komponen | Spesifikasi |
|---|---|---|
| 1 | Laptop | Lenovo LOQ 15IRX9 |
| 2 | Prosesor | Intel Core i5-13450HX |
| 3 | RAM | 28 GB DDR5 |
| 4 | GPU pelatihan | GPU yang tersedia di Kaggle dan Google Colaboratory, misalnya NVIDIA Tesla T4 16 GB |

### 2.4.2 Perangkat Lunak

**Tabel 2.3 Perangkat Lunak Penelitian**

| No | Perangkat lunak | Fungsi |
|---|---|---|
| 1 | Python | Bahasa pemrograman utama |
| 2 | PyTorch | Pembuatan dan pelatihan model |
| 3 | Hugging Face Transformers | Pemakaian IndoBERT dan IndoBERTweet |
| 4 | Pandas dan NumPy | Pengolahan data |
| 5 | Matplotlib | Pembuatan grafik |
| 6 | Kaggle dan Google Colaboratory | Pelatihan dan pengujian model |
| 7 | GitHub | Penyimpanan kode dan pencatatan versi |

### 2.4.3 Data

Data penelitian ini berupa teks keluhan penipuan online dari tiga sumber yang telah disebutkan pada Bagian 2.3.2. Setiap dokumen berisi teks yang sudah disamarkan, nama sumber, kelompok duplikat, dan daftar entitas beserta posisi awal, posisi akhir, dan tipenya. Jumlah dokumen akhir akan dilaporkan setelah tahap pembersihan dan anotasi selesai.

## 2.5 Perancangan Sistem

### 2.5.1 Gambaran Umum Arsitektur

Sistem pada penelitian ini terdiri atas tiga fase yang ditunjukkan pada Gambar 2.2, yaitu persiapan data, pelatihan dan validasi, serta pengujian. Fase persiapan data mengikuti tahapan pada Bagian 2.3.2 sampai 2.3.6 dan menghasilkan data latih, data validasi, dan data uji yang sudah diberi label. Pada fase pelatihan dan validasi, setiap model dilatih dengan data latih, kemudian dinilai dengan data validasi. Jika pengaturan terbaik belum diperoleh, pengaturan model tersebut disetel dan pelatihannya diulang, sedangkan model dengan pengaturan terbaik akan dikunci.

Fase pengujian memakai model yang sudah dikunci untuk mengekstraksi entitas dari data uji, lalu hasilnya dinilai dengan F1 dan dipakai untuk menguji hipotesis. Hasil pada fase ini tidak dipakai lagi untuk memperbaiki model, sehingga data uji tetap dapat menunjukkan kemampuan model pada teks yang belum pernah dipakai dalam pelatihan maupun penyetelan.

![](GAMBAR/GAMBAR_2_2_ALUR_SISTEM.png)

**Gambar 2.2 Alur Sistem Penelitian**

### 2.5.2 Perancangan Model

Gambar 2.3 menunjukkan perbandingan antara MGBERT-Pointer (L. Zhang et al., 2024) sebagai arsitektur rujukan pada baris atas dan arsitektur usulan pada baris bawah. Label *baseline* pada gambar tersebut merujuk pada arsitektur asal rancangan ini, sedangkan *baseline* dalam percobaan adalah M2 pada Tabel 2.4. Pada arsitektur usulan, teks keluhan lebih dahulu dipecah menjadi *subword* dan diproses oleh lapisan pertama IndoBERTweet. Keluaran dari lapisan ini kemudian diperkaya dengan informasi dari CharCNN dan Leksikon Toleran, lalu diteruskan ke lapisan kedua sampai kedua belas. Setelah itu, Efficient GlobalPointer memberikan skor untuk setiap *span* dan mengeluarkan entitas beserta tipenya.

![](GAMBAR/GAMBAR_2_3_PERBANDINGAN_ARSITEKTUR.png)

**Gambar 2.3 Perbandingan Arsitektur MGBERT-Pointer dan Arsitektur Usulan**

**Masukan.** Teks yang melebihi panjang masukan *encoder* dipotong menjadi beberapa jendela yang saling tumpang tindih, kemudian posisi entitas dari setiap jendela dikembalikan ke posisi pada teks asli dan entitas yang sama digabungkan. Ukuran jendela tersebut akan ditetapkan pada data validasi dan dibuat sama untuk semua model.

**Penggabungan fitur.** CharCNN menghasilkan vektor huruf $\mathbf{r}_{w(i)}$ untuk kata tempat token $i$ berada, sesuai dengan Persamaan (1.1) dan (1.2). Leksikon Toleran mencocokkan potongan satu sampai tiga kata dengan entri leksikon memakai Persamaan (1.3), lalu menghasilkan vektor $\mathbf{v}_i$ untuk token yang cocok. Keduanya ditambahkan ke keluaran lapisan pertama $\mathbf{h}_i^{(1)}$:

$$\tilde{\mathbf{h}}_i^{(1)} = \mathbf{h}_i^{(1)} + \mathbf{P}_c \mathbf{r}_{w(i)} + m_i \mathbf{P}_l \mathbf{v}_i \tag{2.1}$$

Pada Persamaan (2.1), $\mathbf{P}_c$ dan $\mathbf{P}_l$ adalah matriks proyeksi, sedangkan $m_i$ bernilai 1 jika token $i$ cocok dengan leksikon dan 0 jika tidak. Vektor $\mathbf{v}_i$ memuat informasi tentang entri yang cocok, jenis kecocokannya, dan tanda nama khas atau kata umum. Kedua matriks proyeksi diberi nilai awal nol, sehingga pada awal pelatihan model bekerja sama seperti IndoBERTweet yang tidak memakai fitur tambahan. Selama pelatihan, sebagian nilai $m_i$ dijadikan nol secara acak supaya model tidak terlalu bergantung pada leksikon, dengan peluang yang ditetapkan pada data validasi.

**Dekoder dan pelatihan.** Skor setiap *span* dihitung dengan Persamaan (1.6), dan *span* dengan skor di atas nol dikeluarkan sebagai entitas, sedangkan pelatihannya memakai fungsi *loss* pada Persamaan (1.7). *Learning rate* dipilih dari nilai $1 \times 10^{-5}$, $2 \times 10^{-5}$, $3 \times 10^{-5}$, dan $5 \times 10^{-5}$ berdasarkan F1 *micro* pada data validasi, dan pelatihan dihentikan ketika F1 tersebut tidak lagi meningkat, dengan jumlah percobaan penyetelan yang dibuat sama untuk semua model supaya perbandingannya adil.

### 2.5.3 Skenario Percobaan

Percobaan ini terdiri atas delapan model yang diberi kode M1 sampai M8, dengan huruf M sebagai singkatan dari model, seperti yang disajikan pada Tabel 2.4. Setiap komponen ditambahkan atau diganti satu per satu terhadap *baseline*, sehingga pengaruh dari setiap komponen tersebut dapat dilihat secara terpisah sebelum digabungkan pada model yang diusulkan.

**Tabel 2.4 Skenario Percobaan**

| Kode | Model | Tujuan |
|---|---|---|
| M1 | IndoBERT + Efficient GlobalPointer | Pembanding *encoder* |
| M2 | IndoBERTweet + Efficient GlobalPointer | *Baseline* untuk M3 sampai M8 |
| M3 | IndoBERTweet + CRF | Pembanding dekoder |
| M4 | M2 + CharCNN | Mengukur pengaruh CharCNN |
| M5 | M2 + Leksikon Toleran | Mengukur pengaruh Leksikon Toleran |
| M6 | M2 + leksikon dengan pencocokan persis | Membandingkan pencocokan toleran dan persis |
| M7 | Normalisasi teks + M2 | Membandingkan penanganan di dalam model dengan normalisasi |
| M8 | M2 + CharCNN + Leksikon Toleran | Model yang diusulkan |

Model pada Tabel 2.4 dibandingkan secara berpasangan, supaya pengaruh dari setiap perubahan dapat dilihat melalui selisih F1. Perbandingan M2 dengan M1 menunjukkan *encoder* yang lebih sesuai untuk teks keluhan penipuan, sedangkan perbandingan M2 dengan M3 menunjukkan pengaruh dekoder. Pengaruh CharCNN dilihat dari selisih M4 terhadap M2, dan pengaruh Leksikon Toleran dilihat dari selisih M5 terhadap M2. Selisih M5 terhadap M6 kemudian menunjukkan apakah pencocokan yang toleran lebih baik daripada pencocokan yang persis.

Model usulan M8 dibandingkan dengan M2 untuk menguji hipotesis penelitian. Perbandingan M8 dengan M4 dan M5 dipakai untuk melihat apakah gabungan kedua komponen lebih baik daripada setiap komponen yang dipakai sendiri. Adapun perbandingan M8 dengan M7 menunjukkan apakah kata tidak baku lebih baik ditangani di dalam model atau dinormalisasi lebih dahulu sebagai tahap yang terpisah. Alat normalisasi untuk M7 ditetapkan sebelum percobaan dan tidak disusun dari data penelitian. Karena M8 juga memakai leksikon, selisih keduanya tidak ditafsirkan sebagai pengaruh normalisasi saja.

Pada M3, entitas bertumpuk diratakan dengan mengambil rentang yang paling luar karena CRF hanya mengenal satu label per token, tetapi penilaiannya tetap memakai label asli yang bertumpuk. Jika M1 lebih baik daripada M2 pada data validasi, IndoBERT akan dipakai sebagai *encoder* pada M3 sampai M8 dan nama model disesuaikan, sedangkan hipotesis diuji dengan *encoder* yang terpilih.

### 2.5.4 Evaluasi Hasil

Ukuran utama penelitian ini adalah F1 *micro* dengan pencocokan ketat pada Persamaan (1.8). Adapun presisi, *recall*, F1 *macro*, dan F1 untuk setiap tipe entitas dilaporkan sebagai ukuran pendukung. F1 juga akan dihitung pada empat kelompok yang mewakili karakteristik teks, yaitu teks dengan kata tidak baku, nama yang ditulis dengan ejaan berbeda, nominal tidak baku, dan entitas bertumpuk. Untuk melihat risiko leksikon, *recall* dihitung terpisah pada nama yang tidak ada di dalam leksikon. Leksikon juga memuat nama aplikasi yang ulasannya dikumpulkan, sehingga manfaatnya pada data Play Store dapat terlihat lebih besar daripada pada sumber lain. Karena itu, F1 dilaporkan pula untuk setiap sumber data. Hasil setiap model akan disajikan dengan format pada Tabel 2.5, yaitu berupa rata-rata dan simpangan baku dari tiga benih acak.

**Tabel 2.5 Format Penyajian Hasil Pengujian**

| Model | Presisi | *Recall* | F1 *micro* | F1 *macro* |
|---|:---:|:---:|:---:|:---:|
| M1 (IndoBERT) | | | | |
| M2 (*baseline*) | | | | |
| M3 (CRF) | | | | |
| M4 (+CharCNN) | | | | |
| M5 (+Leksikon Toleran) | | | | |
| M6 (+leksikon persis) | | | | |
| M7 (+normalisasi) | | | | |
| M8 (usulan) | | | | |

Hipotesis penelitian diuji dengan membandingkan M8 dan M2, yaitu dengan menghitung selisih F1 *micro* keduanya melalui *paired bootstrap* pada tingkat dokumen. Pada cara ini, dokumen uji diambil ulang secara acak dengan pengembalian, lalu selisih kedua model dihitung kembali pada setiap pengulangan (Efron & Tibshirani, 1994). Hipotesis diterima jika rata-rata selisihnya positif dan interval kepercayaan 95% tidak memuat nol. Jika syarat tersebut tidak terpenuhi, hipotesis dinyatakan tidak didukung oleh data dan hasilnya tetap dilaporkan. Aturan ini ditetapkan sebelum percobaan dijalankan dan tidak diubah setelah hasilnya diketahui, sedangkan perbandingan antarmodel lainnya dilaporkan sebagai analisis pendukung.
