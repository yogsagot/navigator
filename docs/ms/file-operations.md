# Operasi fail

Menyalin, mengalih, memaut, memisah dan mengekod berfungsi pada pemilihan: fail bertanda di panel aktif, atau fail
di bawah kursor apabila tiada yang ditandakan. Kebanyakannya dibuka dengan direktori panel satu lagi sebagai tempat
untuk meletakkan hasilnya.

## Salin dan alih

`F5` menyalin pemilihan dan `F6` menamakan semula atau mengalihkannya. Kedua-duanya membuka kotak yang sama: satu
baris yang menyatakan destinasi, mod salinan, dan empat pilihan.

![Kotak Salin: ke mana hendak disalin, apa yang dilakukan pada fail yang sudah ada, dan empat pilihan](shots/copy.svg)

### Ke mana

Apa yang anda taip pada baris itu menentukan apa yang berlaku:

| Anda menaip | Maksudnya |
|---|---|
| Direktori yang wujud, atau nama yang berakhir dengan `/` | Fail dimasukkan ke dalam direktori itu |
| Nama dengan `*` atau `?` | Setiap fail dinamakan semula mengikut mask itu, di tempat tujuannya |
| Nama lain, dengan satu fail dipilih | Nama baharu fail itu |
| Nama lain, dengan beberapa fail dipilih | Direktori yang akan dicipta dan menjadi tempat salinan |

Mask dikenakan pada nama dan sambungan secara berasingan: `*.bak` memberi setiap fail sambungan `bak`. Mask tanpa
titik meliputi seluruh nama, jadi `*` mengekalkan setiap nama seperti asalnya.

`F10`, atau butang *Pepohon*, memilih direktori daripada pepohon. `Down` pada baris itu membuka sejarah tempat yang
pernah anda salin ke sana.

### Apa yang dilakukan pada fail yang sudah ada

| Mod | Apa yang dilakukannya |
|---|---|
| *Tulis ganti semua fail yang ada* | Menggantikannya tanpa bertanya |
| *Tambahkan ke semua fail yang ada* | Menambah setiap fail pada hujung fail yang sudah ada |
| *Tanya sebelum menulis ganti* | Bertanya untuk setiap satu. Jawapan boleh dijadikan untuk semua yang selebihnya |
| *Langkau semua fail yang ada* | Membiarkannya dan menyalin yang lain |
| *Kemas kini fail lama* | Menggantikan fail hanya apabila yang disalin lebih baharu |

Apabila ia bertanya, *Namakan semula* membolehkan anda memberi nama lain kepada salinan itu.

### Pilihan

- *Semak ruang cakera* berhenti sebelum menyalin apabila sasaran tidak mempunyai ruang yang cukup.
- *Kekalkan atribut* mengekalkan kebenaran, pemilik dan masa pada salinan. Yang tidak dapat dikekalkan dilaporkan;
  salinan itu sendiri tetap berjaya.
- *Ikuti symlink* menyalin yang ditunjukkan pautan, bukan pautan itu sendiri.
- *Padam fail sumber* memadam fail asal selepas disalin, menjadikan salinan itu satu pengalihan.

Mod dan pilihan diingati sehingga anda keluar dari Navigator.

### Semasa ia berjalan

Kotak kemajuan menunjukkan kelajuan dan masa yang berbaki. *Belakang* menghantar salinan ke latar belakang supaya
anda boleh terus bekerja: peratusan muncul pada bar menu, dan klik padanya membawa kotak itu kembali. Jika salinan
mempunyai soalan ketika berada di latar belakang, peratusan itu menunjukkan `?` dan menunggu anda. *Henti* bertanya
dahulu sebelum meninggalkan salinan itu.

Fail yang telah disalin kehilangan tandanya; fail yang dilangkau mengekalkannya.

