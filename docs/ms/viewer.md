# Pemapar

`F3` memaparkan fail di bawah kursor tanpa mengubahnya. Pemapar terbuka serta-merta walau sebesar mana pun fail itu.

![Pemapar pada fail Python, teksnya diwarnakan, dengan kedudukan dalam fail pada bingkai bawah](shots/viewer.svg)

## Kekunci

| Kekunci | Fungsi |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Tatal |
| `F2` | Balut baris panjang, atau berhenti membalut |
| `F4` | Tukar antara teks, hex dan dump |
| `F5` | Pergi ke alamat |
| `F6` | Tukar penapis aksara |
| `F7` | Cari; `Shift+F7` mencari lagi, `Ctrl+F7` mencari ke belakang |
| `Shift+F3` | Paparkan fail Markdown, HTML atau yang serupa dalam bentuk terolah, atau sebagai sumbernya |
| `Shift+F4` | Sunting fail |
| `Shift+F5` | Simpan fail dengan nama lain |
| `Shift+F6` | Pilih pengekodan yang digunakan untuk membaca teks |
| `Ctrl+T` | Ikuti hujung fail yang sedang bertambah |
| `Ctrl+G` | Paparkan hanya baris yang sepadan dengan teks |
| `Alt+PgDn` | Senaraikan fail yang pernah dipapar |
| `Esc`, `F3` | Tutup pemapar |

![Fail yang sama dalam mod hex: ofset, bait dan aksara yang diwakilinya](shots/viewer-hex.svg)

Arahan yang sama terdapat dalam menu *Lihat*, yang berada pada bar menu selagi pemapar terbuka.

Dalam mod hex anda boleh mengubah bait: taip digit hex di atasnya, atau tekan `Tab` dan taip aksara. `Shift+F2`
menulis perubahan itu ke dalam fail.

## Membuka fail

