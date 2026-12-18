# Foto

Pemalam photos memaparkan apa yang dinyatakan oleh EXIF sesuatu gambar dalam panel, menamakan semula gambar mengikut
masa ia diambil, dan mengubah banyak gambar sekali gus. Ia memerlukan Pillow, pustaka pengimejan Python
(`pip install Pillow`); tanpanya arahan dikelabukan dan menyatakan sebabnya.

## Dalam panel

Kotak *Tetapan Lajur* (`Alt+K`) mempunyai tiga lajur untuk paparan terperinci, dimatikan pada mulanya:

| Lajur | Apa yang dipaparkan |
|---|---|
| *Diambil* | Bila gambar diambil, seperti yang dirakam kamera |
| *Kamera* | Buatan dan model kamera |
| *Piksel* | Lebar dan tingginya, seperti yang dilihat (gambar yang dirakam kamera sebagai diputar dipaparkan diputar) |

`Alt+B` (susunan) mempunyai *mengikut tarikh diambil*: gambar dari yang paling lama, kemudian fail yang tidak
menyatakan bila ia diambil.

Gambar dibaca hanya semasa salah satu lajur ini dipaparkan, atau panel disusun mengikut tarikh diambil, jadi pemalam
ini tidak menanggung sebarang kos dalam direktori yang anda tidak menggunakannya. Gambar JPEG, TIFF, PNG, WebP dan
(dengan pemalam Pillow untuknya) HEIC dan AVIF dibaca.

## Namakan semula mengikut tarikh diambil

Pilih gambar dan pilih `Utiliti > Pemalam > Foto (EXIF) > Namakan semula mengikut tarikh diambil...`, atau entri yang
sama dalam menu klik kanan sesuatu gambar (di bawah *Pemalam*). Ia membuka kotak namakan semula pukal (`Alt+A`)
dengan tarikh diambil setiap gambar sebagai masanya dan mask nama `[Y]-[M]-[D]_[h][m][s]`, jadi `IMG_4021.jpg`
menjadi `2026-07-14_183302.jpg`. Semua yang dilakukan kotak itu tersedia: ubah mask (`[Y][M][D]_[C:3]`,
`[N]_[Y]`...), lihat setiap nama baharu sebelum apa-apa dinamakan semula, dan buat asal penamaan semula dengan
`Ctrl+Z`. Gambar yang tidak menyatakan bila ia diambil menggunakan masa failnya.

Mask yang anda mulakan di sini tidak disimpan sebagai mask kotak itu sendiri: `Alt+A` yang seterusnya bermula daripada
yang terakhir anda gunakan di situ.

## Mengubah gambar

Pilih gambar dan pilih `Utiliti > Pemalam > Foto (EXIF) > Ubah gambar...`:

| Pilihan | Apa yang dilakukannya |
|---|---|
| *Tegakkan* | Memutar setiap gambar mengikut cara kamera merakam ia dipegang, supaya ia dipaparkan tegak di mana-mana |
| *Kecilkan* | Mengecilkan gambar yang sisi terpanjangnya melebihi bilangan piksel yang diberi; gambar yang lebih kecil dibiarkan seperti sedia ada |
| *Buang metadata* | Meninggalkan EXIF (kamera, tetapan, tempat ia diambil) dan profil warna. Lakukan ini sebelum berkongsi gambar |
| *Kekalkan masa fail* | Fail baharu mengekalkan masa pengubahsuaian fail asal |
| *Format fail* | Menyimpan sebagai JPEG, PNG, WebP atau TIFF, atau setiap satu dalam formatnya sendiri |
| *Kualiti* | Untuk JPEG dan WebP: 95 hampir tidak dapat dibezakan daripada asal, lebih rendah lebih kecil |
| *Tulis* | Di atas fail asal, atau sebagai fail baharu yang namanya ditambah akhiran (`photo_edited.jpg`) |

Menyimpan JPEG sekali lagi kehilangan sedikit kualiti setiap kali, apa pun yang dipilih. Menukar kepada format lain
menulis fail baharu (`photo.png`) dan membiarkan fail asal. Setiap gambar ditulis sepenuhnya atau tidak langsung:
gambar yang gagal disenaraikan pada akhirnya, dan yang lain disiapkan.
