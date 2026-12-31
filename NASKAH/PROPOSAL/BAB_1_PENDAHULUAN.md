# BAB I PENDAHULUAN

## 1.1 Latar Belakang

Ekstraksi informasi bertujuan untuk mengubah teks bebas menjadi data yang terstruktur, dan salah satu tugas utamanya adalah ekstraksi entitas atau *named entity recognition* (NER), yaitu tugas untuk mengenali entitas di dalam teks lalu menggolongkannya ke dalam kelas yang telah ditetapkan (Seow et al., 2025). Tugas ini lebih sulit dikerjakan pada teks informal, seperti *tweet* dan komentar pengguna, karena teksnya pendek dan memuat banyak derau (*noise*) (Li et al., 2022). Pada *tweet* berbahasa Indonesia, Wintaka et al. (2019) memperoleh F1 sebesar 86,13% untuk teks formal, sedangkan untuk teks informal hanya 81,17%. Selisih sekitar lima poin ini sejalan dengan kesulitan tersebut.

Keluhan penipuan online termasuk teks informal yang isinya penting untuk diolah. Kerugian akibat penipuan yang dilaporkan melalui Indonesia Anti-Scam Centre sejak 22 November sampai akhir tahun 2024 mencapai Rp309,5 miliar, sedangkan yang dapat dicegah sebesar Rp83,6 miliar atau 27,01% (Arifman et al., 2026). Angka tersebut hanya mencakup kasus yang dilaporkan, padahal tidak semua kejadian penipuan sampai ke jalur resmi. Di Belanda, misalnya, Koning et al. (2025) menemukan bahwa dari 608 kejadian penipuan yang dialami responden panel, hanya 11,8% yang dilaporkan ke polisi. Keluhan yang ditulis di luar jalur resmi karena itu dapat menjadi sumber informasi tambahan tentang penipuan.

Salah satu tempat pengguna menuliskan keluhan tersebut adalah ulasan aplikasi. Cheng et al. (2026) meneliti 54.763 ulasan tentang hadiah uang (*red packet*) pada aplikasi di Google Play dan tiga toko aplikasi Tiongkok, lalu 33,2% di antaranya digolongkan oleh model mereka sebagai keluhan penipuan. Pengguna menceritakan bentuk penipuan yang dialaminya, seperti hadiah yang tidak pernah diberikan dan uang yang sulit dicairkan. Data tersebut tidak dikhususkan untuk Indonesia, sehingga hanya dipakai untuk menunjukkan bahwa ulasan aplikasi dapat memuat pengalaman penipuan. Teks semacam ini ditulis bebas di luar jalur pelaporan, sehingga berbeda dari aduan pidana daring berbahasa Belanda yang diteliti oleh Schraagen et al. (2017). Informasi tentang pelaku, nominal, platform, modus, dan objek penipuan karena itu tersebar di dalam narasi dan sulit untuk dikumpulkan secara manual dalam jumlah besar.

Cara pengguna menuliskan keluhan menimbulkan masalah tersendiri bagi model NER. Arifman et al. (2026) mencatat bahwa pengguna media sosial di Indonesia membahas kejahatan siber dengan bahasa informal dan slang tanpa istilah yang terstruktur. Pada Twitter berbahasa Indonesia, Wibowo et al. (2021) menemukan 14,6% kata yang berada di luar kosakata, jauh di atas berita Kompas yang hanya 1,5%. Bentuk tidak baku itu antara lain berasal dari penghilangan vokal (*jgn*) dan pemendekan kata (*inet*). Nama entitas pun ikut ditulis dengan kata tidak baku (Kurniawan & Louvan, 2018), dan pada keluhan penipuan hal serupa dapat terjadi pada nama platform (*buka lapak*, *tokped*, *shoppe*).

Dua karakteristik lainnya berkaitan dengan angka dan susunan entitas. Pada diskusi keuangan berbahasa Indonesia, Dave & Chowanda (2024) menemukan nominal yang ditulis dengan banyak format (*5 juta*, *Rp8.750.000*, *2 M*), sehingga pola rupiah baku tidak cukup untuk mengenalinya. Entitas juga dapat bertumpuk, yaitu satu entitas berada di dalam entitas lain. Pada frasa *tf dulu 100k*, misalnya, *100k* adalah NOMINAL yang sekaligus menjadi bagian dari MODUS, sedangkan pelabelan per token hanya dapat memberikan satu label untuk kata tersebut. Berdasarkan uraian tersebut, penelitian ini memusatkan pengujian pada empat karakteristik, yaitu kata tidak baku, variasi penulisan nama, nominal tidak baku, dan entitas bertumpuk.

