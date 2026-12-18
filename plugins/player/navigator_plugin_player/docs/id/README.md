# Pemutar

Plugin player memutar musik di latar belakang selagi Anda bekerja: pilih lagu atau seluruh direktori di panel lalu
putar, dan sebuah jendela kecil menampilkan antreannya. Plugin ini memakai [mpv](https://mpv.io), yang harus
terpasang (paket `mpv`); tanpanya perintah-perintahnya berwarna abu-abu dan menyebutkan hal itu.

## Memutar

`Utilitas > Plugin > Antrean audio`, atau menu klik kanan (di bawah *Plugin*) sebuah berkas suara atau direktori:

| Perintah | Fungsinya |
|---|---|
| *Putar yang dipilih* | Memutar berkas yang dipilih (atau yang di bawah kursor) sekarang juga, menggantikan isi antrean |
| *Tambah ke antrean* | Menambahkannya setelah isi antrean; memutarnya bila tidak ada yang sedang diputar |
| *Tampilkan pemutar* | Membuka jendela antrean |
| *Hentikan* | Menghentikan pemutaran dan mengosongkan antrean |

Direktori diputar seluruhnya, dengan semua isinya. Daftar putar (`.m3u`, `.pls`, `.cue`) diputar sebagai daftar
sebagaimana adanya.

## Jendela pemutar

Jendela ini menampilkan apa yang sedang diputar, sampai mana, volume, dan antrean (`▶` menandai trek yang sedang
diputar). Menutupnya tidak menghentikan musik; *Tampilkan pemutar* membukanya lagi. Tombol-tombolnya:

| Tombol | Fungsinya |
|---|---|
| `Space` | Jeda, atau putar lagi |
| `Enter` | Memutar trek di bawah kursor |
| `Ctrl+Right` / `Ctrl+Left` | Trek berikutnya / sebelumnya |
| `Right` / `Left` | Maju / mundur (5 detik) |
| `Gray +` / `Gray -` | Volume naik / turun |
| `Ins` | Menambahkan pilihan panel ke antrean |
| `Del` | Menghapus trek di bawah kursor dari antrean |

Semuanya juga ada di menu *Pemutar* pada jendela itu, dan tombolnya dapat diubah di
`Opsi > Konfigurasi > Tombol pintas`.

## Saat Navigator keluar

Musik berhenti. Bila `stop_on_exit` mati, musik terus diputar, dan Navigator berikutnya melanjutkan antrean yang sama.

## Pengaturan

Di `navigator.ini`, di bawah `[plugin_player]`:

| Pengaturan | Fungsinya |
|---|---|
| `enter_plays` | `Enter` pada berkas suara memutarnya, menggantikan apa yang ditentukan `extensions.ini` (mati pada awalnya) |
| `stop_on_exit` | Musik berhenti saat Navigator keluar (hidup pada awalnya) |
| `mpv_options` | Opsi untuk menjalankan mpv (`--no-video` pada awalnya: hanya suara) |
| `seek_seconds` | Seberapa jauh `Left` dan `Right` melompat (5) |
