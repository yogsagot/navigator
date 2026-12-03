# Penyunting

`F4` membuka berkas di bawah kursor di penyunting. Setiap perintah juga ada di menu *Editor*, yang berada di bilah
menu selama sebuah penyunting terbuka.

![Penyunting pada sebuah berkas Python: teksnya berwarna, serta baris, kolom, akhir baris, dan pengodean di bingkai bawah](shots/editor.svg)

## Tombol

| Tombol | Fungsinya |
|---|---|
| `F2` | Simpan |
| `Shift+F2` | Simpan dengan nama lain |
| `Ctrl+F4` | Tutup penyunting; ia bertanya dulu jika teks telah diubah |
| `Alt+Backspace` | Urungkan |
| `Alt+Shift+Backspace` | Ulangi |
| `Ctrl+Y` | Hapus baris |
| `Ctrl+Backspace` | Hapus kata di sebelah kiri |
| `Ctrl+N` | Sisipkan baris |
| `F7`, `Ctrl+F7` | [Cari dan ganti](#cari-dan-ganti) |
| `Alt+G` | [Pergi ke sebuah baris](#pergi-ke-sebuah-baris) |
| `Alt+PgUp` | Daftar berkas yang pernah disunting |

## Membuka berkas

| Tombol atau butir | Yang dibukanya |
|---|---|
| `F4` | Berkas di bawah kursor |
| `Alt+F4`, `Ctrl+K`, *Berkas > Edit > Editor lain* | Berkas di bawah kursor di penyunting yang lain: lihat di bawah |
| `Shift+F4`, *Berkas > Edit > Edit berkas baru* | Berkas yang Anda namai di [kotak berkas](dialogs.md#memilih-berkas). Nama yang belum ada dibuat saat Anda menyimpan |
| *Berkas > Edit > Buka* | Berkas yang Anda pilih di kotak berkas, tanpa memerlukan pengelola berkas. Nama yang belum ada dibuat saat Anda menyimpan |
| `Alt+PgUp` | Berkas dari daftar berkas yang pernah disunting |

`F4` memakai penyunting milik Navigator, dan *Editor lain* memakai program lain: program yang disebutkan
`editors.ini` untuk berkas itu ([asosiasi berkas](user-menu.md#asosiasi-berkas)), atau jika tidak ada, daftar
penyunting yang terpasang di terminal, seperti `vim` atau `nano`, dan yang Anda pilih berjalan di jendelanya sendiri.
Dengan *Editor internal* tidak dicentang di halaman [Sistem](settings.md#sistem) pada pengaturan, kedua tombol itu
bertukar tempat: `F4` menjalankan program dari `editors.ini`, atau jika tidak ada, `$EDITOR`, dan *Editor lain*
memakai penyunting milik Navigator. `Ctrl+K` disediakan karena banyak pengelola jendela menutup terminal pada
`Alt+F4`.

`F4` pada sebuah direktori membuka [atribut berkasnya](file-operations.md#atribut-berkas).

Berkas yang pernah disunting terbuka di tempat Anda meninggalkannya.

## Blok dan papan klip

Tahan `Shift` sambil menggerakkan kursor, atau seret dengan tetikus, untuk menandai blok.

| Tombol | Fungsinya |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Salin blok |
| `Shift+Del`, `Ctrl+X` | Potong blok |
| `Shift+Ins`, `Ctrl+V` | Tempel |
| `Ctrl+Del` | Hapus blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Menjorokkan dan mengurangi jorokan blok |
| `Alt+Shift+U`, `Alt+Shift+L` | Jadikan blok huruf besar, huruf kecil |
| `Alt+T` | Urutkan baris-baris blok |
| `Alt+H` | Sembunyikan atau tampilkan blok |

[Menyalin dan menempel](clipboard.md) menjelaskan tombol salin dan tempel mana yang berfungsi di terminal mana.

Submenu *Opsi* mengubah perilaku jendela ini, seperti penjorokan otomatis, nomor baris, dan penyorotan sintaks. Apa
yang dimiliki penyunting baru sejak awal diatur di halaman [Editor/Penampil](settings.md#editorpenampil) pada
pengaturan.

## Cari dan ganti

`F7` mencari teks dan `Ctrl+F7` menggantinya. `Shift+F7` mengulangi pencarian terakhir, termasuk penggantiannya.

Kotak itu terbuka dengan tebakan tentang apa yang Anda cari: teks bertanda jika berada di satu baris, atau jika tidak,
kata di bawah kursor.

![Kotak Ganti milik penyunting: teks yang dicari, teks baru, opsi, arah, cakupan, dan asal](shots/editor-replace.svg)

- *Teks dicari* adalah teks yang akan dicari. `Down` pada baris itu membuka riwayat pencarian sebelumnya.
- *Teks baru*, saat mengganti, adalah apa yang ditaruh sebagai penggantinya.

### Opsi

- *Peka huruf besar* membedakan huruf kapital dari huruf kecil.
- *Hanya kata utuh* melewati kecocokan yang merupakan bagian dari kata yang lebih panjang.
- *Tanya saat mengganti* bertanya sebelum setiap penggantian: *Ya*, *Tidak*, *Semua* untuk yang ini dan setiap yang
  berikutnya, atau *Batal*.

### Tempat mencari

- *Arah*: *Maju* menuju akhir teks, atau *Mundur* menuju awalnya.
- *Cakupan*: *Global* mencari di seluruh teks, *Teks terpilih* hanya di blok bertanda.
- *Asal*: *Semua cakupan* dimulai dari awal cakupan, *Dari kursor* dari kursor.

### Mengganti

*OK* mengganti kecocokan pertama. *Ganti semua* mengganti setiap kecocokan, dan memberi tahu berapa banyak yang
diganti. Setiap penggantian dapat diurungkan satu per satu.

### Bilah pencarian

`Ctrl+F` dan `Ctrl+R` membuka sebuah bilah di dalam jendela penyunting, bukan kotak. Bilah itu mencari sambil Anda
mengetik, menyorot setiap kecocokan di layar, dan dapat mencari dengan ekspresi reguler.

## Pergi ke sebuah baris

![Kotak Ke Baris dengan 120, angka yang terakhir diketik, di barisnya](shots/go-to-line.svg)

`Alt+G` menanyakan nomor baris dan menaruh kursor di baris itu. Baris dihitung dari 1. Kotak itu terbuka dengan angka
yang terakhir Anda ketik.

## Margin

![Kotak Margin Format: margin kiri 0, margin kanan 72, dan jorokan paragraf 4](shots/margins.svg)

*Editor > Paragraf > Margin* mengatur tiga angka yang menjadi batas kerja pemformatan paragraf. Angka-angka itu hanya
berlaku untuk jendela penyunting ini; nilai awalnya berasal dari pengaturan penyunting.

- *Margin kiri* adalah kolom tempat setiap baris dimulai.
- *Margin kanan* adalah kolom terakhir yang boleh dicapai sebuah baris.
- *Paragraf* adalah kolom tempat baris pertama sebuah paragraf dimulai.

Untuk memformat paragraf, tandai sebagai blok lalu tekan `Alt+J` untuk meratakannya kiri-kanan, `Alt+L` untuk
merapatkannya ke margin kiri, `Alt+R` ke margin kanan, atau `Alt+C` untuk menempatkannya di tengah. Seluruh blok
diperlakukan sebagai satu paragraf.

## Penyorotan sintaks

Penyunting dan penampil mewarnai teks sebuah program, halaman web, berkas konfigurasi, dan banyak lainnya menurut
jenis setiap bagiannya. Pewarnaan yang didapat sebuah berkas ditentukan oleh namanya, di `highlight.ini`, dan untuk
skrip tanpa akhiran yang dikenal, oleh baris pertamanya, seperti `#!/bin/sh`: *Opsi > Edit berkas sorotan* membuka
berkas itu di penyunting.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Setiap bagian adalah sebuah [masker berkas](panels.md#masker-berkas). Bagian pertama yang cocok dengan berkas dan
  menyebutkan `lexer` memilih bahasanya; berkas yang tidak diambil bagian mana pun diserahkan kepada Pygments untuk
  ditebak.
- `lexer` menyebutkan bahasanya, sebagaimana Pygments menamainya (`python3 -m pygments -L lexers` menampilkan
  daftarnya). `none` tidak mewarnai apa pun; `auto` membiarkan Pygments menebak dari nama dan isinya.
- Sebuah bagian juga dapat mengatur opsi penyunting untuk berkas-berkas itu, dengan nama yang dimilikinya di bagian
  `[editor]` pada `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending`, dan lainnya. Masing-masing diambil dari bagian cocok pertama yang mengaturnya.
  Komentar di berkas itu sendiri mencantumkan semuanya. Berkas yang pernah disunting mempertahankan opsi yang
  dimilikinya saat ditinggalkan.

Untuk satu jendela, *Editor > Jenis berkas* (`Ctrl+Shift+H`) memilih bahasa lain, dan *Editor > Opsi > Sorot
sintaks* mematikan dan menyalakan pewarnaan. Warnanya adalah warna tema.

## Pratinjau terpisah

*Editor > Opsi > Pratinjau terpisah* (`Ctrl+Shift+P`, atau `‖` di bingkai bawah) menampilkan berkas Markdown atau
HTML dalam bentuk terender di sebelah kanan teksnya, seperti yang ditampilkan [tampilan markup](viewer.md#yang-ditampilkan-secara-khusus)
milik `F3`, dan terus memperbaruinya sesuai yang Anda ketik. Sisi terender mengikuti teks: bagian atasnya adalah
bagian tempat baris pertama teks di layar berada. Seret garis di antara keduanya untuk memperlebar salah satu sisi;
klik ganda membaginya sama rata lagi. Butir ini berwarna kelabu untuk berkas lain. Sebuah berkas terbuka lagi dengan
pembagian seperti saat Anda meninggalkannya.

![Penyunting pada sebuah berkas Markdown: teks di kiri, catatan yang sama dalam bentuk terender di kanan](shots/editor-preview.svg)

## Server bahasa

Server bahasa adalah program yang memahami satu bahasa -- Python, C, Rust, Go, TypeScript, dan lainnya -- dan
memberi tahu apa yang salah dalam sebuah teks selagi teks itu ditulis. Dengan *Editor > Opsi > Server bahasa* aktif,
penyunting membuka teks di server untuk jenis berkasnya, mengirimkan apa yang Anda ketik, dan menggarisbawahi apa yang
dilaporkan server. Dengan *Nomor baris* aktif, sebuah tanda di samping nomor menunjukkan jenis baris itu: galat,
peringatan, atau catatan.

Server juga mengenal nama-nama di dalam teks: di mana masing-masing didefinisikan, di mana dipakai, dan apa itu.

| Tombol | Fungsinya |
|---|---|
| `Alt+Down` | Pergi ke masalah berikutnya, berputar kembali ke yang pertama; pesannya ditampilkan sekilas |
| `Alt+Up` | Pergi ke masalah sebelumnya |
| `F12` | Pergi ke tempat nama di kursor didefinisikan, membuka berkasnya jika berkas lain -- dalam proyek, di tab jendela proyek; beberapa tempat ditawarkan dalam sebuah kotak |
| `Shift+F12` | Setiap tempat nama di kursor dipakai, dalam sebuah kotak; pilih salah satu untuk pergi ke sana |
| `Ctrl+Alt+Left` | Kembali ke tempat asal `F12` atau referensi terakhir; tekan lagi untuk yang sebelumnya |
| `Ctrl+Shift+I` | Apa yang dikatakan server tentang nama di kursor -- tipenya, dokumentasinya -- di sampingnya, sampai tombol berikutnya |
| `Ctrl+Space` | Nama-nama yang dapat ditaruh di kursor, dalam kotak di bawahnya; mengetik mempersempit daftar, `Enter` menaruh yang dipilih menggantikan nama yang sudah dimulai. Jika hanya ada satu, langsung dimasukkan |
| `Ctrl+Shift+Space` | Panggilan tempat kursor berada: parameternya, dengan yang sedang diketik dibedakan |
| `Ctrl+Alt+L` | Tata letak teks seperti yang dilakukan server: jorokan, baris kosong, pemisah baris. Dengan blok bertanda, hanya baris-barisnya, jika server mampu |
| `Shift+F6` | Ganti nama dari nama di kursor: ia menanyakan nama baru, lalu mengubahnya di semua tempat nama itu dipakai |
| `Alt+Enter` | Apa yang ditawarkan server untuk dilakukan di sini -- memperbaiki masalah di bawah kursor, merapikan impor -- dalam sebuah kotak; pilih salah satu untuk melakukannya |

Apa yang diubah oleh tombol-tombol ini diubah di penyunting, tidak pernah langsung di disk: berkas yang terkena
perubahan tetapi tidak terbuka akan dibuka di jendelanya sendiri, teksnya diubah dan dibiarkan belum tersimpan,
sehingga Anda dapat melihatnya dan menyimpannya -- atau mengurungkannya di sana, satu langkah untuk setiap berkas.
Pelengkapan yang memerlukan impor juga membawa impor itu, dalam langkah urungkan yang sama.

Sebagian datang dengan sendirinya saat Anda mengetik: setelah `.` kotak nama terbuka, dan setelah `(` parameter
panggilan ditampilkan di samping kursor dan mengikuti Anda dari satu parameter ke berikutnya saat Anda mengetik
koma -- karakter mana yang melakukan ini adalah pilihan server.

Semuanya ada di *Editor > Server bahasa* dan, dengan klik kanan di teks, di *Alat server bahasa*, bersama
*Masalah* (`Ctrl+Alt+P`), yang mencantumkan setiap masalah dalam sebuah kotak untuk dipilih. Mengistirahatkan tetikus
di atas kata yang digarisbawahi juga menampilkan pesannya. `Ctrl+Shift+I` dan `Ctrl+Shift+Space` hanya sampai ke
Navigator di terminal yang memahami protokol papan ketik kitty; di tempat lain gunakan menu.

Opsi ini nonaktif untuk penyunting baru; *Server bahasa* di *Opsi > Konfigurasi > Editor/Penampil* mengaktifkannya
untuk setiap penyunting. Server mana yang berjalan untuk berkas mana diatur oleh `lsp.ini`, di samping
`navigator.ini`, yang dibuka oleh *Opsi > Edit berkas server bahasa*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Setiap bagian adalah sebuah [masker berkas](panels.md#masker-berkas); bagian pertama yang cocok dengan berkas memilih
  servernya.
- `command` adalah baris perintah server. Kosong, atau `none`, berarti tidak ada server untuk berkas-berkas itu.
- `language` adalah nama bahasa sebagaimana dikenal oleh server.
- `roots` menyebutkan berkas atau folder yang menandai folder teratas sebuah proyek, dicari dari folder berkas ke
  atas. Sebuah server dijalankan sekali untuk setiap proyek dan dipakai bersama oleh setiap berkas di dalamnya, dan
  dihentikan satu menit setelah berkas terakhirnya ditutup.

Berkas itu mencantumkan server-server yang umum: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server`, dan `jdtls`. Server-server itu bukan
bagian dari Navigator: pasang yang Anda inginkan. Server yang tidak terpasang diberitahukan sekali, saat sebuah berkas
pertama kali memintanya. Hanya berkas di disk yang dibuka di server; berkas di drive jarak jauh atau di dalam arsip
disunting seperti sebelumnya.

## Proyek

![Sebuah proyek: pohon foldernya di kiri, dua berkas dalam tab, dan teks berkas kedua](shots/project.svg)

*Berkas > Proyek > Buka* memilih sebuah folder dari [pohon](trees.md#ganti-direktori) dan membukanya sebagai
proyek: jendela penyunting dengan berkas-berkas folder itu dalam pohon di kiri dan sebuah tab untuk setiap berkas
yang terbuka di atas teks. Folder itu dapat berada di disk atau di mana saja yang dijangkau panel, seperti server
SFTP, arsip, atau kontainer; berkas dari drive lain diambil dan dikembalikan saat Anda menyimpannya, seperti yang
dilakukan `F4` di sana.

| Tombol atau tetikus | Fungsinya |
|---|---|
| `Enter` atau klik ganda pada berkas di pohon | Buka di sebuah tab, atau majukan tabnya |
| `Enter` pada direktori, `+`, `-` | Buka atau tutup cabangnya |
| `Alt+F1` | Berpindah antara pohon dan teks |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Tab berikutnya, tab sebelumnya |
| Klik pada tab | Tampilkan berkasnya |
| Klik pada `×` milik tab | Tutup tab itu; ia bertanya dulu jika teks telah diubah |
| Menyeret tab | Memindahkannya di sepanjang deretan tab |
| Klik kanan pada tab | *Tutup*, *Tutup semua*, *Tutup lainnya* |
| Menyeret garis di antara pohon dan teks | Memperlebar atau mempersempit pohon; klik ganda mengembalikannya |
| `Ctrl+R`, `Ctrl+H` di pohon | Baca ulang pohon; tampilkan atau sembunyikan berkas bertitik |

Setiap tab menyimpan kursor, blok, penanda, dan riwayat urungkannya sendiri, dan `F2`, pencarian, serta menu *Editor*
bekerja pada tab yang ditampilkan. `Ctrl+F2` menyimpan setiap tab yang diubah. Menutup jendela menanyakan setiap
berkas yang diubah satu per satu.

*Berkas > Proyek > Daftar* menampilkan daftar proyek yang pernah dibuka, yang terbaru lebih dulu, seperti daftar
berkas yang pernah disunting (`Space` menyematkan satu, `Delete` melupakannya). Sebuah proyek terbuka lagi seperti
saat Anda meninggalkannya: tab-tabnya, tab yang ditampilkan, posisi setiap berkas, lebar pohon, dan cabang-cabangnya
yang terbuka. Lima proyek terakhir yang dibuka juga tercantum di akhir menu *Proyek* itu sendiri, bernomor `1`
sampai `5`.