Penelitian NER bahasa Indonesia sudah menjangkau beberapa domain. Dave & Chowanda (2024) membangun *dataset* IPerFEX-2023 untuk entitas keuangan pribadi dengan model IndoBERT-BiGRU-CRF dan memperoleh F1 terbaik sebesar 0,73, tetapi nilainya turun 0,04 poin setelah 552 kalimat ditambahkan ke data latih. Yulianti et al. (2024) membandingkan beberapa model *transformer* pada putusan pengadilan dan memperoleh F1 tertinggi 0,9295 dengan XLM-R. Zainuddin et al. (2025) menggabungkan Transformer, Word2Vec, *attention*, dan Bi-LSTM pada berita online dengan F1 sebesar 85,11%, tetapi berita dan putusan pengadilan sama-sama ditulis dengan bahasa formal. Tinjauan Budi & Suryono (2023) atas NER pada *dataset* berbahasa Indonesia juga belum mencantumkan domain penipuan, dan Dave & Chowanda (2024) menyebut bahwa penelitian NER Indonesia pada domain khusus masih minim.

Di luar bahasa Indonesia, sebagian dari empat karakteristik tersebut sudah ditangani oleh arsitektur yang berbeda-beda. Plank et al. (2020) mengerjakan entitas bertumpuk pada teks berita dan media sosial berbahasa Denmark, tetapi kata tidak baku ditangani lewat normalisasi leksikal sebagai tahap yang terpisah dari model. Pada media sosial berbahasa Sinhala, Priyadarshana & Ranathunga (2022) mengembangkan HelaNER 2.0 dengan fitur karakter untuk mengenali batas entitas, tetapi penulisan nominal tidak dilaporkan. L. Zhang et al. (2024) mengusulkan MGBERT-Pointer yang menyisipkan adaptor karakter, entitas, dan leksikon ke dalam BERT dengan Efficient GlobalPointer sebagai dekoder. Model ini baru dievaluasi pada empat *dataset* bahasa Mandarin, dan penulisnya mengakui bahwa informasi yang disisipkan masih memuat redundansi. X. Zhang et al. (2025) juga memakai Efficient GlobalPointer bersama gabungan fitur karakter dan kata, tetapi pada teks medis berbahasa Mandarin. Sejauh penelusuran literatur yang telah dilakukan, belum ditemukan satu arsitektur yang dievaluasi pada keempat karakteristik tersebut sekaligus.

Berdasarkan celah tersebut, penelitian ini menggabungkan empat komponen yang masing-masing ditujukan untuk karakteristik yang berbeda. IndoBERTweet dipakai sebagai calon *encoder* karena dilatih lanjut dengan teks Twitter berbahasa Indonesia (Koto et al., 2021), dan akan dibandingkan dengan IndoBERT. CharCNN membaca susunan huruf di dalam kata, sehingga bentuk seperti *shoppe* dan *2jt* diharapkan tetap dapat dikenali. Leksikon Toleran mencocokkan nama berdasarkan kemiripan huruf, dengan prinsip yang sudah dipakai pada NER oleh Cohen & Sarawagi (2004), supaya *buka lapak* tetap terhubung dengan *bukalapak*. Efficient GlobalPointer menilai setiap potongan teks sebagai kandidat entitas, sehingga dua entitas yang bertumpuk dapat dikeluarkan sekaligus (L. Zhang et al., 2024).

Setiap komponen tersebut sudah dikenal dalam literatur, sehingga yang diuji oleh penelitian ini adalah gabungannya dalam satu model pada teks informal berbahasa Indonesia. Gabungan ini diduga meningkatkan F1 dibandingkan IndoBERTweet dengan Efficient GlobalPointer saja. Dugaan itu akan diuji melalui ablasi, dan hasilnya akan dilaporkan apa adanya termasuk jika ada komponen yang tidak meningkatkan F1. Karena *dataset* NER untuk keluhan penipuan online berbahasa Indonesia belum ditemukan, penelitian ini juga menyusun *dataset* dengan lima tipe entitas, yaitu PELAKU, NOMINAL, PLATFORM, MODUS, dan OBJEK.

Berdasarkan uraian tersebut, maka penelitian ini mengangkat judul "Ekstraksi Informasi pada Teks Keluhan Penipuan Online Menggunakan IndoBERTweet, CharCNN, Leksikon Toleran, dan Efficient GlobalPointer". Hasilnya diharapkan dapat membantu mengubah keluhan yang tersebar menjadi data terstruktur untuk memetakan modus penipuan dan platform yang sering dicatut.

## 1.2 Kajian Teori

### 1.2.1 *Named Entity Recognition*

*Named entity recognition* (NER) adalah tugas untuk menemukan entitas di dalam teks dan menggolongkannya ke dalam kelas yang telah ditetapkan (Seow et al., 2025). Untuk teks yang terdiri atas $n$ token, keluarannya dapat ditulis sebagai himpunan triplet $(i, j, t)$, dengan $i$ sebagai posisi token awal, $j$ sebagai posisi token akhir, dan $t$ sebagai tipe entitas, sedangkan potongan teks dari $i$ sampai $j$ disebut rentang atau *span*. Penelitian ini memakai lima tipe entitas yang disusun untuk keluhan penipuan, seperti yang ditunjukkan pada Tabel 1.1. Istilah ekstraksi entitas dipakai bergantian dengan NER, karena tipe seperti MODUS tidak berupa nama diri.