| Kekunci atau item | Fungsi |
|---|---|
| `F3`, *Fail > Lihat > Apa adanya* | Memapar fail di bawah kursor dengan cara yang paling sesuai untuk jenisnya, seperti di bawah |
| `Alt+F3`, *Fail > Lihat > Pemapar lain* | Memaparnya dalam pemapar Navigator, tidak pernah sebagai jadual, arkib atau dengan program `viewers.ini` |
| *Fail > Lihat > Sebagai Teks*, *Sebagai Heks* | Membuka pemapar dalam mod teks atau hex |
| *Fail > Lihat > Sebagai Pangkalan data* | Membuka fail dBase atau SQLite sebagai [jadual](#jadual), apa pun namanya |
| *Fail > Lihat > Sebagai Spreadsheet* | Membuka fail CSV atau TSV sebagai jadual |
| *Fail > Lihat > Buka* | Memapar fail yang anda pilih dalam [kotak fail](dialogs.md#memilih-fail), tanpa memerlukan pengurus fail |
| `Alt+PgDn` | Memapar fail daripada senarai fail yang pernah dipapar |

`F3` membuka fail dBase, SQLite atau CSV sebagai jadual dan masuk ke dalam arkib, seperti `Enter`. Jika tidak, apabila
`viewers.ini` menamakan program untuk fail itu, program itulah yang memaparkannya ([perkaitan fail](user-menu.md#perkaitan-fail));
jika tidak, pemapar Navigator yang memaparkannya. Apabila *Pemapar dalaman* tidak ditandakan pada halaman [Sistem](settings.md#sistem) dalam
tetapan, `F3` menjalankan program `viewers.ini`, jika tidak `$PAGER`.

`F3` pada direktori mengira saiz semua yang ada di dalamnya.

## Apa yang dipaparkan secara khas

Sesetengah fail dipaparkan sebagai sesuatu selain teksnya. `Shift+F3`, atau *Lihat > Paparan markup*, bertukar antara
itu dengan teks fail itu sendiri; tanda pada bingkai bawah, seperti `{Markdown}`, dilorek selagi anda melihat
teks, dan satu klik padanya juga bertukar.

![Fail Markdown dipaparkan sebagai halaman: tajuk bergaris bawah, satu perenggan, senarai berpeluru dan jadual, dengan {Markdown} pada bingkai bawah](shots/markup-view.svg)

- **Markdown dan HTML** dipaparkan sebagai halaman: tajuk, senarai, jadual, petikan dan blok kod
  disusun, dan perenggan dialirkan mengikut lebar tetingkap. Terminal anda mungkin membuka pautan pada halaman itu.
  Mencari dengan `F7` mencari teks fail itu sendiri dan menunjukkan tempatnya pada halaman.
- Dengan [pemalam](plugins.md) *documents*, **fail reStructuredText, EPUB, Word dan OpenDocument** turut dipaparkan sebagai
  halaman, dan **PDF** sebagai teksnya, halaman demi halaman: gambar di dalamnya ditinggalkan, dan `F7` tidak menemui
  teks PDF, kerana teks itu dimampatkan di dalam fail.
- **Seni ANSI** (`.ans`) dilukis dengan warnanya sendiri, seperti skrin DOS atau BBS melukisnya: blok dan garis code
  page 437-nya, enam belas warna VGA-nya, dan pergerakan kursornya. `Shift+F3` menunjukkan kod escape-nya sebagai
  ganti.
- **Gambar** dilukis sebagai gambar pada terminal yang mampu melukisnya, melalui protokol grafik kitty atau
  sixel. Kebanyakan jenis gambar memerlukan pakej Python Pillow (`pip install navigator-fm[images]`);
  tanpanya hanya PNG pada kitty dilukis. Di tempat lain bait gambar itu yang dipaparkan. `--graphics` pada
  [baris arahan](command-line.md#warna-dan-aksara) menyatakan apa yang mampu dilakukan terminal apabila bertanya kepadanya tidak berjaya.
- **JSON, YAML, TOML, XML dan senarai sifat** terbuka sebagai teks, dan `Shift+F3` memaparkannya sebagai [pepohon
  data](#pepohon-data).
- **Fail dBase, SQLite dan CSV** terbuka sebagai [jadual](#jadual) rekod dalam tetingkapnya sendiri.

Fail yang lebih besar daripada 4 MB, atau gambar yang lebih besar daripada 64 MB, dipaparkan sebagai teksnya. Tetapan
[Jenis pemapar](settings.md#jenis-pemapar) menyatakan jenis mana yang dipaparkan secara khas, dan dengan topeng fail yang mana.

## Lihat pantas

`Ctrl+Q` memaparkan fail di bawah kursor di tempat panel satu lagi, dan mengikut kursor apabila ia bergerak. `Tab`
memindahkan papan kekunci ke dalam paparan itu, tempat kekunci pemapar berfungsi.

![Lihat pantas di tempat panel kanan: teks fail LICENSE di bawah kursor panel kiri](shots/quick-view.svg)

## Mencari

`F7` mencari dalam fail. `Shift+F7` mencari lagi dan `Ctrl+F7` mencari ke belakang.

![Kotak Cari pemapar: teks, teks yang sama sebagai bait hex, pilihan dan arah](shots/viewer-find.svg)

- *Cari* ialah teks yang dicari. *Hex* ialah carian yang sama ditulis sebagai bait dalam digit hex; taip pada
  baris mana yang sesuai dengan apa yang anda cari.
- *Sensitif huruf besar* membezakan huruf besar daripada huruf kecil.
- *Kata penuh* melangkau teks yang menjadi sebahagian daripada perkataan yang lebih panjang.
- *Arah*: *Ke hadapan* ke arah hujung fail, atau *Ke belakang* ke arah permulaannya.

Carian pada fail besar menunjukkan kemajuannya, dan *Henti*, `Esc` atau `Enter` menamatkannya.

## Pergi ke alamat

`F5` dalam mod hex meminta *Alamat*, kedudukan dalam fail yang ditulis dalam hex, dan memaparkan fail dari situ.

## Menapis baris

`Ctrl+G`, atau *Lihat > Penapis baris*, memaparkan hanya baris yang mengandungi teks.

![Kotak Penapis baris: teks error, dan pilihan Ungkapan nalar, Sensitif huruf besar dan Songsangkan](shots/filter-lines.svg)

- *Ungkapan nalar* menganggap teks itu sebagai ungkapan nalar.
- *Sensitif huruf besar* membezakan huruf besar daripada huruf kecil.
- *Songsangkan (baris yang tidak sepadan)* memaparkan baris yang tidak mengandunginya.

## Pepohon data

`Shift+F3` pada fail JSON, YAML, TOML, XML atau senarai sifat memaparkan datanya sebagai pepohon, dan `Shift+F3` sekali lagi kembali
ke teks. Baris di bahagian bawah ialah laluan nod di bawah kursor.

![Pepohon data bagi fail JSON: kunci dan nilainya, cabang panels dan servers terbuka, dan .panels, laluan nod di bawah kursor, di bahagian bawah](shots/data-tree.svg)

| Kekunci | Fungsi |
|---|---|
| `F7` | Cari kunci dan nilai; `Shift+F7` mencari lagi |
| `Ctrl+S` | Cari kunci semasa anda menaipnya |
| `Ctrl+Ins` | Salin laluan nod ke papan keratan |
| `Ctrl+Shift+C` | Salin nilai nod ke papan keratan |
| `Shift+F4` | Sunting fail |
| `Esc` | Tutup tetingkap |

Menu *Data* mempunyai arahan yang sama, dan *Buka semua*.

## Mencari dalam jadual

`F7` dalam jadual mencari teks dalam rekod. `Shift+F7` mengulangi carian itu.

- *Teks dicari* ialah teks yang dicari.
- *Sensitif huruf besar* membezakan huruf besar daripada huruf kecil.
- *Skop*: *Di lajur kursor* mencari hanya dalam lajur tempat kursor berada, *Semua lajur* dalam setiap lajur.
- *Arah*: *Ke hadapan* dari kursor ke arah rekod terakhir, *Ke belakang* ke arah rekod pertama, atau *Semua skop*
  bermula dari rekod pertama.

## Jadual

Fail dBase, SQLite atau CSV terbuka sebagai jadual rekod.

![Fail CSV sebagai jadual: baris pengepala lima lajur dan lapan rekod, dan 1/8 pada bingkai bawah](shots/table-view.svg)

- `F2` memaparkan struktur jadual: medan dan jenisnya.
- `F3` pada medan memo memaparkan teks memo dalam kotak, tempat kekunci pemapar berfungsi.
- `F6` pada fail SQLite meminta pertanyaan. Hanya pertanyaan yang membaca dijalankan; fail tidak pernah diubah.
- `Shift+F6` pada fail CSV atau TSV menetapkan cara ia dipotong menjadi sel: *Pemisah* (*Koma*, *Koma bertitik*, *Tab*,
  *Paip*, atau *Lain* dengan aksara yang ditaip di sebelahnya), sama ada *Baris pertama pengepala*, dan
  *Pengekodan*.
