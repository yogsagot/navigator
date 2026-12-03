# Operasi berkas

Menyalin, memindahkan, menautkan, memecah, dan mengenkode bekerja pada pilihan: berkas bertanda di panel aktif, atau
berkas di bawah kursor bila tidak ada yang ditandai. Sebagian besar operasi ini dibuka dengan direktori panel lain
sebagai tempat untuk menaruh hasilnya.

## Menyalin dan memindahkan

`F5` menyalin pilihan dan `F6` mengganti nama atau memindahkannya. Keduanya membuka kotak yang sama: satu baris yang
menyatakan tujuannya, mode penyalinan, dan empat opsi.

![Kotak Salin: tujuan penyalinan, apa yang dilakukan terhadap berkas yang sudah ada di sana, dan empat opsi](shots/copy.svg)

### Tujuan

Apa yang Anda ketik di baris itu menentukan apa yang terjadi:

| Anda mengetik | Artinya |
|---|---|
| Direktori yang ada, atau nama yang diakhiri `/` | Berkas masuk ke direktori itu |
| Nama dengan `*` atau `?` | Setiap berkas diganti namanya menurut masker itu, di tempat tujuannya |
| Nama lain, dengan satu berkas dipilih | Nama baru berkas itu |
| Nama lain, dengan beberapa berkas dipilih | Direktori yang akan dibuat dan menjadi tujuan salinan |

Masker diterapkan pada nama dan ekstensi secara terpisah: `*.bak` memberi setiap berkas ekstensi `bak`. Masker
tanpa titik mencakup seluruh nama, sehingga `*` mempertahankan setiap nama apa adanya.

`F10`, atau tombol *Pohon*, memilih direktori dari pohon. `Down` di baris itu membuka riwayat tempat-tempat yang
sebelumnya menjadi tujuan salinan Anda.

### Apa yang dilakukan terhadap berkas yang sudah ada

| Mode | Fungsinya |
|---|---|
| *Timpa semua berkas yang ada* | Menggantinya tanpa bertanya |
| *Tambahkan ke semua berkas yang ada* | Menambahkan setiap berkas ke akhir berkas yang sudah ada |
| *Tanya sebelum menimpa* | Bertanya untuk setiap berkas. Jawabannya dapat diberlakukan untuk semua sisanya |
| *Lewati semua berkas yang ada* | Membiarkannya dan menyalin yang lain |
| *Perbarui berkas lama* | Mengganti berkas hanya bila berkas yang disalin lebih baru |

Ketika bertanya, *Ganti nama* memungkinkan Anda memberi salinan itu nama lain.

### Opsi

- *Periksa ruang disk* berhenti sebelum menyalin bila ruang di tujuan tidak cukup.
- *Pertahankan atribut* mempertahankan izin, pemilik, dan waktu pada salinan. Apa yang tidak dapat dipertahankan
  dilaporkan; penyalinannya sendiri tetap berhasil.
- *Ikuti symlink* menyalin apa yang ditunjuk oleh tautan, bukan tautannya sendiri.
- *Hapus berkas sumber* menghapus berkas asli setelah disalin, sehingga penyalinan menjadi pemindahan.

Mode dan opsi diingat sampai Anda keluar dari Navigator.

### Selama berjalan

Kotak kemajuan menampilkan kecepatan dan sisa waktu. *Latar belakang* mengirim penyalinan ke latar belakang sehingga
Anda dapat terus bekerja: persentase muncul di bilah menu, dan klik padanya mengembalikan kotak itu. Bila penyalinan
punya pertanyaan selagi berada di latar belakang, persentase itu menampilkan `?` dan menunggu Anda. *Henti* bertanya
dulu sebelum membatalkan penyalinan.

Berkas yang sudah disalin kehilangan tandanya; berkas yang dilewati tetap bertanda.