**Tabel 1.1 Tipe Entitas pada Penelitian Ini**

| Tipe | Isi | Contoh |
|---|---|---|
| PELAKU | Pihak yang menipu atau menyamar, berupa peran, nama, atau nomor pengenal | *CS Shopee*, *penjual* |
| NOMINAL | Ungkapan jumlah uang, baik baku maupun tidak baku | *Rp500.000*, *2jt* |
| PLATFORM | Nama aplikasi, situs, atau layanan digital | *Shopee*, *buka lapak* |
| MODUS | Cara, dalih, atau perbuatan pelaku untuk memperdaya korban | *suruh tf 2jt* |
| OBJEK | Barang atau jasa yang ditawarkan, dipesan, atau dibeli | *iphone 13*, *tiket konser* |

Cara yang umum dipakai untuk NER adalah pelabelan urutan (*sequence labeling*) dengan skema BIO (*Beginning, Inside, Outside*). Pada skema ini setiap token diberi satu label, yaitu B untuk awal entitas, I untuk bagian dalamnya, dan O untuk token di luar entitas. Lapisan *conditional random field* (CRF) sering ditambahkan supaya urutan label yang dihasilkan tetap sah, misalnya pada model IndoBERT-BiGRU-CRF yang dibuat oleh Dave & Chowanda (2024). Cara lain adalah menilai setiap *span* secara langsung sebagai kandidat entitas, dan cara inilah yang dibahas pada Bagian 1.2.6.

Pada teks informal, kata tidak baku dapat ditangani dengan dua cara. Cara pertama adalah normalisasi, yaitu mengubah kata tidak baku ke bentuk bakunya sebelum teks masuk ke model, seperti yang dilakukan oleh Plank et al. (2020). Cara kedua adalah membuat model membaca bentuk aslinya dengan bantuan fitur tambahan, dan cara inilah yang dipilih oleh penelitian ini dengan normalisasi sebagai pembandingnya.

### 1.2.2 Entitas Bertumpuk

Entitas bertumpuk (*nested entity*) adalah entitas yang berada di dalam entitas lain (Wang et al., 2022), dan jenis entitas ini cukup sering ditemukan pada korpus yang banyak dipakai dalam penelitian NER. Li et al. (2022) mencatat bahwa 17% entitas pada korpus GENIA berada di dalam entitas lain, sedangkan pada korpus ACE sekitar 30% kalimatnya memuat entitas bertumpuk. Pada penelitian ini, entitas bertumpuk dibatasi pada dua pola, yaitu PLATFORM di dalam PELAKU dan NOMINAL di dalam MODUS, seperti yang dicontohkan pada Gambar 1.1.

![](GAMBAR/GAMBAR_1_1_ENTITAS_BERTUMPUK.png)

**Gambar 1.1 Contoh Entitas Bertumpuk dan Pelabelan BIO**

Pada Gambar 1.1, token *Shopee* termasuk PLATFORM dan juga bagian dari PELAKU, sedangkan skema BIO hanya menyediakan satu label untuk token itu sehingga salah satu entitasnya harus dihilangkan. Penelitian ini memakai penilaian *span*, karena setiap *span* dinilai sendiri sehingga dua entitas yang bertumpuk dapat dikeluarkan bersama. Tingkat kemunculan entitas bertumpuk pada keluhan penipuan sendiri belum diketahui karena *dataset* berlabelnya belum tersedia.

### 1.2.3 Model Bahasa Pralatih untuk Bahasa Indonesia

*Bidirectional Encoder Representations from Transformers* (BERT) menghasilkan representasi token berdasarkan konteks di sebelah kiri dan kanannya, sehingga kata yang sama dapat memiliki vektor yang berbeda pada kalimat yang berbeda (Devlin et al., 2019). Sifat ini diperlukan untuk kata seperti *dana*, yang dapat berarti uang atau nama dompet digital. Sebelum masuk ke model, teks dipecah menjadi *subword* oleh *tokenizer* WordPiece, sehingga kata yang tidak ada di dalam kosakata tetap dapat diproses sebagai beberapa potongan.

Untuk bahasa Indonesia, Wilie et al. (2020) melatih IndoBERT dengan korpus Indo4B yang berukuran 23,43 GB dan berisi sekitar 3,58 miliar kata dari teks web, berita, Wikipedia, takarir film, dan juga Twitter. Versi dasarnya memiliki 12 lapisan, representasi berdimensi 768, dan 124,5 juta parameter. Meski demikian, IndoBERT tidak selalu lebih baik daripada model multibahasa. Pada tugas pelabelan urutan, rata-rata F1 IndoBERT dasar sebesar 77,47, di atas mBERT yang mencapai 76,36 tetapi di bawah XLM-R dasar yang mencapai 79,76 (Wilie et al., 2020).

