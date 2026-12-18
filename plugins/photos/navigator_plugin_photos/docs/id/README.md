# Foto

Plugin photos menampilkan di panel apa yang dikatakan EXIF sebuah gambar, mengganti nama gambar menurut kapan gambar
itu diambil, dan mengubah banyak gambar sekaligus. Plugin ini memerlukan Pillow, pustaka pencitraan Python
(`pip install Pillow`); tanpanya perintah-perintahnya berwarna abu-abu dan menyebutkan hal itu.

## Di panel

Kotak *Atur Kolom* (`Alt+K`) memiliki tiga kolom untuk tampilan rinci, semuanya mati pada awalnya:

| Kolom | Apa yang ditampilkannya |
|---|---|
| *Diambil* | Kapan gambar diambil, sesuai rekaman kamera |
| *Kamera* | Merek dan model kamera |
| *Piksel* | Lebar dan tingginya, sebagaimana gambar itu terlihat (gambar yang direkam kamera dalam keadaan diputar ditampilkan diputar) |

`Alt+B` (urutan) memiliki *menurut tanggal diambil*: gambar mulai dari yang tertua, lalu berkas yang tidak menyebutkan
kapan diambil.

Gambar hanya dibaca selama salah satu kolom ini ditampilkan, atau panel diurutkan menurut tanggal diambil, sehingga
plugin ini tidak menimbulkan biaya apa pun di direktori tempat Anda tidak memakainya. Gambar JPEG, TIFF, PNG, WebP dan
(dengan plugin Pillow untuknya) HEIC dan AVIF dapat dibaca.

## Ganti nama menurut tanggal diambil

Pilih gambar dan pilih `Utilitas > Plugin > Foto (EXIF) > Ganti nama menurut tanggal diambil...`, atau entri yang
sama di menu klik kanan sebuah gambar (di bawah *Plugin*). Ini membuka kotak ganti nama massal (`Alt+A`) dengan
tanggal diambil setiap gambar sebagai waktunya dan mask nama `[Y]-[M]-[D]_[h][m][s]`, sehingga `IMG_4021.jpg` menjadi
`2026-07-14_183302.jpg`. Semua yang dilakukan kotak itu tersedia: mengubah mask (`[Y][M][D]_[C:3]`, `[N]_[Y]`...),
melihat setiap nama baru sebelum apa pun diganti namanya, dan membatalkan penggantian nama dengan `Ctrl+Z`. Gambar
yang tidak menyebutkan kapan diambil memakai waktu berkasnya.

Mask yang Anda pakai untuk memulai di sini tidak disimpan sebagai mask kotak itu sendiri: `Alt+A` berikutnya dimulai
dari yang terakhir Anda pakai di sana.

## Ubah gambar

Pilih gambar dan pilih `Utilitas > Plugin > Foto (EXIF) > Ubah gambar...`:

| Pilihan | Apa yang dilakukannya |
|---|---|
| *Tegakkan* | Memutar setiap gambar sesuai cara kamera dipegang menurut rekamannya, sehingga gambar tampil tegak di mana pun |
| *Perkecil* | Mengecilkan gambar yang sisi terpanjangnya melebihi jumlah piksel yang diberikan; gambar yang lebih kecil dibiarkan apa adanya |
| *Hapus metadata* | Menghilangkan EXIF (kamera, pengaturan, tempat gambar diambil) dan profil warna. Lakukan ini sebelum membagikan gambar |
| *Pertahankan waktu berkas* | Berkas baru mempertahankan waktu modifikasi berkas aslinya |
| *Format berkas* | Menyimpan sebagai JPEG, PNG, WebP atau TIFF, atau masing-masing dalam formatnya sendiri |
| *Kualitas* | Untuk JPEG dan WebP: 95 hampir tidak bisa dibedakan dari aslinya, nilai lebih rendah lebih kecil |
| *Tulis* | Menimpa berkas asli, atau sebagai berkas baru yang namanya diberi akhiran (`photo_edited.jpg`) |

Menyimpan JPEG lagi menurunkan sedikit kualitas setiap kali, apa pun yang dipilih. Mengonversi ke format lain menulis
berkas baru (`photo.png`) dan membiarkan berkas aslinya. Setiap gambar ditulis utuh atau tidak sama sekali: gambar
yang gagal dicantumkan di akhir, dan yang lain tetap diproses.
