# Bantuan Navigator

Navigator adalah pembuatan ulang pengelola berkas dua panel DOS Navigator untuk terminal modern. Halaman-halaman ini
adalah manualnya: berkas yang sama inilah yang ditampilkan `F1` di dalam Navigator.

## Memulai

Layar memiliki bilah menu di atas, dua [panel](panels.md) berkas, [baris perintah](console.md) di bawahnya, dan
bilah tombol di baris paling bawah yang menyebutkan fungsi tombol-tombol fungsi. Di terminal yang melaporkannya,
menahan `Alt`, `Ctrl` atau `Shift` menampilkan fungsi tombol-tombol itu selama tombol tersebut ditahan.

| Tombol | Fungsinya |
|---|---|
| `Tab` | Beralih antara kedua panel |
| `Enter` | Masuk ke direktori, atau membuka berkas |
| `F3`, `F4` | [Melihat](viewer.md) atau [menyunting](editor.md) berkas |
| `F5`, `F6` | [Menyalin, atau mengganti nama dan memindahkan](file-operations.md#menyalin-dan-memindahkan) |
| `F7` | Membuat direktori |
| `F8` | Menghapus |
| `F10` | Membuka menu |
| `Ctrl+O` | Menampilkan [konsol](console.md) di balik jendela-jendela |
| `Alt+X` | Keluar |
| `F1` | Bantuan tentang apa yang sedang Anda kerjakan; lihat [Bantuan tentang bantuan](help.md) |

Setiap perintah ada di menu, dengan tombolnya di sampingnya. `Alt+Shift+P` mencari perintah dengan mengetikkan
sebagian namanya.

![Menu Berkas terbuka di bawah bilah menu, setiap perintah dengan tombolnya](shots/file-menu.svg)

## Daftar isi

Berkas dan direktori:

- [Panel](panels.md): berpindah-pindah, tampilan, pengurutan, menandai, panel informasi, kolom, filter, mencari
  berkas dan duplikat, berkas daftar
- [Operasi berkas](file-operations.md): menyalin dan memindahkan, mengganti nama, menghapus, mengurungkan,
  atribut, tautan, memecah dan menggabungkan, UU, checksum, konversi teks, membuka dengan aplikasi lain,
  mencetak
- [Arsip](archives.md): format, membuka, menguji, membuat arsip dan mengekstrak darinya
- [Membandingkan](compare.md): direktori, jendela Sinkronisasi, dua berkas
- [Pohon direktori](trees.md): pohon di samping panel, berganti direktori, jendela pohon
- [Tempat selain disk](drives.md): arsip, server, kontainer, volume, image disk, Tempat Sampah
- [Bekerja sebagai root](as-root.md): melakukan hal yang izinnya tidak Anda miliki, dan akses root
- [Koneksi](connections.md): pengelola koneksi, kata sandi, kunci host, penerusan port, koneksi tersimpan
- [Markah](bookmarks.md): daftarnya dan tombol-tombolnya

Melihat dan mengubah berkas:

- [Penampil](viewer.md): tombol-tombolnya, membuka berkas, halaman, PDF dan gambar, mencari, menyaring baris,
  pohon data, tabel
- [Penyunting](editor.md): tombol-tombolnya, membuka berkas, blok, cari dan ganti, pergi ke baris, margin,
  penyorotan sintaksis
- [Makro](macros.md): tombol yang direkam, dan makro penyunting

Bekerja dengan Navigator:

- [Baris perintah dan konsol](console.md): menjalankan perintah, jendela perintah, riwayat
- [Menjalankan Navigator](command-line.md): opsi perintah `nav`
- [Jendela](windows.md): berpindah antarjendela, dua tampilan dari satu teks, operasi di latar belakang, menyimpan
  desktop, daftar jendela, palet perintah
- [Kotak dialog](dialogs.md): tombol-tombolnya, dan memilih berkas
- [Salin dan tempel](clipboard.md): tombol-tombolnya, alat papan klip, dan apa yang dilakukan setiap terminal
  dengannya
- [Pengaturan](settings.md): setiap halaman Opsi > Pengaturan
- [Tombol dan warna](customizing.md): tombol pintas, warna sebuah tema
- [Menu pengguna dan asosiasi berkas](user-menu.md)
- [Plugin](plugins.md): mengaktifkan, menonaktifkan, memasang, dan menghapusnya, katalog, `nav plugin`

Alat:

- [Kalkulator](calculator.md): keempat wajahnya, ekspresi dan tombol
- [Utilitas](utilities.md): lingkungan, informasi sistem, kalender, tabel
  karakter, SmartPad, menu sistem
- [Permainan](game.md): tombol-tombolnya, Sepuluh Teratas, pengaturannya

- [Bantuan tentang bantuan](help.md): bantuan di tempat Anda berada, dan tombol-tombol jendela ini