IndoBERTweet dikembangkan oleh Koto et al. (2021) dari IndoBERT versi lain yang dilatih dengan Wikipedia, berita, dan korpus web. Model tersebut dilatih lanjut dengan 26 juta *tweet* atau sekitar 409 juta token, dan 14.584 dari 31.984 kosakatanya adalah kosakata baru dari Twitter. Tabel 1.2 menunjukkan bahwa hasilnya pada NER belum lebih tinggi daripada model asalnya, karena pada *tweet* informal IndoBERTweet yang dilatih lanjut dan IndoBERT asalnya sama-sama memperoleh F1 sebesar 86,9. Angka pada makalah itu juga tidak disertai simpangan baku, sehingga penelitian ini membandingkan kembali IndoBERT dan IndoBERTweet pada data keluhan penipuan.

**Tabel 1.2 F1 NER pada *Tweet* Berbahasa Indonesia (Koto et al., 2021)**

| Model | Formal | Informal |
|---|---|---|
| IndoBERT asal IndoBERTweet | 88,0 | 86,9 |
| IndoBERTweet, dilatih dari awal (1 juta langkah) | 88,1 | 85,4 |
| IndoBERTweet, dilatih lanjut (200 ribu langkah) | 87,7 | 86,9 |

Pemecahan kata juga berpengaruh pada angka, seperti *9,323.0* yang dipecah oleh BERT menjadi lima *subword* (Loukas et al., 2022). Pada penelitian tersebut, BERT memperoleh F1 75,1, lalu naik menjadi 79,4 setelah setiap angka diganti dengan pola bentuknya. Hasil ini berasal dari laporan keuangan berbahasa Inggris, tetapi menunjukkan bahwa bentuk tulisan angka dapat membantu NER, dan bentuk tulisan itulah yang dibaca oleh fitur karakter.

### 1.2.4 Fitur Karakter dengan CharCNN

CharCNN adalah jaringan konvolusi yang membaca susunan huruf di dalam sebuah kata untuk menghasilkan satu vektor kata. Ma & Hovy (2016) memakainya pada NER bahasa Inggris untuk menangkap informasi morfologi, seperti awalan dan akhiran. Penambahan CharCNN pada model BLSTM di penelitian tersebut menaikkan F1 data uji CoNLL-2003 dari 87,00 menjadi 89,36. Pada keluhan penipuan, susunan huruf dapat memberikan petunjuk yang berbeda, misalnya pola angka yang diikuti *jt* atau *rb* pada nominal dan kemiripan huruf antara *shoppe* dan *shopee*.

![](GAMBAR/GAMBAR_1_2_CHARCNN.png)

**Gambar 1.2 Cara CharCNN Membaca Kata**

Alur pada Gambar 1.2 dimulai dengan mengubah setiap huruf $c_1, \dots, c_m$ dari sebuah kata menjadi vektor $\mathbf{e}_1, \dots, \mathbf{e}_m$. Filter konvolusi dengan lebar $k$ kemudian digeser di sepanjang huruf, dan nilai terbesar dari setiap filter diambil dengan *max pooling*:

$$\mathbf{u}^{(k)}_p = f\left(\mathbf{W}^{(k)} [\mathbf{e}_p; \dots; \mathbf{e}_{p+k-1}] + \mathbf{b}^{(k)}\right) \tag{1.1}$$

$$\mathbf{r}_w = \left[\max_p \mathbf{u}^{(k_1)}_p; \max_p \mathbf{u}^{(k_2)}_p; \dots\right] \tag{1.2}$$

Pada Persamaan (1.1) dan (1.2), $f$ adalah fungsi aktivasi, $\mathbf{W}^{(k)}$ dan $\mathbf{b}^{(k)}$ adalah bobot dan bias yang dilatih, sedangkan $\mathbf{r}_w$ adalah vektor huruf untuk kata $w$. Beberapa lebar filter dapat dipakai sekaligus supaya pola huruf yang pendek dan panjang sama-sama terbaca.

Pada bahasa Indonesia, bukti terdekat berasal dari Kurniawan & Louvan (2018) yang meneliti NER pada teks percakapan. Model dengan fitur karakter pada penelitian tersebut mengungguli model yang hanya memakai vektor kata sampai sekitar 4 poin F1, dan sampai sekitar 15 poin untuk entitas yang memuat kata di luar kosakata. Fitur karakternya dibentuk dengan LSTM, sehingga manfaat CharCNN pada teks informal berbahasa Indonesia belum dapat disimpulkan dari hasil itu.

