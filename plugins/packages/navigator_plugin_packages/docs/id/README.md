# Paket

Plugin packages memberi tahu dari paket terpasang mana sebuah berkas berasal, dan memungkinkan Anda menelusuri apa yang dipasang oleh setiap paket. Plugin ini membaca basis data paket milik sistem itu sendiri: milik dpkg di Debian dan Ubuntu, milik pacman di Arch, milik rpm di Fedora dan openSUSE.

## Kolom Paket

Kotak *Atur Kolom* (`Alt+K`) memiliki kolom *Paket* untuk tampilan rinci, mati pada awalnya: paket yang memasang setiap berkas. Berkas yang tidak dipasang oleh paket mana pun, dan direktori yang dipakai bersama oleh beberapa paket, tidak menampilkan apa-apa. `Alt+B` (urutan) memiliki *menurut paket*.

Saat kolom ini pertama kali ditampilkan, basis data paket dibaca di latar belakang, yang memakan waktu beberapa detik pada sistem dengan banyak paket; kolom terisi setelah selesai. Basis data itu dibaca lagi hanya setelah paket dipasang atau dihapus.

## Paket berkas ini

*Paket berkas ini* di menu klik kanan sebuah berkas (di bawah *Plugin*) menyebutkan paket mana yang memasangnya, beserta versinya, dan menawarkan untuk mendaftar semua berkas paket itu sebagai daftar hasil pencarian, untuk dilihat atau disalin; `..` kembali ke direktori.

Pada sistem tempat `/bin` adalah tautan ke `/usr/bin`, sebuah berkas tetap ditemukan, jalur mana pun dari keduanya yang didaftar oleh paketnya.

## Paket terpasang

`Utilitas > Tautan > Paket terpasang...`, atau alamat `pkg:///`, membuka panel berisi setiap paket terpasang, beserta ukuran terpasangnya. Di dalam sebuah paket terdapat berkas yang dipasangnya, di direktorinya masing-masing, seperti keadaannya di disk sekarang: `F3` menampilkan satu berkas dan `F5` menyalinnya keluar. Tidak ada yang dapat diubah di sana.

Di panel itu, *Ke berkas di disk* di menu klik kanan (di bawah *Plugin*) membawa panel ke berkas tersebut, di tempat berkas itu sebenarnya berada.
