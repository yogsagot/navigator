# Memulakan Navigator

Arahannya ialah `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` dan `RIGHT` ialah direktori yang dibuka oleh kedua-dua panel. Dengan satu, kedua-dua panel dibuka di situ; tanpa
apa-apa, kedua-duanya dibuka pada direktori semasa. Mana-mana satu boleh berupa alamat tempat selain cakera, seperti `sftp://user@host/dir` atau `trash:///`, atau alamat yang ditambah oleh [pemalam](plugins.md), seperti `ftp://host/`;
lihat
[Tempat selain cakera](drives.md).

Pilihan yang diberikan pada baris arahan hanya berlaku untuk sesi itu. Ia mengatasi
[tetapan](settings.md) dan tidak pernah ditulis semula ke dalamnya.

## Fail dan tempat

| Pilihan | Fungsi |
|---|---|
| `-e FILE`, `--edit FILE` | Membuka fail dalam [editor](editor.md) pada permulaan. Berikan lebih daripada sekali untuk lebih banyak fail. Nama yang belum wujud dicipta apabila anda menyimpan |
| `--config PATH` | Membaca dan menyimpan tetapan dalam fail lain selain `~/.config/navigator/navigator.ini` |
| `--database PATH` | Menyimpan sejarah dan tanda buku dalam fail lain selain `~/.local/state/navigator/navigator.db` |
| `--version` | Mencetak versi dan salinan Navigator yang dipasang, lalu keluar |

Fail yang terletak di sebelah `navigator.ini` -- [menu pengguna dan perkaitan fail](user-menu.md), kekunci
pintas, palet -- tidak berpindah bersama `--config`: ia kekal dalam `~/.config/navigator`.

## Warna dan aksara

| Pilihan | Fungsi |
|---|---|
| `--theme NAME` | Menggunakan skema warna lain |
| `--list-themes` | Mencetak nama skema warna, lalu keluar |
| `--palette dos` | Memaparkan setiap warna seperti yang dipaparkan kad VGA DOS Navigator, walau apa pun skema warna terminal sendiri |
| `--palette terminal` | Menyerahkan enam belas warna kepada skema warna terminal sendiri |
| `--reprogram-palette` | Menetapkan enam belas warna terminal kepada warna DOS semasa Navigator berjalan, bagi terminal yang tidak boleh diberi warna dengan cara lain |
| `--colors DEPTH` | Bilangan warna yang dipaparkan terminal: `mono`, `8`, `16`, `256` atau `truecolor`. `auto` mengikut `$COLORTERM` dan `$TERM` |
| `--glyphs SET` | Aksara yang dilukis fon terminal: `ascii` melukis bingkai dengan `+` dan `-`, `unicode` melukis kotak, `nerd` menambah ikon di sebelah setiap nama fail untuk Nerd Font. `auto` meneka |
| `--marks LOOK` | Rupa kotak semak dan butang radio: `dos` ialah `[X]` dan `(•)`, `brackets` ialah `[✓]` dan `(●)`, `boxes` tanpa kurungan |
| `--charset NAME` | Set aksara terminal yang bukan UTF-8, seperti `koi8-r`, `cp866` atau `iso8859-2`. Tanpanya set aksara locale digunakan |
| `--graphics HOW` | Cara pemapar melukis gambar: `kitty`, `sixel`, atau `none` untuk memaparkan baitnya. Tanpanya terminal ditanya |
| `--no-dim-modal` | Membiarkan apa yang berada di belakang kotak dialog pada warna penuh, bukannya pudar; `--dim-modal` menghidupkannya semula |

[Kekunci dan warna](customizing.md#warna) mempunyai lebih lanjut tentang tema.

## Bahasa dan arah

| Pilihan | Fungsi |
|---|---|
| `--language CODE` | Bahasa kapsyen dan mesej, seperti `lv`, `ru`, `ja` atau `en`. Tanpanya *Bahasa* dalam tetapan digunakan, jika tidak `$LANG` |
| `--direction auto` | Mencerminkan skrin apabila bahasa ditulis dari kanan ke kiri, seperti Ibrani atau Arab. Tanpa pilihan ini *Arah teks* dalam tetapan digunakan, yang bermula dengan nilai ini |
| `--direction rtl` | Mencerminkan skrin walau apa pun bahasanya, supaya ia dibaca dari kanan ke kiri |
| `--direction ltr` | Tidak pernah mencerminkan skrin |
| `--bidi app` | Navigator menyusun teks kanan-ke-kiri sendiri sebelum menghantarnya. Tanpa pilihan ini terminal dikenali dan cara yang betul dipilih |
| `--bidi words` | Setiap perkataan kanan-ke-kiri dihantar terbalik, bagi terminal seperti kitty yang memutarkannya semula |

Pilihan yang sama terdapat pada halaman [Antara muka](settings.md#antara-muka) dalam tetapan.

## Apabila sesuatu tidak kena

| Pilihan | Fungsi |
|---|---|
| `--on-error dialog` | Ralat yang tidak dijangka memaparkan kotak dengan butirannya, dan anda boleh meneruskan |
| `--on-error crash` | Ralat yang tidak dijangka keluar daripada Navigator dan mencetak butirannya |

Dalam kedua-dua kes ralat ditambah ke `errors.log`, di sebelah pangkalan data: dalam `~/.local/state/navigator`, atau dalam
direktori yang dinamakan oleh `--database`. Halaman [Sistem](settings.md#sistem) dalam tetapan mempunyai pilihan yang sama.

## Di dalam Navigator

Menaip `nav` pada baris arahan Navigator sendiri tidak memulakan salinan kedua: ia menyatakan bahawa Navigator sudah
berjalan dan `Ctrl+O` kembali kepadanya.