Manfaat CharCNN di atas *encoder* berbasis *transformer* tampaknya lebih kecil daripada di atas BLSTM, karena Zheng et al. (2024) memperoleh F1 89,57 ketika memadukan CharCNN dengan DistilBioBERT pada korpus BC5CDR-Disease, sedangkan DistilBioBERT saja memperoleh 89,29. Selisih 0,28 poin itu berasal dari teks biomedis formal berbahasa Inggris, sehingga manfaatnya pada keluhan penipuan akan diuji melalui ablasi. CharCNN juga memiliki batas, karena huruf dibaca per kata sehingga *buka* dan *lapak* menghasilkan dua vektor yang terpisah.

### 1.2.5 Leksikon pada NER dan Leksikon Toleran

Leksikon adalah daftar kata atau nama yang disiapkan di luar data latih untuk membantu model mengenali entitas. W. Liu et al. (2021) memasukkan informasi leksikon langsung ke dalam lapisan bawah BERT melalui *Lexicon Adapter* pada model LEBERT untuk teks bahasa Mandarin. Rancangan ini kemudian dikembangkan oleh X. Liu et al. (2024) pada SLEBERT dan oleh L. Zhang et al. (2024) pada MGBERT-Pointer.

Pemakaian leksikon membawa dua risiko, dan yang pertama adalah kata leksikon yang saling berkonflik. Pada data latih OntoNotes, proporsi kata semacam ini sebesar 20,57% dengan LEBERT dan turun menjadi 2,80% dengan SLEBERT (X. Liu et al., 2024). Risiko kedua adalah ketergantungan model yang berlebihan pada leksikon. Yang et al. (2016) menemukan bahwa daftar nama yang besar membuat model kurang belajar dari konteks, sehingga kinerjanya turun pada entitas yang tidak ada di dalam daftar. Mereka menekan bobot fitur daftar nama saat pelatihan, dan F1 pada NER Twitter naik dari 64,67 menjadi 69,38. Berdasarkan temuan tersebut, penelitian ini juga membatasi pengaruh leksikon saat pelatihan dan mengukur *recall* untuk nama di luar leksikon.

Pencocokan leksikon yang persis akan melewatkan nama yang ditulis dengan ejaan berbeda. Cohen & Sarawagi (2004) mengatasinya dengan memasukkan nilai kemiripan antara kandidat entitas dan isi kamus ke dalam model NER. Leksikon Toleran pada penelitian ini memakai prinsip yang sama, tetapi teks dan entri leksikon lebih dahulu diubah ke huruf kecil, dihilangkan spasinya, dan diringkas huruf berulangnya. Kemiripannya kemudian dihitung dengan koefisien Jaccard atas himpunan trigram huruf, yaitu potongan tiga huruf yang berurutan:

$$J(a, b) = \frac{|G(a) \cap G(b)|}{|G(a) \cup G(b)|} \tag{1.3}$$

Pada Persamaan (1.3), $G(a)$ dan $G(b)$ adalah himpunan trigram dari teks $a$ dan entri $b$ yang sudah dinormalkan, dan keduanya dianggap cocok jika $J(a,b)$ mencapai nilai ambang. Nilai awal ambangnya 0,7, sedangkan nilai akhirnya akan ditetapkan pada data validasi. Hasil perhitungan untuk beberapa ejaan yang dibuat sebagai contoh disajikan pada Tabel 1.3.

**Tabel 1.3 Contoh Kemiripan Trigram pada Variasi Nama Platform**

| Tulisan pengguna | Entri leksikon | Setelah normalisasi | $J$ | Cocok pada ambang 0,7 |
|---|---|---|---|---|
| *buka lapak* | *bukalapak* | *bukalapak* / *bukalapak* | 1,000 | Ya |
| *shoppe* | *shopee* | *shope* / *shope* | 1,000 | Ya |
| *shopie* | *shopee* | *shopie* / *shope* | 0,400 | Tidak |
| *tokped* | *tokopedia* | *tokped* / *tokopedia* | 0,222 | Tidak |

Tabel 1.3 menunjukkan bahwa Leksikon Toleran dapat mengenali nama yang dipisah spasi dan huruf yang digandakan, tetapi belum dapat mengenali singkatan dan sebagian salah ketik di tengah kata. Bentuk seperti *shopie* dan *tokped* karena itu diharapkan dikenali lewat CharCNN dan konteks kalimat, sehingga kedua komponen ini dipakai bersama untuk menangani jenis ejaan yang berbeda.

### 1.2.6 Dekoder Berbasis *Span* dan Efficient GlobalPointer

Dekoder berbasis *span* memberikan skor untuk setiap pasangan token awal dan akhir. Yu et al. (2020) menerapkannya pada NER dengan model *biaffine* yang dapat menangani entitas datar dan bertumpuk, lalu melaporkan kenaikan sampai 2,2 poin persentase pada delapan korpus. Kalimat dengan $n$ token memiliki $n(n+1)/2$ kandidat *span*, dan setiap kandidat dinilai untuk setiap tipe entitas sehingga dua *span* yang bertumpuk dapat sama-sama dipilih.

