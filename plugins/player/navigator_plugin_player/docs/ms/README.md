# Pemain

Pemalam player memainkan muzik di latar belakang semasa anda bekerja: pilih lagu atau seluruh direktori dalam panel
dan mainkannya, dan tetingkap kecil memaparkan barisan. Ia menggunakan [mpv](https://mpv.io), yang mesti dipasang
(pakej `mpv`); tanpanya arahan dikelabukan dan menyatakan demikian.

## Memainkan

`Utiliti > Pemalam > Main barisan`, atau menu klik kanan (di bawah *Pemalam*) fail bunyi atau direktori:

| Arahan | Apa yang dilakukannya |
|---|---|
| *Main yang dipilih* | Memainkan fail yang dipilih (atau yang di bawah kursor) sekarang, menggantikan apa yang ada dalam barisan |
| *Tambah ke barisan* | Menambahkannya selepas apa yang ada dalam barisan; memainkannya jika tiada apa-apa yang sedang dimainkan |
| *Tunjukkan pemain* | Membuka tetingkap barisan |
| *Henti* | Menghentikan main balik dan mengosongkan barisan |

Direktori dimainkan sepenuhnya, dengan semua isinya. Senarai main (`.m3u`, `.pls`, `.cue`) dimainkan sebagaimana
senarai itu disusun.

## Tetingkap Pemain

Tetingkap memaparkan apa yang sedang dimainkan, sejauh mana ia telah berjalan, kelantangan, dan barisan (`▶`
menandakan trek yang sedang dimainkan). Menutupnya membiarkan muzik terus dimainkan; *Tunjukkan pemain* membukanya
semula. Kekuncinya:

| Kekunci | Fungsi |
|---|---|
| `Space` | Jeda, atau main semula |
| `Enter` | Mainkan trek di bawah kursor |
| `Ctrl+Right` / `Ctrl+Left` | Trek seterusnya / sebelumnya |
| `Right` / `Left` | Lompat ke hadapan / ke belakang (5 saat) |
| `Gray +` / `Gray -` | Kuatkan / perlahankan kelantangan |
| `Ins` | Tambah pilihan panel ke barisan |
| `Del` | Buang trek di bawah kursor daripada barisan |

Yang sama terdapat dalam menu *Pemain* tetingkap itu, dan boleh diikat semula dalam
`Pilihan > Konfigurasi > Kekunci pintas`.

## Apabila Navigator keluar

Muzik berhenti. Dengan `stop_on_exit` dimatikan ia terus dimainkan, dan Navigator yang seterusnya menyambung barisan
yang sama.

## Tetapan

Dalam `navigator.ini`, di bawah `[plugin_player]`:

| Tetapan | Apa yang dilakukannya |
|---|---|
| `enter_plays` | `Enter` pada fail bunyi memainkannya, menggantikan apa yang dinyatakan oleh `extensions.ini` (dimatikan pada mulanya) |
| `stop_on_exit` | Muzik berhenti apabila Navigator keluar (hidup pada mulanya) |
| `mpv_options` | Pilihan yang digunakan untuk memulakan mpv (`--no-video` pada mulanya: bunyi sahaja) |
| `seek_seconds` | Sejauh mana `Left` dan `Right` melompat (5) |
