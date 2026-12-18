# Direktori HTTP

Plugin Direktori HTTP membuka daftar direktori sebuah server web di panel: halaman yang dibuat Apache, nginx, lighttpd, Caddy, atau `python -m http.server` dari sebuah direktori, seperti mirror sebuah distribusi, unduhan sebuah server build, atau folder bersama milik rekan kerja. Berkasnya didaftar seperti berkas sebuah direktori. `F3` menampilkan satu berkas, `F5` menyalin berkas keluar ke panel lain, dan `Enter` masuk ke direktori.

## Membukanya

- `Utilitas > Tautan > Direktori HTTP...`, atau *Direktori HTTP...* di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`:
  ketikkan alamatnya, seperti `https://mirror.example.org/pub/`.
- Di baris perintah saat memulai: `nav https://mirror.example.org/pub/`.

`Alt+H` (*Putuskan*) menutupnya, seperti tautan mana pun.

## Apa yang ditampilkan

Nama-nama berasal dari tautan di halaman: setiap tautan ke sesuatu di direktori itu adalah sebuah entri, dan yang berakhiran `/` adalah direktori. Tautan ke tempat lain, tautan pengurutan halaman, dan direktori induknya tidak disertakan. Waktu dan ukuran adalah yang ditampilkan halaman. Banyak server membulatkan ukuran (`12K`), sehingga ukuran di panel bisa jadi perkiraan; ukuran yang dipakai saat menampilkan atau menyalin adalah ukuran tepat dari server.

`F3` membaca berkas besar sepotong demi sepotong bila server mengizinkannya, sehingga berkas besar langsung terbuka. Bila tidak, berkas diambil utuh terlebih dahulu. Tidak ada yang dapat ditulis: menyalin ke panel, menghapus, mengganti nama, dan membuat direktori tampil abu-abu.

## Kata sandi

Server yang meminta kata sandi memerlukan login di alamatnya: `https://ann@files.example.org/private/`. Navigator lalu menanyakan kata sandi, dan *Simpan di keyring* menyimpannya di keyring desktop. Kata sandi hanya dikirim ke server itu, dan tidak diteruskan ke tempat mana pun server mengalihkan.

Utamakan alamat `https://` untuk apa pun yang memerlukan kata sandi: melalui `http://` kata sandi dikirim tanpa enkripsi.
