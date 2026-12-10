# Penampil

`F3` menampilkan berkas di bawah kursor tanpa mengubahnya. Penampil langsung terbuka, sebesar apa pun berkasnya.

![Penampil pada sebuah berkas Python, teksnya berwarna, dengan posisi di dalam berkas pada bingkai bawah](shots/viewer.svg)

## Tombol

| Tombol | Fungsinya |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Menggulir |
| `F2` | Melipat baris panjang, atau berhenti melipat |
| `F4` | Beralih antara teks, heksa, dan dump |
| `F5` | Pergi ke sebuah alamat |
| `F6` | Mengganti filter karakter |
| `F7` | Mencari; `Shift+F7` mencari lagi, `Ctrl+F7` mencari mundur |
| `Shift+F3` | Menampilkan berkas Markdown, HTML, atau sejenisnya dalam bentuk jadi, atau sebagai sumbernya |
| `Shift+F4` | Menyunting berkas |
| `Shift+F5` | Menyimpan berkas dengan nama lain |
| `Shift+F6` | Memilih enkode yang dipakai untuk membaca teks |
| `Ctrl+T` | Mengikuti akhir berkas yang terus bertambah |
| `Ctrl+G` | Menampilkan hanya baris yang cocok dengan sebuah teks |
| `Alt+PgDn` | Mendaftar berkas yang pernah dilihat |
| `Esc`, `F3` | Menutup penampil |

![Berkas yang sama dalam mode heksa: ofset, byte, dan karakter yang diwakilinya](shots/viewer-hex.svg)

Perintah yang sama ada di menu *Lihat*, yang muncul di bilah menu selama penampil terbuka.

Dalam mode heksa Anda dapat mengubah byte: ketik digit heksa di atasnya, atau tekan `Tab` lalu ketik karakter.
`Shift+F2` menulis perubahan ke berkas.

## Membuka berkas

