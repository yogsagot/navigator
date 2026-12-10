# Utilitas

## Menyunting lingkungan

*Utilitas > Edit lingkungan* menampilkan variabel lingkungan yang diberikan kepada program yang dijalankan dari
Navigator, dan memungkinkan Anda mengubahnya.

![Editor Variabel Lingkungan: variabel dalam daftar dan nilai variabel di bawah kursor](shots/environment.svg)

- *Variabel* mendaftar nama-namanya. Nilai variabel di bawah kursor ada di baris *Nilai*, tempat Anda dapat
  menyuntingnya.
- *Ganti nama* memberi variabel itu nama lain.
- *Tambahkan* menambahkan variabel baru.
- *Hapus* menghapus variabel di bawah kursor.
- *OK* menyimpan perubahan; *Batal* membuang semuanya.

Perubahan itu berlaku bagi program yang dijalankan Navigator sejak saat itu: penampil dan penyunting eksternal,
perintah menu pengguna, dan shell di konsol. Perubahan bertahan sampai Anda keluar dari Navigator.

## Informasi sistem

*Utilitas > Informasi Sistem* menampilkan jati diri mesin: *Papan induk* dan prosesor, *Drive disk*, *Memori*,
dan di bawah *Lainnya* sistemnya, kernelnya, nama host, dan berapa lama mesin sudah menyala.

![Kotak Informasi Sistem: papan induk, disk, memori, dan sistem](shots/system-information.svg)

## Kalender

*Utilitas > Kalender* menampilkan satu bulan, dengan hari ini ditandai. Di bawah minggu-minggunya, hari di bawah
kursor dituliskan lengkap dalam format tanggal dari pengaturan [Negara](settings.md#negara).

![Jendela Kalender yang menampilkan Januari 2026](shots/calendar.svg)

| Tombol | Fungsinya |
|---|---|
| Panah | Berpindah dari hari ke hari |
| `PgUp`, `PgDn` | Bulan sebelumnya dan berikutnya |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Tahun sebelumnya dan berikutnya |
| `M`, `Y` | Memilih bulan, atau tahun, dari daftar |
| `T` | Pergi ke hari ini; juga tombol *Ke tanggal hari ini* |
| `C` | Bertukar antara kalender lain dan kalender Gregorius |
| `Esc` | Menutup kalender |

Menu *Kalender* memuat perintah yang sama ditambah dua lagi. *Sistem kalender* menampilkan bulan itu dalam
kalender lain, misalnya kalender Ibrani, Islam, atau Persia. *Tampilan kalender* menentukan apa dari kalender itu
yang ditampilkan di samping bulan Gregorius: bulannya saja, harinya dituliskan lengkap dalam kalender itu di bawah
bulan Gregorius, bulannya dengan hari Gregorius dituliskan lengkap di bawahnya, atau kedua bulan berdampingan.

## Tabel karakter

`Ctrl+B`, atau *Utilitas > Tabel karakter*, menemukan sebuah karakter dan mengetikkannya di tempat kursor berada.

![Kotak Tabel Karakter: blok-blok di kiri, karakter Basic Latin, serta nama dan kode karakter yang dipilih](shots/character-table.svg)

- *Cari* menemukan karakter menurut namanya, misalnya `arrow` atau `euro`.
- Daftar di kiri memilih sekelompok karakter, dan baris di bawahnya mempersempit kelompok menurut nama.
- Kisi di kanan menampilkan kelompok itu. Karakter di bawah kursor dijelaskan di bagian bawah.
- *Sisipkan* mengetikkan karakter itu, dan *Salin* menaruhnya di papan klip.

Pada terminal yang diatur ke karakter ASCII biasa, tabel ini adalah *Tabel ASCII* DOS Navigator: 256 karakter,
dengan kode karakter di bawah kursor dalam desimal dan heksa.

## SmartPad

`Alt+Q`, atau *SmartPad* di menu `≡`, membuka buku catatan yang disimpan dari satu sesi ke sesi berikutnya. Setiap
kali dibuka, SmartPad menambahkan baris berisi tanggal dan waktu di akhir dan menaruh kursor di bawahnya, sehingga
catatan itu terbaca seperti log. SmartPad adalah jendela [penyunting](editor.md), dan menyimpan dirinya sendiri
saat Anda menutupnya.

## Menu sistem

Menu `≡`, di ujung kiri bilah menu, memuat hal-hal yang menyangkut Navigator secara keseluruhan.

| Butir menu | Fungsinya |
|---|---|
| *Tentang* | Menampilkan versi, lisensi, dan pembuatnya |
| *Palet perintah* | Menemukan [perintah](windows.md#palet-perintah) apa pun dari beberapa hurufnya |
| *Segarkan layar* | Menggambar ulang seluruh layar, menimpa apa yang ditinggalkan program lain |
| *Istirahat layar* | Memulai penyimpan layar sekarang juga |
| *Penangkap layar*, `Shift+Alt+Ins` | Menyalin sebuah persegi panjang dari layar ke papan klip |
| *Layar pengguna*, `Alt+F5` | Menampilkan [konsol](console.md#konsol) sampai sebuah tombol ditekan |
| *Jendela keluaran*, `Ctrl+O` | Menyingkirkan jendela untuk mengetik di konsol, dan memunculkannya kembali |
| *SmartPad*, `Alt+Q` | Membuka [buku catatan](#smartpad) |
| *Tempat Sampah nyala/mati* | Menampilkan atau menyembunyikan tempat sampah tempat berkas dijatuhkan untuk dihapus |
| *Permainan*, `Alt+F9` | Membuka [permainan](game.md) |

`Alt+X` keluar dari Navigator. Navigator bertanya dahulu; *Jangan tanya lagi* pada pertanyaan itu, atau
*Konfirmasi keluar* di halaman [Konfirmasi](settings.md#konfirmasi), mematikan pertanyaan itu.
