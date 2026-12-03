# Tombol dan warna

## Tombol pintas

*Opsi > Konfigurasi > Tombol pintas* mengubah tombol mana melakukan apa. Tombol-tombol didaftar dalam bagian-bagian,
satu untuk setiap tempat tombol itu bekerja: di mana saja, pengelola berkas, penyunting, penampil, kotak dialog,
dan seterusnya.

![Kotak Tombol Pintas: bagian-bagian di kiri, perintah dari satu bagian dengan tombolnya, dan tombol-tombol di kanan](shots/key-bindings.svg)

Pilih sebuah perintah dan tekan tombol yang Anda inginkan untuknya.

*Simpan* menulis seluruh set ke sebuah berkas, dan *Muat* membacanya. Navigator dilengkapi empat set: set
bawaannya, dan set yang meniru WordStar, DOS Navigator 1.51, dan Emacs.

Tombol pintas disimpan di `keybindings.ini` di direktori konfigurasi. Tombol yang memindahkan kursor di daftar dan
di teks bersifat tetap.

## Warna

*Opsi > Warna* mengubah warna tema yang sedang dipakai.

![Kotak Warna: grup Panel Berkas terpilih, butir-butirnya, warna depan dan belakang, atribut, dan contoh teks](shots/colors.svg)

- *Grup* dan *Item* memilih apa yang akan diwarnai.
- *Depan* dan *Belakang* memilih dari enam belas warna; baris di sampingnya menerima warna apa saja, sebagai nama
  atau sebagai `#rrggbb`.
- Kelima kotak mengatur tebal, redup, miring, garis bawah, dan terbalik. Kotak yang menampilkan `?` membiarkan
  atribut itu seperti yang diwarisi butir tersebut.

Layar mengikuti saat Anda mengubah sesuatu. *OK* menyimpan perubahan untuk tema ini; *Batal* mengembalikan
semuanya.

*Simpan palet* menyimpan warna sebagai tema milik Anda sendiri, yang kemudian ditemukan oleh `--theme` dan *Muat
palet*. *Muat palet* mengambil warna dari tema lain.

Untuk memakai tema lain, jalankan Navigator dengan `--theme NAME`; `--list-themes` menyebutkan nama-namanya.