| Tombol atau butir menu | Fungsinya |
|---|---|
| `F3`, *Berkas > Lihat > Apa adanya* | Menampilkan berkas di bawah kursor dengan cara yang paling cocok untuk jenisnya, lihat di bawah |
| `Alt+F3`, *Berkas > Lihat > Penampil lain* | Menampilkannya di penampil Navigator, tidak pernah sebagai tabel, arsip, atau dengan program dari `viewers.ini` |
| *Berkas > Lihat > Sebagai Teks*, *Sebagai Heksa* | Membuka penampil dalam mode teks atau mode heksa |
| *Berkas > Lihat > Sebagai Basis data* | Membuka berkas dBase atau SQLite sebagai [tabel](#tabel), apa pun namanya |
| *Berkas > Lihat > Sebagai Spreadsheet* | Membuka berkas CSV atau TSV sebagai tabel |
| *Berkas > Lihat > Buka* | Menampilkan berkas yang Anda pilih di [kotak berkas](dialogs.md#memilih-berkas), tanpa perlu pengelola berkas |
| `Alt+PgDn` | Menampilkan berkas dari daftar berkas yang pernah dilihat |

`F3` membuka berkas dBase, SQLite, atau CSV sebagai tabel dan masuk ke dalam arsip, seperti `Enter`. Selain itu,
bila `viewers.ini` menyebut sebuah program untuk berkas itu, program itulah yang menampilkannya ([asosiasi
berkas](user-menu.md#asosiasi-berkas)); jika tidak, penampil Navigator yang menampilkannya. Bila *Penampil
internal* tidak dicentang di halaman [Sistem](settings.md#sistem) pada pengaturan, `F3` menjalankan program dari
`viewers.ini`, atau `$PAGER` bila tidak ada.

`F3` pada direktori menghitung ukuran seluruh isinya.

## Yang ditampilkan secara khusus

Beberapa berkas ditampilkan sebagai sesuatu selain teksnya. `Shift+F3`, atau *Lihat > Tampilan markup*, beralih
antara tampilan itu dan teks berkas itu sendiri; tanda di bingkai bawah, misalnya `{Markdown}`, dicoret selama
Anda melihat teksnya, dan mengekliknya juga beralih.

![Berkas Markdown ditampilkan sebagai halaman: judul bergaris bawah, sebuah paragraf, daftar berbutir dan tabel, serta {Markdown} pada bingkai bawah](shots/markup-view.svg)

- **Markdown dan HTML** ditampilkan sebagai halaman: judul, daftar, tabel, kutipan, dan blok
  kode ditata, dan paragraf dialirkan selebar jendela. Terminal Anda mungkin dapat membuka tautan di halaman itu.
  Pencarian dengan `F7` mencari di teks berkas itu sendiri dan menunjukkan tempatnya di halaman.
- Dengan [plugin](plugins.md) *documents*, **berkas reStructuredText, EPUB, Word, dan OpenDocument** juga ditampilkan sebagai
  halaman, dan **PDF** sebagai teksnya, halaman demi halaman: gambar di dalamnya dilewati, dan `F7` tidak menemukan
  teks PDF, yang tersimpan terkompresi di dalam berkas.
- **Seni ANSI** (`.ans`) digambar dengan warnanya sendiri, seperti layar DOS atau BBS menggambarnya: blok dan garis
  code page 437-nya, enam belas warna VGA-nya, dan gerakan kursornya. `Shift+F3` menampilkan kode escape-nya sebagai
  gantinya.
- **Gambar** digambar sebagai gambar pada terminal yang mampu, melalui protokol grafis kitty atau sixel.
  Sebagian besar jenis gambar memerlukan paket Python Pillow (`pip install navigator-fm[images]`); tanpanya hanya
  PNG di kitty yang digambar. Di tempat lain byte gambar itu yang ditampilkan. `--graphics` di [baris
  perintah](command-line.md#warna-dan-karakter) menyatakan kemampuan terminal bila menanyakannya gagal.
- **JSON, YAML, TOML, XML, dan property list** dibuka sebagai teks, dan `Shift+F3` menampilkannya sebagai [pohon
  data](#pohon-data).
- **Berkas dBase, SQLite, dan CSV** dibuka sebagai [tabel](#tabel) catatan di jendelanya sendiri.

Berkas yang lebih besar dari 4 MB, atau gambar yang lebih besar dari 64 MB, ditampilkan sebagai teksnya.
Pengaturan [Jenis penampil](settings.md#jenis-penampil) menentukan jenis mana yang ditampilkan secara khusus, dan
dengan masker berkas apa.

## Tampilan cepat

`Ctrl+Q` menampilkan berkas di bawah kursor di tempat panel lain, dan mengikuti kursor saat bergerak. `Tab`
memindahkan papan ketik ke tampilan itu, tempat tombol-tombol penampil berlaku.

![Tampilan cepat di tempat panel kanan: teks berkas LICENSE di bawah kursor panel kiri](shots/quick-view.svg)

## Mencari

`F7` mencari di dalam berkas. `Shift+F7` mencari lagi dan `Ctrl+F7` mencari mundur.

![Kotak Cari penampil: teks, teks yang sama sebagai byte heksa, opsi, dan arah](shots/viewer-find.svg)

- *Cari* adalah teks yang dicari. *Heksa* adalah pencarian yang sama, ditulis sebagai byte dalam digit heksa;
  ketik di baris mana pun yang sesuai dengan yang Anda cari.
- *Peka huruf besar* membedakan huruf besar dari huruf kecil.
- *Kata utuh* melewati teks yang merupakan bagian dari kata yang lebih panjang.
- *Arah*: *Maju* menuju akhir berkas, atau *Mundur* menuju awalnya.

Pencarian dalam berkas besar menampilkan kemajuannya, dan *Henti*, `Esc`, atau `Enter` mengakhirinya.

## Pergi ke alamat

`F5` dalam mode heksa meminta *Alamat*, yaitu posisi di dalam berkas yang ditulis dalam heksa, lalu menampilkan
berkas mulai dari situ.

## Filter baris

`Ctrl+G`, atau *Lihat > Filter baris*, menampilkan hanya baris yang memuat sebuah teks.

![Kotak Filter baris: teks error, serta opsi Ekspresi reguler, Peka huruf besar, dan Balik](shots/filter-lines.svg)

- *Ekspresi reguler* memperlakukan teks sebagai ekspresi reguler.
- *Peka huruf besar* membedakan huruf besar dari huruf kecil.
- *Balik (baris yang tidak cocok)* menampilkan baris yang tidak memuatnya.

## Pohon data

`Shift+F3` pada berkas JSON, YAML, TOML, XML, atau property list menampilkan datanya sebagai pohon, dan `Shift+F3`
sekali lagi kembali ke teks. Baris paling bawah adalah jalur simpul di bawah kursor.

![Pohon data sebuah berkas JSON: kunci dan nilainya, cabang panels dan servers terbuka, dan .panels, jalur simpul di bawah kursor, di bagian bawah](shots/data-tree.svg)

| Tombol | Fungsinya |
|---|---|
| `F7` | Mencari di kunci dan nilai; `Shift+F7` mencari lagi |
| `Ctrl+S` | Menemukan kunci sambil Anda mengetiknya |
| `Ctrl+Ins` | Menyalin jalur simpul ke papan klip |
| `Ctrl+Shift+C` | Menyalin nilai simpul ke papan klip |
| `Shift+F4` | Menyunting berkas |
| `Esc` | Menutup jendela |

Menu *Data* memuat perintah yang sama, ditambah *Buka semua*.

## Mencari di tabel

`F7` di tabel mencari sebuah teks di dalam catatan. `Shift+F7` mengulangi pencarian.

- *Teks dicari* adalah teks yang dicari.
- *Peka huruf besar* membedakan huruf besar dari huruf kecil.
- *Cakupan*: *Di kolom kursor* hanya mencari di kolom tempat kursor berada, *Semua kolom* di setiap kolom.
- *Arah*: *Maju* dari kursor menuju catatan terakhir, *Mundur* menuju catatan pertama, atau *Semua cakupan* mulai
  dari catatan pertama.

## Tabel

Berkas dBase, SQLite, atau CSV dibuka sebagai tabel catatan.

![Berkas CSV sebagai tabel: baris kepala dengan lima kolom dan delapan catatan, serta 1/8 pada bingkai bawah](shots/table-view.svg)

- `F2` menampilkan struktur tabel: kolom-kolomnya dan tipenya.
- `F3` pada kolom memo menampilkan teks memo di sebuah kotak, tempat tombol-tombol penampil berlaku.
- `F6` pada berkas SQLite meminta sebuah kueri. Hanya kueri yang membaca yang dijalankan; berkas tidak pernah
  diubah.
- `Shift+F6` pada berkas CSV atau TSV menentukan cara memotongnya menjadi sel: *Pemisah* (*Koma*, *Titik koma*,
  *Tab*, *Pipa*, atau *Lainnya* dengan karakter yang diketik di sebelahnya), apakah *Baris pertama adalah kepala*,
  dan *Enkode*.