`Ctrl+Z` membatalkan salinan itu; lihat [Buat asal](#buat-asal).

## Cipta direktori

`F7` mencipta direktori di panel aktif. Taip laluan seperti `a/b/c` untuk mencipta setiap direktori di sepanjang
jalan, atau beberapa nama yang dipisahkan dengan `;` untuk mencipta beberapa direktori.

![Kotak Cipta direktori, dengan baris untuk nama](shots/make-directory.svg)

## Namakan semula pantas

`Shift+F6`, atau *Fail > Alat namakan semula > Namakan semula pantas*, meminta nama baharu bagi fail di bawah kursor
dalam kotak kecil. Ia menamakan semula satu fail di tempatnya; untuk mengalihkan fail, atau menamakan semula
beberapa fail dengan mask, gunakan `F6`.

## Namakan semula pukal

`Alt+A`, atau *Fail > Alat namakan semula > Namakan semula pukal*, menamakan semula fail bertanda dengan satu corak.
Senarai di bahagian bawah menunjukkan setiap nama baharu sebelum apa-apa dilakukan, dan baris di bawahnya
menyatakan apa yang salah apabila sesuatu nama tidak boleh digunakan: nama kosong, nama yang mengandungi `/`, dua
fail diberi satu nama, atau nama yang sudah diambil.

![Kotak Namakan semula pukal: mask, cari dan ganti, pilihan, pembilang, dan senarai nama lama dan baharu](shots/multi-rename.svg)

Nama baharu dibuat dalam tiga langkah.

**Mask.** *Mask nama* membina nama dan *Mask sambungan* membina sambungan. Teks diambil seperti adanya, dan
pemegang tempat dalam tanda kurung siku diganti:

| Pemegang tempat | Mewakili |
|---|---|
| `[N]` | Nama lama tanpa sambungannya |
| `[N3]` | Aksara ketiganya |
| `[N2-5]` | Aksara kedua hingga kelima |
| `[N2-]` | Dari aksara kedua seterusnya |
| `[N2,4]` | Empat aksara bermula dari yang kedua |
| `[N-3-]` | Tiga aksara terakhir |
| `[E]` | Sambungan lama, dipotong dengan cara yang sama |
| `[P]` | Nama direktori tempat fail berada, dipotong dengan cara yang sama |
| `[C]` | Pembilang, daripada *Pembilang*, *Langkah* dan *Digit* |
| `[C10+5:3]` | Pembilang yang bermula pada 10, bertambah 5 setiap kali dan mempunyai tiga digit: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Tarikh dan masa ubah suai fail |
| `[[]` `[]]` | Tanda `[` dan `]` |

Mask sambungan yang kosong menjadikan nama tanpa titik.

**Cari dan ganti.** *Cari* dan *Ganti dengan* berfungsi pada keseluruhan nama yang dibuat oleh mask.

- *Ungkapan nalar* mengambil carian sebagai ungkapan nalar; penggantian kemudian boleh menggunakan `\1` untuk
  satu kumpulan.
- *Sensitif huruf besar* membezakan huruf besar daripada huruf kecil.
- *Hanya padanan pertama* menggantikan satu padanan dalam setiap nama, bukan semuanya.

**Huruf.** *Tidak berubah*, *kecil*, *BESAR*, *Awal Kata Besar* atau *Hanya pertama*.

*Kemaskan nama* membaiki nama sebelum tiga langkah itu: byte yang bukan UTF-8 dibaca dalam *Halaman kod* yang anda
pilih, aksara kawalan menjadi `_`, dan nama dalam satu direktori yang hanya berbeza huruf besar-kecil diberi nombor.

Fail yang namanya kekal sama dibiarkan. Nama yang bertukar antara fail, `a` kepada `b` dan `b` kepada `a`, dinamakan
semula dengan betul.

### Nama yang perlu dikemaskan

*Fail > Alat namakan semula > Pilih nama buruk* menandakan setiap fail dalam panel yang namanya akan diubah oleh
*Kemaskan nama*: nama yang bukan UTF-8 yang sah, nama yang ditulis dalam bentuk Unicode terurai, nama yang
mengandungi aksara kawalan, dan nama yang hanya berbeza daripada yang lain pada huruf besar. `Alt+A` dengan
*Kemaskan nama* ditandakan kemudian menamakan semula fail itu.

## Padam

`F8`, atau `Del` dengan baris arahan kosong, memadam pemilihan selepas bertanya. `Shift+F8`, `Shift+Del` atau *Fail >
Padam satu fail* memadam fail di bawah kursor apa pun yang ditandakan.

![Kotak Padam yang bertanya sama ada hendak memadam fail, dengan pilihan Padam rekursif](shots/erase.svg)

- *Padam rekursif* memadam direktori beserta segala isinya tanpa bertanya tentang setiap satu.
- *Alihkan ke Tong Sampah* dipaparkan apabila [Tong Sampah](drives.md#tong-sampah) digunakan. Jika tidak ditandakan,
  fail dipadam selama-lamanya.

Tanpa *Padam rekursif* anda ditanya tentang direktori yang tidak kosong, dan tentang fail yang tidak boleh anda
tulis; setiap soalan boleh dijawab untuk semua yang selebihnya. Soalan mana yang ditanya sama sekali ditetapkan
pada halaman [Pengesahan](settings.md#pengesahan) dalam tetapan.

Pemadaman yang panjang boleh dihantar ke latar belakang, seperti salinan.

## Buat asal

`Ctrl+Z`, atau *Fail > Buat asal operasi fail*, membatalkan operasi fail yang terakhir, dan menekannya sekali lagi
membatalkan yang sebelumnya, sehingga lima puluh. Ia menyatakan apa yang akan dilakukannya dan bertanya dahulu.

| Operasi | Apa yang dilakukan Buat asal |
|---|---|
| Salinan, `F5` atau tampal | Membuang apa yang dibuat oleh salinan, tetapi hanya fail yang tidak diubah sejak itu: ke Tong Sampah pada cakera, dipadam selama-lamanya di tempat lain |
| Pengalihan, `F6` atau potong dan tampal | Mengalihkan fail kembali |
| Penamaan semula, `F6`, `Alt+F6`, `Shift+F6` atau `Alt+A` | Mengembalikan nama lama |
| Pemadaman ke [Tong Sampah](drives.md#tong-sampah) | Memulihkan fail daripada Tong Sampah |
| Direktori baharu daripada `F7` | Membuangnya, jika ia masih kosong |

Fail yang diganti oleh salinan atau pengalihan sudah hilang selama-lamanya, dan soalan itu menyatakan berapa
banyaknya. Pemadaman selama-lamanya, atribut dan pautan tidak boleh dibatalkan, begitu juga salinan atau
pengalihan ke dalam atau keluar dari arkib. Senarai operasi bertahan sehingga Navigator keluar dan dikongsi oleh
setiap tetingkap pengurus fail. Selagi baris arahan mempunyai teks, `Ctrl+Z` diserahkan kepada baris arahan.

## Atribut fail

`Alt+E` menukar atribut pemilihan. Hanya yang anda ubah dikenakan, jadi fail yang berbeza dalam perkara lain
mengekalkan perbezaannya. *Rekursif* mengenakan perubahan itu pada segala isi di dalam direktori juga.

![Kotak Atribut Fail pada halaman Mod: bit kebenaran, mod oktal, pengguna, kumpulan dan tarikh](shots/file-attributes.svg)

- *Mod* mengandungi kebenaran: grid baca, tulis dan jalankan untuk pemilik, kumpulan dan yang lain, sama seperti
  nombor oktal, pemilik dan kumpulan, serta tarikh dan masa. Dalam grid itu `R`, `W` dan `X` menandakan seluruh
  baris.
- *ACL* menyenaraikan entri kawalan akses selain mod, dan menambah, menyunting serta membuangnya.
- *Xattr* menyenaraikan atribut lanjutan.
- *Bendera* mengandungi bendera sistem fail, seperti tidak boleh diubah dan tambah sahaja.

Kotak yang menunjukkan `?` bermakna fail berbeza di situ; biarkannya supaya setiap fail kekal seperti asalnya.

### Entri ACL

*Tambah* dan *Sunting* pada halaman *ACL* membuka satu entri. *Jenis* menyatakan sama ada ia menamakan pengguna atau
kumpulan, *Nama* memilih yang mana, dan *Kebenaran* ialah *Baca*, *Tulis* dan *Jalankan*. *Lalai, diwarisi fail
baharu* menjadikannya entri lalai bagi direktori: apa yang dibuat di dalam direktori itu mewarisinya.

### Atribut lanjutan

*Tambah* dan *Sunting* pada halaman *Xattr* membuka satu atribut, *Nama* dan *Nilai*nya. Nilai ialah teks, atau
`0x` diikuti digit heks, atau `0s` diikuti base64. Tanda petikan di sekeliling nilai mengekalkannya sebagai teks.

## Pautan

`Shift+F5` membuat pautan kepada pemilihan dalam direktori yang anda namakan.

![Kotak Cipta pautan: tempat pautan diletakkan, simbolik atau keras, dan pilihan Pautan relatif](shots/links.svg)

- *Pautan simbolik* membuat fail kecil yang memegang laluan fail asal. Ia boleh menunjuk ke direktori, dan ke
  cakera lain.
- *Pautan keras* memberi fail nama kedua. Ia hanya berfungsi untuk fail, dan hanya pada sistem fail yang sama.
- *Pautan relatif* menulis laluan relatif kepada pautan, supaya pautan dan fail asal boleh dialihkan bersama. Ia
  hanya terpakai pada pautan simbolik.

*Fail > Pautan* mempunyai lebih banyak: menyunting destinasi pautan, menjadikan pautan relatif atau absolut,
menandakan pautan rosak, dan memaparkan setiap nama yang dimiliki fail berpautan keras.

### Menukar destinasi pautan

*Fail > Pautan > Sunting destinasi pautan* menukar pautan simbolik yang dipilih.

- Dengan satu pautan dipilih, satu baris memegang destinasinya untuk anda sunting. *Pautan relatif* menulis
  destinasi baharu secara relatif kepada pautan.
- Dengan beberapa pautan, *Cari* dan *Ganti dengan* menukar bahagian yang sama pada setiap destinasi, iaitu apa
  yang diperlukan apabila pepohon telah berpindah.

*Jadikan relatif* dan *Jadikan absolut* menulis semula destinasi setiap pautan yang dipilih dengan cara yang
sebaliknya, sambil sampai ke fail yang sama. *Pilih pautan rosak* menandakan setiap pautan dalam panel yang tidak
menunjuk ke mana-mana: yang bertanda `!` dalam senarai apabila ia tidak memaparkan ikon.

### Setiap nama sesuatu fail

Fail yang mempunyai pautan keras mempunyai beberapa nama, mungkin dalam direktori yang berlainan. *Fail > Pautan >
Paparkan pautan keras* mencari setiap nama yang dimiliki fail di bawah kursor pada sistem failnya dan
menyenaraikannya dalam panel, seperti [Cari fail](panels.md#cari-fail) menyenaraikan apa yang ditemuinya; `Enter`
pada `..` kembali. Direktori yang tidak boleh anda baca dilangkau, jadi nama yang ditemui mungkin kurang daripada
yang dimiliki fail itu. Lajur *Pautan* dalam paparan terperinci menunjukkan berapa banyak nama yang dimiliki fail.

## Pisah dan gabung

*Fail > Pisah/gabung* berfungsi pada fail di bawah kursor, dan nama fail menentukan yang mana satu daripada kedua-
duanya yang dilakukan.

### Memisah

Mana-mana fail biasa dipisahkan kepada bahagian bernama `NAMA.001`, `NAMA.002` dan seterusnya, dalam direktori yang
anda namakan.

![Kotak Pisah fail: tempat bahagian diletakkan, saiz satu bahagian, dan pilihan fail checksum](shots/split.svg)

- *Saiz bahagian* ialah saiz setiap bahagian: bilangan byte, atau nombor diikuti `K`, `M` atau `G`, seperti `100M`
  atau `1.44M`.
- *Tulis fail checksum (.crc)* juga menulis `NAMA.crc`, yang memegang nama, saiz dan checksum fail itu. Dengannya,
  fail yang digabungkan boleh disemak.

Fail yang tidak lebih besar daripada satu bahagian tidak dipisahkan. Total Commander, Double Commander dan 7-Zip
boleh menggabungkan bahagian ini.

### Menggabung

Pada satu bahagian (`NAMA.001`) atau pada `NAMA.crc` sesuatu set, arahan itu menyusun semula fail dalam direktori
yang anda namakan. Ia membaca bahagian mengikut urutan sehingga ada yang tiada. Dengan fail `.crc` ia juga menyemak
hasilnya; jika checksum tidak sepadan, fail itu dikekalkan dan anda dimaklumkan.

## Pengekodan dan penyahkodan UU

Pengekodan UU menukar mana-mana fail kepada teks biasa yang boleh dihantar ke tempat yang hanya membenarkan teks.

### Mengekod

`Ctrl+F7` mengekod fail di bawah kursor ke dalam `NAMA.uue`. Fail besar ditulis dalam bahagian, satu fail setiap
bahagian.

![Kotak Pengekodan UU: fail yang akan ditulis, prefiks, tahap checksum, baris per bahagian dan akhir baris](shots/uu-encode.svg)

- *Prefiks* menambah baris sebelum data: tarikh dan masa fail, jadual aksara yang digunakan, dan statistik.
- *Tahap checksum* menambah checksum supaya kerosakan dapat dikesan semasa menyahkod: tiada, bagi seluruh fail,
  bagi setiap bahagian, bagi setiap baris, atau yang 64-bit.
- *Baris per bahagian* ialah bilangan baris data dalam satu bahagian.
- *Format fail sasaran* memilih cara baris berakhir: seperti pada DOS, atau seperti pada UNIX.

### Menyahkod

`Ctrl+F8` menyahkod fail di bawah kursor ke dalam direktori yang anda namakan. Satu fail boleh memegang beberapa
fail terkod dan bahagiannya dalam apa-apa urutan.

- *Semak fail yang ada* bertanya sebelum menggantikan fail yang sudah ada.
- *Paparkan mesej ralat* memaparkan setiap ralat yang ditemui dalam data.
- *Simpan fail rosak* menulis fail walaupun datanya rosak.

## Checksum

Senarai checksum memegang digest bagi setiap fail, supaya fail dapat disemak kemudian untuk kerosakan atau
perubahan.

![Kotak Kira Checksum: lima algoritma, satu senarai atau senarai bagi setiap fail, dan nama senarai](shots/checksums.svg)

*Fail > Pengekodan > Checksum > Kira* menghasilkan hash bagi fail bertanda, dan segala isi dalam direktori bertanda.

- *Algoritma* ialah *MD5*, *SHA-1*, *SHA-256*, *SHA-512* atau *BLAKE2b*.
- *Satu senarai untuk semua fail* menulis satu senarai, dinamakan pada baris *Fail senarai*. *Setiap fail senarainya
  sendiri* menulis senarai di sebelah setiap fail.

*Sahkan* membaca senarai bertanda, atau senarai di bawah kursor, menghasilkan hash fail yang dinamakannya sekali
lagi dan melaporkan berapa banyak yang sepadan. Fail yang tidak sepadan, atau tiada, disenaraikan di bawah
*Masalah*.

Senarai itu ialah yang ditulis dan disemak oleh `md5sum`, `sha256sum` dan sepupunya, jadi kedua-dua pihak boleh
mengesahkan milik satu lagi. Algoritma sesuatu senarai diketahui daripada namanya, seperti `.sha256sum`, `.sha256`
atau `SHA256SUMS`, dan jika tidak, daripada panjang digestnya.

## Penyulitan

*Fail > Pengekodan > Penyulitan* menyulitkan dan menyahsulitkan fail dengan GnuPG (`gpg`) atau `age`. Program yang
tidak dipasang dikelabukan.

![Kotak Sulitkan Fail: program, frasa laluan atau kunci penerima, dan dua pilihan](shots/encryption.svg)

*Sulitkan* berfungsi pada fail bertanda, dan segala isi dalam direktori bertanda. Setiap fail ditulis di
sebelahnya sebagai `NAMA.gpg` atau `NAMA.age`.

- *Program* ialah *GnuPG (gpg)* atau *age*.
- *Sulitkan untuk* *Frasa laluan*, ditaip dua kali, atau untuk *Kunci penerima*. Penerima dipisahkan dengan ruang:
  ID kunci atau cap jari bagi gpg, kunci atau fail kunci bagi age. *Kunci* memilih daripada kunci gpg.
- *ASCII armor* menulis fail tersulit sebagai teks; gpg menamakannya `NAMA.asc`.
- *Padam asalnya* membuang setiap fail selepas salinan tersulitnya ditulis.

*Nyahsulit* berfungsi pada fail tersulit yang bertanda, atau yang di bawah kursor, dan menulis setiap satu kembali
di sebelahnya dengan namanya tanpa akhiran. Frasa laluan hanya diminta apabila fail memerlukannya, dan sekali
sahaja untuk kesemuanya.

## Tukar teks

*Fail > Pengekodan > Tukar teks* menulis semula fail teks bertanda, atau yang di bawah kursor, dalam pengekodan lain
atau dengan akhir baris lain. Setiap fail diubah di tempatnya.

![Kotak Tukar Fail Teks: pengekodan yang akan ditulis, cara membaca fail lain, dan akhir baris](shots/convert-text.svg)

- *Pengekodan* ialah pengekodan yang digunakan untuk menulis fail.
- *Baca non-UTF-8 sebagai* ialah pengekodan yang diandaikan bagi fail yang bukan UTF-8 dan tiada tanda susunan
  byte. Jika tiada yang dipilih, fail sedemikian dibiarkan.
- *Akhir baris*: *Kekalkan milik baris*, *LF (Unix)*, *CRLF (DOS, Windows)* atau *CR (Mac klasik)*.
- *Kekalkan masa fail* memberi setiap fail yang ditulis semula masa yang dimilikinya dahulu.

Fail yang kelihatan seperti binari, fail yang teksnya tidak dapat ditulis oleh pengekodan yang dipilih, dan fail
yang sangat besar dibiarkan, dan anda diberitahu sebabnya. Fail yang tidak akan berubah tidak ditulis.

## Buka dengan

*Fail > Buka dengan* membuka fail di bawah kursor dalam salah satu aplikasi desktop, dipilih daripada senarai
aplikasi yang mengendalikan jenisnya, yang lazim dahulu.

- *Aplikasi lain* menyenaraikan setiap aplikasi lain yang dipasang.
- *Jadikan lalai* memilih aplikasi yang akan membuka jenis itu mulai sekarang, dan tidak membuka apa-apa.
- *Arahan* meminta baris arahan anda sendiri. `!.!` di dalamnya mewakili fail; tanpanya nama fail diletakkan di
  hujung. Arahan itu dijalankan dalam konsol, dan setiap sambungan menyimpan sejarah arahan yang digunakan.

Ia memerlukan `gio` desktop atau alat KDE; lihat *Integrasi desktop* pada halaman
[Komunikasi](settings.md#komunikasi) dalam tetapan. Fail pada pelayan diambil dahulu. Apa yang diubah oleh
aplikasi tidak dihantar balik; apa yang diubah oleh *Arahan* dihantar balik, sebaik sahaja arahan tamat.

`Enter` pada fail yang tiada entri dalam `extensions.ini` mengambilnya juga membukanya dalam aplikasi desktop,
selagi *Serahkan fail lain ke desktop* ditandakan pada halaman [Panel fail](settings.md#panel-fail).

## Cetak

`Ctrl+F9`, atau *Fail > Cetak*, mencetak fail yang dipilih selepas bertanya. Ia dihantar ke pencetak sistem melalui
`lp`, atau `lpr` apabila tiada `lp`, yang mencetak pada `$PRINTER` atau pencetak lalai. Direktori dilangkau, dan
setiap fail dinyahtanda sebaik sahaja ia dihantar ke pencetak. Editor mencetak teksnya dengan `F8`.