`Ctrl+Z` membatalkan penyalinan; lihat [Urungkan](#urungkan).

## Membuat direktori

`F7` membuat direktori di panel aktif. Ketik jalur seperti `a/b/c` untuk membuat setiap direktori di sepanjang
jalur itu, atau beberapa nama yang dipisahkan `;` untuk membuat beberapa direktori.

![Kotak Buat direktori, dengan satu baris untuk nama](shots/make-directory.svg)

## Ganti nama cepat

`Shift+F6`, atau *Berkas > Alat ganti nama > Ganti nama cepat*, menanyakan nama baru berkas di bawah kursor dalam
sebuah kotak kecil. Perintah ini mengganti nama satu berkas di tempatnya; untuk memindahkan berkas, atau mengganti
nama beberapa berkas menurut masker, gunakan `F6`.

## Ganti nama massal

`Alt+A`, atau *Berkas > Alat ganti nama > Ganti nama massal*, mengganti nama berkas bertanda menurut satu pola.
Daftar di separuh bawah menampilkan setiap nama baru sebelum apa pun dilakukan, dan baris di bawahnya menyatakan
apa yang salah bila sebuah nama tidak dapat digunakan: nama kosong, nama yang mengandung `/`, dua berkas yang diberi
satu nama, atau nama yang sudah dipakai.

![Kotak Ganti nama massal: masker, cari dan ganti, opsi, pencacah, serta daftar nama lama dan baru](shots/multi-rename.svg)

Nama baru dibuat dalam tiga langkah.

**Masker.** *Mask nama* menyusun nama dan *Mask ekstensi* menyusun ekstensi. Teks diambil apa adanya, dan tempat
penampung dalam kurung siku diganti:

| Penampung | Mewakili |
|---|---|
| `[N]` | Nama lama tanpa ekstensinya |
| `[N3]` | Karakter ketiganya |
| `[N2-5]` | Karakter kedua sampai kelimanya |
| `[N2-]` | Mulai dari karakter kedua |
| `[N2,4]` | Empat karakter mulai dari yang kedua |
| `[N-3-]` | Tiga karakter terakhir |
| `[E]` | Ekstensi lama, dipotong dengan cara yang sama |
| `[P]` | Nama direktori tempat berkas berada, dipotong dengan cara yang sama |
| `[C]` | Pencacah, dari *Pencacah*, *Langkah*, dan *Digit* |
| `[C10+5:3]` | Pencacah yang mulai dari 10, bertambah 5, dan memiliki tiga digit: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | Tanggal dan waktu modifikasi berkas |
| `[[]` `[]]` | Sebuah `[` dan sebuah `]` |

Mask ekstensi yang kosong membuat nama tanpa titik.

**Cari dan ganti.** *Cari* dan *Ganti dengan* bekerja pada seluruh nama yang disusun oleh masker.

- *Ekspresi reguler* memperlakukan pencarian sebagai ekspresi reguler; penggantinya lalu dapat memakai `\1` untuk
  sebuah grup.
- *Peka huruf besar* membedakan huruf kapital dari huruf kecil.
- *Hanya padanan pertama* mengganti satu padanan di setiap nama, bukan semuanya.

**Huruf.** *Tetap*, *kecil*, *BESAR*, *Awal Kata Besar*, atau *Hanya pertama*.

*Rapikan nama* memperbaiki nama sebelum ketiga langkah itu: bita yang bukan UTF-8 dibaca dalam *Kode halaman* yang
Anda pilih, karakter kendali menjadi `_`, dan nama dalam satu direktori yang hanya berbeda huruf besar-kecilnya
diberi nomor.

Berkas yang namanya tidak berubah dibiarkan. Nama yang saling bertukar di antara berkas, `a` menjadi `b` dan `b`
menjadi `a`, diganti dengan benar.

### Nama yang perlu dirapikan

*Berkas > Alat ganti nama > Pilih nama buruk* menandai setiap berkas di panel yang namanya akan diubah oleh *Rapikan
nama*: nama yang bukan UTF-8 yang sah, nama yang ditulis dalam bentuk Unicode terurai, nama yang mengandung karakter
kendali, dan nama yang berbeda dari nama lain hanya dalam huruf kapitalnya. `Alt+A` dengan *Rapikan nama* dicentang
lalu mengganti nama berkas-berkas itu.

## Menghapus

`F8`, atau `Del` saat baris perintah kosong, menghapus pilihan setelah bertanya. `Shift+F8`, `Shift+Del`, atau
*Berkas > Hapus satu berkas* menghapus berkas di bawah kursor, apa pun yang sedang ditandai.

![Kotak Hapus yang menanyakan apakah sebuah berkas akan dihapus, dengan opsi Hapus rekursif](shots/erase.svg)

- *Hapus rekursif* menghapus direktori beserta seluruh isinya tanpa bertanya tentang masing-masing.
- *Pindahkan ke Tempat Sampah* ditampilkan bila [Tempat Sampah](drives.md#tempat-sampah) digunakan. Bila tidak
  dicentang, berkas dihapus untuk selamanya.

Tanpa *Hapus rekursif* Anda ditanya tentang direktori yang tidak kosong, dan tentang berkas yang tidak dapat Anda
tulisi; setiap pertanyaan dapat dijawab untuk semua sisanya. Pertanyaan mana yang diajukan sama sekali diatur di
halaman [Konfirmasi](settings.md#konfirmasi) pada pengaturan.

Penghapusan yang lama dapat dikirim ke latar belakang, seperti halnya penyalinan.

## Urungkan

`Ctrl+Z`, atau *Berkas > Urungkan operasi berkas*, membatalkan operasi berkas terakhir, dan bila ditekan lagi,
operasi sebelumnya, hingga lima puluh. Perintah ini menyatakan apa yang akan dilakukannya dan bertanya dulu.

| Operasi | Yang dilakukan Urungkan |
|---|---|
| Penyalinan, `F5` atau tempel | Menghapus apa yang dibuat oleh penyalinan, tetapi hanya berkas yang belum diubah oleh apa pun sejak itu: ke Tempat Sampah di disk, untuk selamanya di tempat lain |
| Pemindahan, `F6` atau potong dan tempel | Memindahkan berkas kembali |
| Penggantian nama, `F6`, `Alt+F6`, `Shift+F6` atau `Alt+A` | Mengembalikan nama lama |
| Penghapusan ke [Tempat Sampah](drives.md#tempat-sampah) | Memulihkan berkas dari Tempat Sampah |
| Direktori baru dari `F7` | Menghapusnya, bila masih kosong |

Berkas yang ditimpa oleh penyalinan atau pemindahan hilang untuk selamanya, dan pertanyaannya menyebutkan berapa
banyak berkas itu. Penghapusan untuk selamanya, atribut, dan tautan tidak dapat dibatalkan, begitu pula penyalinan
atau pemindahan ke dalam atau ke luar arsip. Daftar operasi bertahan sampai Navigator ditutup dan dipakai bersama
oleh setiap jendela pengelola berkas. Selama baris perintah berisi teks, `Ctrl+Z` diserahkan kepada baris perintah.

## Atribut berkas

`Alt+E` mengubah atribut pilihan. Hanya yang Anda ubah yang diterapkan, sehingga berkas yang berbeda dalam hal lain
tetap mempertahankan perbedaannya. *Rekursif* juga menerapkan perubahan pada semua isi direktori.

![Kotak Atribut Berkas pada halaman Mode: bit izin, mode oktal, pengguna, grup, dan tanggal](shots/file-attributes.svg)

- *Mode* berisi izin: kisi baca, tulis, dan eksekusi untuk pemilik, grup, dan lainnya, yang sama dalam bentuk
  bilangan oktal, pemilik dan grup, serta tanggal dan waktu. Di kisi itu `R`, `W`, dan `X` mencentang satu baris
  penuh.
- *ACL* mendaftar entri kendali akses di luar mode, serta menambah, menyunting, dan menghapusnya.
- *Xattr* mendaftar atribut tambahan.
- *Flag* berisi flag sistem berkas, seperti immutable dan append-only.

Kotak yang menampilkan `?` berarti berkas-berkas berbeda di situ; biarkan saja untuk mempertahankan setiap berkas
apa adanya.

### Entri ACL

*Tambah* dan *Edit* di halaman *ACL* membuka satu entri. *Jenis* menyatakan apakah entri itu menyebut pengguna atau
grup, *Nama* memilih yang mana, dan *Izin* adalah *Baca*, *Tulis*, dan *Jalankan*. *Bawaan, diwarisi berkas baru*
menjadikannya entri bawaan sebuah direktori: apa yang dibuat di dalam direktori itu mewarisinya.

### Atribut tambahan

*Tambah* dan *Edit* di halaman *Xattr* membuka satu atribut, berikut *Nama* dan *Nilai*-nya. Nilai berupa teks,
atau `0x` diikuti digit heksadesimal, atau `0s` diikuti base64. Tanda kutip di sekeliling nilai membuatnya tetap
teks.

## Tautan

`Shift+F5` membuat tautan ke pilihan di direktori yang Anda sebutkan.

![Kotak Buat tautan: tempat tautan dibuat, simbolik atau keras, dan opsi Tautan relatif](shots/links.svg)

- *Tautan simbolik* membuat berkas kecil yang berisi jalur berkas asli. Tautan ini dapat menunjuk ke direktori, dan
  ke disk lain.
- *Tautan keras* memberi berkas nama kedua. Ini hanya berlaku untuk berkas, dan hanya pada sistem berkas yang sama.
- *Tautan relatif* menulis jalur relatif terhadap tautan, sehingga tautan dan berkas aslinya dapat dipindahkan
  bersama. Ini hanya berlaku untuk tautan simbolik.

*Berkas > Tautan* menyediakan lebih banyak: menyunting tujuan tautan, menjadikan tautan relatif atau absolut,
menandai tautan putus, dan menampilkan setiap nama yang dimiliki berkas bertautan keras.

### Mengubah tujuan tautan

*Berkas > Tautan > Edit tujuan tautan* mengubah tautan simbolik yang dipilih.

- Bila satu tautan dipilih, sebuah baris memuat tujuannya untuk Anda sunting. *Tautan relatif* menulis tujuan baru
  itu relatif terhadap tautan.
- Bila beberapa, *Cari* dan *Ganti dengan* mengubah bagian yang sama dari setiap tujuan, yang dibutuhkan oleh pohon
  direktori yang telah dipindahkan.

*Jadikan relatif* dan *Jadikan absolut* menulis ulang tujuan setiap tautan yang dipilih ke bentuk sebaliknya, tetap
mencapai berkas yang sama. *Pilih tautan putus* menandai setiap tautan di panel yang tidak menunjuk ke mana pun:
tautan yang diberi tanda `!` dalam daftar bila daftar itu tidak menampilkan ikon.

### Setiap nama sebuah berkas

Berkas dengan tautan keras memiliki beberapa nama, mungkin di direktori yang berbeda. *Berkas > Tautan > Tampilkan
tautan keras* menemukan setiap nama yang dimiliki berkas di bawah kursor pada sistem berkasnya dan mendaftarkannya di
panel, sebagaimana [Cari Berkas](panels.md#cari-berkas) mendaftar apa yang ditemukannya; `Enter` pada `..` kembali.
Direktori yang tidak boleh Anda baca dilewati, sehingga nama yang ditemukan mungkin lebih sedikit daripada yang
dimiliki berkas itu. Kolom *Tautan* pada tampilan rinci menunjukkan berapa banyak nama yang dimiliki sebuah berkas.

## Memecah dan menggabungkan

*Berkas > Pecah/gabung* bekerja pada berkas di bawah kursor, dan nama berkas itu menentukan mana dari keduanya yang
dilakukan.

### Memecah

Setiap berkas biasa dipecah menjadi bagian-bagian bernama `NAME.001`, `NAME.002`, dan seterusnya, di direktori yang
Anda sebutkan.

![Kotak Pecah berkas: tempat bagian-bagian ditaruh, ukuran satu bagian, dan opsi berkas checksum](shots/split.svg)

- *Ukuran bagian* adalah ukuran setiap bagian: jumlah bita, atau angka yang diikuti `K`, `M`, atau `G`, seperti
  `100M` atau `1.44M`.
- *Tulis berkas checksum (.crc)* juga menulis `NAME.crc`, yang memuat nama, ukuran, dan checksum berkas. Dengan
  berkas itu, berkas gabungan dapat diperiksa.

Berkas yang tidak lebih besar dari satu bagian tidak dipecah. Total Commander, Double Commander, dan 7-Zip dapat
menggabungkan bagian-bagian ini.

### Menggabungkan

Pada sebuah bagian (`NAME.001`) atau pada `NAME.crc` dari satu set, perintah ini menyatukan kembali berkas di
direktori yang Anda sebutkan. Perintah ini membaca bagian-bagian secara berurutan sampai ada yang hilang. Dengan
berkas `.crc`, hasilnya juga diperiksa; bila checksum tidak cocok, berkas tetap disimpan dan Anda diberi tahu.

## Enkode dan dekode UU

Enkode UU mengubah berkas apa pun menjadi teks biasa yang dapat dikirim ke tempat yang hanya menerima teks.

### Mengenkode

`Ctrl+F7` mengenkode berkas di bawah kursor menjadi `NAME.uue`. Berkas yang besar ditulis dalam beberapa bagian,
masing-masing satu berkas.

![Kotak Enkode UU: berkas yang ditulis, prefiks, tingkat checksum, baris per bagian, dan akhir baris](shots/uu-encode.svg)

- *Prefiks* menambahkan baris sebelum data: tanggal dan waktu berkas, tabel karakter yang digunakan, dan statistik.
- *Tingkat checksum* menambahkan checksum agar kerusakan dapat ditemukan saat mendekode: tidak ada, untuk seluruh
  berkas, untuk setiap bagian, untuk setiap baris, atau yang 64-bit.
- *Baris per bagian* adalah berapa banyak baris data yang masuk ke satu bagian.
- *Format berkas tujuan* memilih bagaimana baris diakhiri: seperti di DOS, atau seperti di UNIX.

### Mendekode

`Ctrl+F8` mendekode berkas di bawah kursor ke direktori yang Anda sebutkan. Satu berkas dapat memuat beberapa berkas
terenkode beserta bagian-bagiannya dalam urutan apa pun.

- *Periksa berkas yang ada* bertanya dulu sebelum mengganti berkas yang sudah ada.
- *Tampilkan pesan galat* menampilkan setiap galat yang ditemukan dalam data.
- *Simpan berkas rusak* tetap menulis berkas meskipun datanya rusak.

## Checksum

Daftar checksum memuat digest setiap berkas, sehingga berkas-berkas itu dapat diperiksa nanti terhadap kerusakan
atau perubahan.

![Kotak Hitung Checksum: lima algoritme, satu daftar atau satu daftar per berkas, dan nama daftar](shots/checksums.svg)

*Berkas > Enkode > Checksum > Hitung* menghitung hash berkas bertanda, dan semua isi direktori bertanda.

- *Algoritme* adalah *MD5*, *SHA-1*, *SHA-256*, *SHA-512*, atau *BLAKE2b*.
- *Satu daftar untuk semua berkas* menulis satu daftar, yang namanya diisi di baris *Berkas daftar*. *Tiap berkas
  daftarnya sendiri* menulis satu daftar di samping setiap berkas.

*Verifikasi* membaca daftar bertanda, atau daftar di bawah kursor, menghitung ulang hash berkas yang disebut di
dalamnya, dan melaporkan berapa banyak yang cocok. Berkas yang tidak cocok, atau yang hilang, didaftar di bawah
*Masalah*.

Daftar-daftar ini sama dengan yang ditulis dan diperiksa oleh `md5sum`, `sha256sum`, dan kerabatnya, sehingga
masing-masing pihak dapat memverifikasi milik pihak lain. Algoritme sebuah daftar dikenali dari namanya, seperti
`.sha256sum`, `.sha256`, atau `SHA256SUMS`, dan bila tidak, dari panjang digest-nya.

## Enkripsi

*Berkas > Enkode > Enkripsi* mengenkripsi dan mendekripsi berkas dengan GnuPG (`gpg`) atau `age`. Program yang
tidak terpasang tampil kelabu.

![Kotak Enkripsi Berkas: program, frasa sandi atau kunci penerima, dan dua opsi](shots/encryption.svg)

*Enkripsi* bekerja pada berkas bertanda, dan semua isi direktori bertanda. Setiap berkas ditulis di sampingnya
sebagai `NAME.gpg` atau `NAME.age`.

- *Program* adalah *GnuPG (gpg)* atau *age*.
- *Enkripsi untuk* sebuah *Frasa sandi*, yang diketik dua kali, atau untuk *Kunci penerima*. Penerima dipisahkan
  dengan spasi: ID kunci atau sidik jari untuk gpg, kunci atau berkas kunci untuk age. *Kunci* memilih dari kunci
  gpg.
- *ASCII armor* menulis berkas terenkripsi sebagai teks; gpg menamainya `NAME.asc`.
- *Hapus aslinya* menghapus setiap berkas setelah salinan terenkripsinya ditulis.

*Dekripsi* bekerja pada berkas terenkripsi yang bertanda, atau berkas di bawah kursor, dan menulis masing-masing
kembali di sampingnya dengan namanya tanpa akhiran. Frasa sandi hanya diminta bila sebuah berkas memerlukannya, dan
hanya sekali untuk semuanya.

## Konversi teks

*Berkas > Enkode > Konversi teks* menulis ulang berkas teks bertanda, atau berkas di bawah kursor, dalam enkode lain
atau dengan akhir baris lain. Setiap berkas diubah di tempatnya.

![Kotak Konversi Berkas Teks: enkode yang ditulis, cara membaca berkas lain, dan akhir baris](shots/convert-text.svg)

- *Enkode* adalah enkode yang digunakan untuk menulis berkas.
- *Baca non-UTF-8 sebagai* adalah enkode yang diasumsikan untuk berkas yang bukan UTF-8 dan tidak memiliki penanda
  urutan bita. Bila tidak ada yang dipilih, berkas semacam itu dibiarkan.
- *Akhir baris*: *Pertahankan milik baris*, *LF (Unix)*, *CRLF (DOS, Windows)*, atau *CR (Mac klasik)*.
- *Pertahankan waktu berkas* memberi setiap berkas yang ditulis ulang waktu yang dimilikinya semula.

Berkas yang tampak biner, berkas yang teksnya tidak dapat ditulis dalam enkode pilihan, dan berkas yang sangat besar
dibiarkan, dan Anda diberi tahu alasannya. Berkas yang hasilnya tidak berubah tidak ditulis.

## Buka dengan

*Berkas > Buka dengan* membuka berkas di bawah kursor dalam salah satu aplikasi desktop, yang dipilih dari daftar
aplikasi yang menangani jenisnya, dengan aplikasi yang biasa di urutan pertama.

- *Aplikasi lain* mendaftar setiap aplikasi lain yang terpasang.
- *Jadikan bawaan* memilih aplikasi yang akan membuka jenis itu mulai sekarang, dan tidak membuka apa pun.
- *Perintah* meminta baris perintah Anda sendiri. `!.!` di dalamnya mewakili berkas; tanpa itu nama berkas
  ditaruh di akhir. Perintah dijalankan di konsol, dan setiap ekstensi menyimpan riwayat perintah yang digunakan.

Ini memerlukan `gio` milik desktop atau alat-alat KDE; lihat *Integrasi desktop* di halaman
[Komunikasi](settings.md#komunikasi) pada pengaturan. Berkas di server diambil terlebih dahulu. Apa yang diubah
oleh aplikasi tidak dikirim kembali; apa yang diubah oleh *Perintah* dikirim kembali, setelah perintah selesai.

`Enter` pada berkas yang tidak ditangani oleh entri mana pun di `extensions.ini` juga membukanya dalam aplikasi
desktop, selama *Serahkan berkas lain ke desktop* dicentang di halaman [Panel berkas](settings.md#panel-berkas).

## Cetak

`Ctrl+F9`, atau *Berkas > Cetak*, mencetak berkas yang dipilih setelah bertanya. Berkas dikirim ke pencetak sistem
melalui `lp`, atau `lpr` bila tidak ada `lp`, yang mencetak ke `$PRINTER` atau pencetak bawaan. Direktori dilewati,
dan tanda setiap berkas dihapus setelah berkas itu dikirim ke pencetak. Penyunting mencetak teksnya dengan `F8`.
