# Muzik

Pemalam music membaca tag lagu anda (MP3, FLAC, Ogg, Opus, M4A dan lain-lain), memaparkannya dalam panel, menamakan
semula lagu mengikutnya, dan menyuntingnya.

## Dalam panel

Kotak *Tetapan Lajur* (`Alt+K`) mempunyai, untuk paparan terperinci, *Artis*, *Album*, *Tajuk*, *Trek* (`3/12`) dan
*Tempoh* (`3:45`), semuanya dimatikan pada mulanya. `Alt+B` (susunan) mempunyai *mengikut album dan trek*: mengikut
artis album, album, cakera dan trek, seperti album dimainkan.

Lagu dibaca hanya semasa salah satu lajur ini dipaparkan, atau panel disusun mengikut album, jadi direktori yang
anda tidak menggunakannya tidak menanggung sebarang kos.

## Namakan semula mengikut tag

Pilih lagu dan pilih `Utiliti > Pemalam > Tag muzik > Namakan semula mengikut tag...` (juga dalam
`Fail > Alat namakan semula`). Ia membuka kotak namakan semula pukal (`Alt+A`) dengan tag setiap lagu sebagai medan
mask nama, bermula dengan `[F:track] - [F:title]`: `track01.mp3` menjadi `01 - Hells Bells.mp3`. Ubah mask mengikut
kehendak anda:

| Medan | Apa yang dimasukkannya |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Artis, artis album |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, tajuk lagu, genrenya |
| `[F:track]`, `[F:disc]` | Nombor trek, dua digit lebar (`03`); nombor cakera |
| `[F:year]` | Tahun |

`/` dalam tag (`AC/DC`) menjadi `_`, dan lagu tanpa sesuatu tag membiarkan medan itu kosong. Semua yang dilakukan
kotak itu tersedia: pratonton setiap nama baharu, semakan, dan `Ctrl+Z`.

## Sunting tag

`Utiliti > Pemalam > Tag muzik > Sunting tag...`, atau *Muzik: sunting tag...* dalam menu klik kanan sesuatu lagu
(di bawah *Pemalam*), memaparkan tajuk, artis, album, artis album, tahun, trek, cakera dan genre. Apabila beberapa
lagu dipilih, medan menunjukkan apa yang ada pada semuanya, dan kosong jika ia berbeza: hanya medan yang anda ubah
ditulis, ke setiap lagu yang dipilih. Mengosongkan medan yang ada pada semuanya akan membuang tag itu.

Lagu ditulis pada thread berasingan, dengan kotak kemajuan jika banyak. `Fail > Buat asal` (`Ctrl+Z`) mengembalikan
tag lama.

Pemalam ini memerlukan pakej Python `mutagen`; tanpanya arahan dikelabukan dan menyatakan demikian.