GlobalPointer dari Su et al. (2022) menghitung skor tersebut dengan perkalian vektor. Representasi token $\mathbf{h}_i$ diubah menjadi vektor *query* dan *key* untuk setiap tipe entitas $t$, kemudian keduanya dikalikan:

$$\mathbf{q}_{i,t} = \mathbf{W}_{q,t}\mathbf{h}_i + \mathbf{b}_{q,t}, \qquad \mathbf{k}_{j,t} = \mathbf{W}_{k,t}\mathbf{h}_j + \mathbf{b}_{k,t} \tag{1.4}$$

$$s_t(i,j) = \left(\mathcal{R}_i \mathbf{q}_{i,t}\right)^\top \left(\mathcal{R}_j \mathbf{k}_{j,t}\right) = \mathbf{q}_{i,t}^\top \mathcal{R}_{j-i} \mathbf{k}_{j,t} \tag{1.5}$$

Matriks $\mathcal{R}$ pada Persamaan (1.5) berasal dari *Rotary Position Embedding* (RoPE), yang memasukkan jarak antara token awal dan akhir ke dalam skor. Pada rancangan ini, setiap tipe entitas memerlukan pasangan matriks proyeksi sendiri. Efficient GlobalPointer mengurangi kebutuhan itu dengan memakai satu pasangan *query* dan *key* untuk semua tipe, lalu menambahkan satu vektor bobot $\mathbf{w}_t$ untuk membedakan tipenya (Su et al., 2022):

$$s_t(i,j) = \mathbf{q}_i^\top \mathcal{R}_{j-i} \mathbf{k}_j + \mathbf{w}_t^\top [\mathbf{q}_i; \mathbf{k}_i; \mathbf{q}_j; \mathbf{k}_j] \tag{1.6}$$

Setiap tipe baru menambah $2vd$ parameter pada GlobalPointer dan hanya $4d$ parameter pada Efficient GlobalPointer, dengan $v$ sebagai dimensi *encoder* dan $d$ sebagai dimensi *query* (Su et al., 2022). *Span* dengan $s_t(i,j) > 0$ dikeluarkan sebagai entitas bertipe $t$, seperti yang dicontohkan pada Gambar 1.3.

![](GAMBAR/GAMBAR_1_3_MATRIKS_SPAN.png)

**Gambar 1.3 Ilustrasi Matriks *Span* pada Efficient GlobalPointer**

Pemilihan dekoder ini didasarkan pada kemampuannya menangani entitas bertumpuk dan jumlah parameternya, karena keunggulan akurasinya sendiri kecil. Pada korpus GENIA yang memuat entitas bertumpuk, GlobalPointer memperoleh F1 74,64 dan BERT-CRF 73,02 (Su et al., 2022). F1 Efficient GlobalPointer juga berdekatan dengan GlobalPointer, misalnya 66,54 berbanding 65,98 pada CMeEE. Oleh karena itu, Efficient GlobalPointer tetap dibandingkan dengan CRF pada tahap pengujian.

### 1.2.7 MGBERT-Pointer sebagai Kerangka Rujukan

MGBERT-Pointer adalah model NER bahasa Mandarin yang diusulkan oleh L. Zhang et al. (2024). Model ini menyisipkan *Multi-Granularity Adapter* di antara lapisan pertama dan kedua BERT, lalu memakai Efficient GlobalPointer sebagai dekoder. Adaptornya terdiri atas *Character Adapter* yang memakai konvolusi atas karakter kalimat, *Entity Adapter* yang menerima triplet entitas, dan *Lexicon Adapter* yang memakai leksikon eksternal. Penulisnya mengakui bahwa model ini cukup rumit dan masih memuat informasi yang berulang. Pengujiannya dilakukan pada empat *dataset* bahasa Mandarin yang berlabel BIO, sehingga kemampuannya pada entitas bertumpuk belum diukur langsung.

Kerangka ini dipilih karena adaptornya dapat diganti satu per satu dan dekodernya mendukung entitas bertumpuk. Perubahan yang dilakukan untuk teks keluhan penipuan dirangkum pada Tabel 1.4. *Entity Adapter* tidak dipakai karena makalahnya tidak menjelaskan asal triplet entitas untuk teks baru yang belum berlabel, padahal jika triplet itu diambil dari label yang benar, jawaban akan bocor ke dalam masukan model.

**Tabel 1.4 Perbandingan MGBERT-Pointer dan Arsitektur Usulan**

