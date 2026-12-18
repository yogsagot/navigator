# Musik

Plugin music membaca tag lagu-lagu Anda -- MP3, FLAC, Ogg, Opus, M4A dan lainnya --, menampilkannya di panel, mengganti
nama lagu menurut tag tersebut, dan menyuntingnya.

## Di panel

`Opsi > Kolom` (dalam tampilan rinci) memiliki *Artis*, *Album*, *Judul*, *Trak* (`3/12`) dan *Durasi* (`3:45`),
semuanya mati pada awalnya. `Alt+B` (urutan) memiliki *menurut album dan trek*: menurut artis album, album, cakram dan
trek, seperti urutan album diputar.

Lagu hanya dibaca selama salah satu kolom ini ditampilkan, atau panel diurutkan menurut album, sehingga direktori
tempat Anda tidak memakainya tidak menimbulkan biaya apa pun.

## Ganti nama menurut tag

Pilih lagu dan pilih `Utilitas > Plugin > Penyunting tag musik > Ganti nama menurut tag...` (juga di
`Berkas > Alat ganti nama`). Ini membuka kotak ganti nama massal (`Alt+A`) dengan tag setiap lagu sebagai bidang
mask nama, diawali dengan `[F:track] - [F:title]`: `track01.mp3` menjadi `01 - Hells Bells.mp3`. Ubah mask sesuka
Anda:

| Bidang | Apa yang dimasukkannya |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artis, artis album |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, judul lagu, genrenya |
| `[F:track]`, `[F:disc]` | Nomor trek, selebar dua digit (`03`); nomor cakram |
| `[F:year]` | Tahun |

Tanda `/` dalam tag (`AC/DC`) menjadi `_`, dan lagu tanpa suatu tag membiarkan bidang itu kosong. Semua yang dilakukan
kotak itu tersedia: pratinjau setiap nama baru, pemeriksaan, dan `Ctrl+Z`.

## Edit tag

`Utilitas > Plugin > Penyunting tag musik > Edit tag...`, atau *Musik: edit tag...* di menu klik kanan sebuah lagu (di bawah
*Plugin*), menampilkan judul, artis, album, artis album, tahun, trek, cakram dan genre. Bila beberapa lagu dipilih,
sebuah bidang menampilkan apa yang dimiliki semuanya, dan kosong bila berbeda: hanya bidang yang Anda ubah yang
ditulis, ke setiap lagu yang dipilih. Mengosongkan bidang yang dimiliki semuanya menghapus tag tersebut.

Lagu ditulis di thread terpisah, dengan kotak kemajuan bila jumlahnya banyak. `Berkas > Urungkan` (`Ctrl+Z`)
mengembalikan tag yang lama.

Plugin ini memerlukan paket Python `mutagen`; tanpanya perintah-perintahnya berwarna abu-abu dan menyebutkan hal itu.
