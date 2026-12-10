# Menjalankan Navigator

Perintahnya adalah `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` dan `RIGHT` adalah direktori tempat kedua panel dibuka. Dengan satu direktori, kedua panel dibuka di sana;
tanpa direktori, keduanya dibuka di direktori saat ini. Masing-masing dapat berupa alamat tempat selain disk,
misalnya `sftp://user@host/dir` atau `trash:///`, atau alamat yang ditambahkan [plugin](plugins.md), misalnya `ftp://host/`;
lihat
[Tempat selain disk](drives.md).

Opsi yang diberikan di baris perintah hanya berlaku untuk sesi itu. Opsi itu mengalahkan
[pengaturan](settings.md) dan tidak pernah ditulis kembali ke sana.

## Berkas dan tempat

| Opsi | Fungsinya |
|---|---|
| `-e FILE`, `--edit FILE` | Membuka berkas di [penyunting](editor.md) saat mulai. Berikan lebih dari sekali untuk beberapa berkas. Nama yang belum ada akan dibuat saat Anda menyimpan |
| `--config PATH` | Membaca dan menyimpan pengaturan di berkas lain selain `~/.config/navigator/navigator.ini` |
| `--database PATH` | Menyimpan riwayat dan markah di berkas lain selain `~/.local/state/navigator/navigator.db` |
| `--version` | Mencetak versi dan salinan Navigator mana yang terpasang, lalu keluar |

Berkas-berkas yang berada di samping `navigator.ini` -- [menu pengguna dan asosiasi berkas](user-menu.md),
tombol pintas, palet -- tidak ikut pindah dengan `--config`: semuanya tetap di `~/.config/navigator`.

## Warna dan karakter

| Opsi | Fungsinya |
|---|---|
| `--theme NAME` | Memakai skema warna lain |
| `--list-themes` | Mencetak nama-nama skema warna, lalu keluar |
| `--palette dos` | Menampilkan setiap warna seperti kartu VGA DOS Navigator menampilkannya, apa pun skema warna terminal itu sendiri |
| `--palette terminal` | Menyerahkan keenam belas warna kepada skema warna terminal itu sendiri |
| `--reprogram-palette` | Mengatur keenam belas warna terminal menjadi warna DOS selama Navigator berjalan, untuk terminal yang tidak dapat diberi warna dengan cara lain |
| `--colors DEPTH` | Berapa banyak warna yang ditampilkan terminal: `mono`, `8`, `16`, `256`, atau `truecolor`. `auto` mengikuti `$COLORTERM` dan `$TERM` |
| `--glyphs SET` | Karakter apa yang digambar fon terminal: `ascii` menggambar bingkai dengan `+` dan `-`, `unicode` menggambar kotak, `nerd` menambahkan ikon di samping setiap nama berkas untuk Nerd Font. `auto` menebak |
| `--marks LOOK` | Tampilan kotak centang dan tombol radio: `dos` berupa `[X]` dan `(•)`, `brackets` berupa `[✓]` dan `(●)`, `boxes` tanpa kurung |
| `--charset NAME` | Set karakter terminal yang bukan UTF-8, misalnya `koi8-r`, `cp866`, atau `iso8859-2`. Tanpa opsi ini, set karakter lokal yang dipakai |
| `--graphics HOW` | Cara penampil menggambar gambar: `kitty`, `sixel`, atau `none` untuk menampilkan byte-nya. Tanpa opsi ini, terminal ditanya |
| `--no-dim-modal` | Membiarkan apa yang ada di belakang kotak dialog tetap berwarna penuh, alih-alih pudar; `--dim-modal` menyalakannya kembali |

[Tombol dan warna](customizing.md#warna) memuat lebih banyak tentang tema.

## Bahasa dan arah

| Opsi | Fungsinya |
|---|---|
| `--language CODE` | Bahasa keterangan dan pesan, misalnya `lv`, `ru`, `ja`, atau `en`. Tanpa opsi ini, *Bahasa* dari pengaturan yang dipakai, atau `$LANG` |
| `--direction auto` | Mencerminkan layar bila bahasanya ditulis dari kanan ke kiri, seperti Ibrani atau Arab. Tanpa opsi ini, *Arah teks* dari pengaturan yang dipakai, yang nilai awalnya adalah ini |
| `--direction rtl` | Mencerminkan layar apa pun bahasanya, sehingga dibaca dari kanan ke kiri |
| `--direction ltr` | Tidak pernah mencerminkan layar |
| `--bidi app` | Navigator menata sendiri teks kanan-ke-kiri sebelum mengirimkannya. Tanpa opsi ini, terminal dikenali dan cara yang tepat dipilih |
| `--bidi words` | Setiap kata kanan-ke-kiri dikirim terbalik, untuk terminal seperti kitty yang membaliknya lagi |

Pilihan yang sama ada di halaman [Antarmuka](settings.md#antarmuka) pada pengaturan.

## Bila terjadi kesalahan

| Opsi | Fungsinya |
|---|---|
| `--on-error dialog` | Kesalahan tak terduga menampilkan kotak berisi rinciannya, dan Anda dapat melanjutkan |
| `--on-error crash` | Kesalahan tak terduga menghentikan Navigator dan mencetak rinciannya |

Dalam kedua cara, kesalahan itu ditambahkan ke `errors.log`, di samping basis data: di
`~/.local/state/navigator`, atau di direktori yang disebut `--database`. Halaman [Sistem](settings.md#sistem) pada
pengaturan memuat pilihan yang sama.

## Di dalam Navigator

Mengetik `nav` di baris perintah Navigator sendiri tidak menjalankan salinan kedua: Navigator memberi tahu bahwa
ia sudah berjalan dan bahwa `Ctrl+O` kembali kepadanya.