| Bagian | MGBERT-Pointer | Penelitian ini | Alasan |
|---|---|---|---|
| *Encoder* | BERT bahasa Mandarin | IndoBERTweet | Data berupa teks informal bahasa Indonesia |
| Fitur karakter | *Character Adapter* | CharCNN | Huruf Latin dibaca di dalam kata |
| Leksikon | *Lexicon Adapter* | Leksikon Toleran | Nama platform ditulis dengan ejaan yang beragam |
| Informasi entitas | *Entity Adapter* | Tidak dipakai | Asal triplet pada teks baru tidak dijelaskan |
| Dekoder | Efficient GlobalPointer | Efficient GlobalPointer | Mendukung entitas bertumpuk |

### 1.2.8 Fungsi *Loss* dan Metrik Evaluasi

Sebagian besar kandidat *span* pada sebuah kalimat bukan entitas, sehingga jumlah contoh positif dan negatifnya sangat tidak seimbang. Su et al. (2022) menanganinya dengan fungsi *loss* multilabel yang juga dipakai oleh L. Zhang et al. (2024):

$$\mathcal{L}_t = \log\left(1 + \sum_{(i,j) \in P_t} e^{-s_t(i,j)}\right) + \log\left(1 + \sum_{(i,j) \in Q_t} e^{s_t(i,j)}\right) \tag{1.7}$$

Pada Persamaan (1.7), $P_t$ adalah himpunan *span* yang merupakan entitas bertipe $t$ dan $Q_t$ adalah himpunan *span* lainnya. Fungsi ini mendorong skor *span* yang benar ke atas nol dan skor *span* lainnya ke bawah nol, sehingga ambang nol dapat langsung dipakai saat prediksi.

Kinerja model diukur pada tingkat entitas dengan pencocokan ketat (*strict span*). Prediksi dihitung benar (*true positive*, TP) hanya jika posisi awal, posisi akhir, dan tipenya sama dengan label. Prediksi yang tidak sesuai dihitung sebagai *false positive* (FP), sedangkan entitas pada label yang tidak ditemukan dihitung sebagai *false negative* (FN). Istilah akurasi pada rumusan masalah dan tujuan penelitian merujuk pada F1 *micro* berikut:

$$F1_{micro} = \frac{2\sum_t TP_t}{2\sum_t TP_t + \sum_t FP_t + \sum_t FN_t} \tag{1.8}$$

F1 *micro* pada Persamaan (1.8) menghitung semua entitas sekaligus, sehingga nilainya lebih dipengaruhi oleh tipe yang sering muncul. Karena itu, F1 *macro* yang merata-ratakan F1 setiap tipe entitas juga dilaporkan supaya kinerja pada tipe yang jarang muncul tetap terlihat. F1 juga dihitung untuk setiap karakteristik teks, misalnya hanya pada entitas bertumpuk atau hanya pada nominal tidak baku.

### 1.2.9 Penelitian Terdahulu dan Posisi Penelitian

Tabel 1.5 memetakan penelitian terdahulu terhadap empat karakteristik teks pada rumusan masalah. Tanda "Ya" berarti karakteristik tersebut ditangani atau terdapat pada data yang dipakai, sedangkan tanda "Tidak dilaporkan" berarti makalahnya tidak menyebutkan pengujian untuk karakteristik itu.

**Tabel 1.5 Pemetaan Penelitian Terdahulu**

| Penelitian | Bahasa dan data | Kata tidak baku | Variasi nama | Nominal tidak baku | Entitas bertumpuk |
|---|---|---|---|---|---|
| Plank et al. (2020) | Denmark, berita dan media sosial | Ya, normalisasi terpisah | Tidak dilaporkan | Tidak dilaporkan | Ya |
| Priyadarshana & Ranathunga (2022) | Sinhala, media sosial | Ya | Fitur karakter, tidak diuji khusus | Tidak dilaporkan | Dibahas, tidak diuji khusus |
| Kurniawan & Louvan (2018) | Indonesia, percakapan | Ya | Fitur karakter | Tidak dilaporkan | Tidak dilaporkan |
| Koto et al. (2021) | Indonesia, *tweet* | Ya | Tidak dilaporkan | Tidak dilaporkan | Tidak, label datar |
| L. Zhang et al. (2024) | Mandarin, media sosial, berita, dan resume | Ya, pada Weibo | Fitur karakter, tidak diuji khusus | Tidak dilaporkan | Dekoder mendukung, data berlabel datar |
| Yulianti et al. (2024) | Indonesia, putusan pengadilan | Tidak, teks formal | Tidak dilaporkan | Tidak dilaporkan | Tidak, label datar |
| Dave & Chowanda (2024) | Indonesia, diskusi keuangan | Sebagian | Tidak dilaporkan | Sebagian | Tidak, label datar |
| Zainuddin et al. (2025) | Indonesia, berita online | Tidak, teks formal | Tidak dilaporkan | Tidak dilaporkan | Tidak, label datar |
| X. Zhang et al. (2025) | Mandarin, teks medis | Tidak, teks formal | Fitur karakter dan kata | Tidak dilaporkan | Ya |
| Penelitian ini | Indonesia, keluhan penipuan online | Diuji | Diuji | Diuji | Diuji |

Berdasarkan Tabel 1.5, setiap penelitian menangani sebagian karakteristik, dan nominal tidak baku adalah karakteristik yang paling jarang dibahas. L. Zhang et al. (2024) menjadi penelitian yang paling dekat karena sudah menggabungkan fitur karakter, leksikon, dan Efficient GlobalPointer, sedangkan perbedaannya terletak pada bahasa, cara membaca huruf, dan cara mencocokkan leksikon. Karena setiap komponennya sudah dikenal, posisi penelitian ini adalah menguji gabungan IndoBERTweet, CharCNN, Leksikon Toleran, dan Efficient GlobalPointer pada teks informal berbahasa Indonesia, lalu mengukur sumbangan setiap komponen terhadap F1. Pemetaan ini berasal dari penelusuran literatur yang masih terbatas.

## 1.3 Rumusan Masalah

Bagaimana meningkatkan akurasi ekstraksi entitas pada teks keluhan penipuan online yang memuat kata tidak baku, variasi penulisan nama, ungkapan nominal tidak baku, dan entitas bertumpuk, sedangkan arsitektur yang ada baru menangani sebagian dari karakteristik tersebut?

## 1.4 Hipotesis Penelitian

Penambahan CharCNN dan Leksikon Toleran pada IndoBERTweet dengan dekoder Efficient GlobalPointer diduga menghasilkan F1 *micro* yang lebih tinggi daripada model yang sama tanpa kedua komponen tersebut dalam mengekstraksi entitas dari teks keluhan penipuan online.

## 1.5 Tujuan Penelitian

Penelitian ini bertujuan untuk merancang dan mengevaluasi arsitektur ekstraksi entitas yang menggabungkan IndoBERTweet, CharCNN, Leksikon Toleran, dan Efficient GlobalPointer dalam satu model untuk meningkatkan akurasi pada teks keluhan penipuan online yang memuat kata tidak baku, variasi penulisan nama, ungkapan nominal tidak baku, dan entitas bertumpuk.

## 1.6 Manfaat Penelitian

Penelitian ini diharapkan memberikan manfaat sebagai berikut:

1. Manfaat teoretis: penelitian ini memberikan hasil pengujian atas gabungan IndoBERTweet, CharCNN, Leksikon Toleran, dan Efficient GlobalPointer pada teks informal berbahasa Indonesia, termasuk sumbangan CharCNN dan Leksikon Toleran terhadap F1. Hasil tersebut dapat menjadi rujukan bagi penelitian NER bahasa Indonesia yang menangani kata tidak baku dan entitas bertumpuk.
2. Manfaat praktis: model dan *dataset* yang dihasilkan dapat dipakai untuk mengubah keluhan penipuan online menjadi data terstruktur yang memuat pelaku, nominal, platform, modus, dan objek penipuan. Data tersebut dapat membantu pihak yang menangani pengaduan untuk memetakan modus penipuan dan platform yang sering dicatut.

## 1.7 Batasan Penelitian

Agar penelitian ini lebih terarah, ditetapkan batasan sebagai berikut:

1. Sumber data dibatasi pada tiga platform, yaitu ulasan aplikasi di Google Play Store, unggahan di X, dan unggahan di Facebook yang dapat diakses oleh publik.
2. Data yang diolah hanya berupa teks berbahasa Indonesia. Gambar, tangkapan layar, video, dan teks yang seluruhnya ditulis dalam bahasa daerah atau bahasa asing tidak disertakan.
3. Teks yang dipakai adalah keluhan penipuan online sebagaimana ditulis oleh penggunanya. Penelitian ini tidak memeriksa kebenaran isi keluhan dan tidak menetapkan pihak yang disebut di dalamnya sebagai pelaku penipuan. Teks tersebut dipilih dengan aturan dan kata kunci, sehingga hasilnya tidak mewakili seluruh keluhan penipuan di Indonesia.
4. Entitas yang diekstrak dibatasi pada lima tipe, yaitu PELAKU, NOMINAL, PLATFORM, MODUS, dan OBJEK, tanpa mengekstrak hubungan antarentitas.
5. Entitas bertumpuk dibatasi pada dua pola, yaitu PLATFORM di dalam PELAKU dan NOMINAL di dalam MODUS.
6. Pelabelan awal dibantu oleh model kecerdasan buatan. Seluruh data uji diperiksa oleh manusia, sedangkan data latih hanya diperiksa pada sampel acak.
7. Leksikon Toleran hanya memuat nama platform dan lembaga keuangan dari sumber eksternal. Isinya tidak diperbarui selama penelitian, sehingga nama baru yang muncul setelahnya tidak tercakup.
8. Evaluasi dibatasi pada kinerja ekstraksi entitas dengan F1 pada pencocokan ketat (*strict span*), dan tidak mencakup pembuatan aplikasi maupun sistem deteksi penipuan.
