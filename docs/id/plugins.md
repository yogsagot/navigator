# Plugin

Plugin adalah kode yang ditulis oleh orang lain selain para penulis Navigator, yang dimuat Navigator saat dimulai.
Plugin dapat menambahkan perintah, item menu, jendela, pengaturan, kolom panel, koneksi, dan format arsip, atau menolak
sebuah operasi (misalnya, plugin dapat mencegah berkas tertentu dihapus). Plugin bukan bagian dari DOS Navigator, yang
tidak memilikinya sama sekali.

**Plugin berjalan dengan hak Anda**: ia dapat membaca dan mengubah apa pun yang dapat Anda baca dan ubah. Pasang
plugin dari katalog, yang plugin-pluginnya telah dibaca seseorang, atau dari orang yang Anda percayai.

Setiap perubahan pada plugin berlaku saat Navigator dimulai berikutnya. Navigator tidak pernah memuat atau melepas
plugin selama berjalan.

## Di mana plugin menambah menu

Plugin tidak memperpanjang menu Navigator. Permainan ada di `≡ > Permainan`, yang menggantikan *Permainan* begitu
sebuah plugin permainan terpasang, dengan permainan milik Navigator sendiri di urutan pertama. Apa yang ditambahkan
plugin ke menu lain ada di submenu *Plugin* menu itu (`Utilitas > Plugin`, `Disk > Plugin`), sebagaimana yang
ditambahkannya ke menu klik kanan ada di submenu *Plugin* menu tersebut. Masing-masing hanya muncul bila ada plugin
yang menaruh sesuatu di dalamnya.

Fitur yang dulu menjadi bagian Navigator sebelum menjadi salah satu
[plugin milik Navigator sendiri](#plugin-milik-navigator-sendiri) tetap di tempat lamanya: *Berkas > Proyek*,
*Berkas > Enkode > Enkripsi*, *Editor > Opsi > Pratinjau terpisah*, *Editor > Server bahasa*, *Disk > Ukuran direktori*, serta entri-entri *Utilitas > Tautan* dan *Utilitas > Shell
jarak jauh*.

## Plugin milik Navigator sendiri

Para penulis Navigator juga menulis plugin-plugin ini, tetapi plugin tersebut bukan bagian dari paket Navigator:
pasang dari [katalog](#katalog) atau dengan `nav plugin install ID`. Setelah terpasang, manualnya tercantum di bawah
*Plugin* di akhir daftar isi Bantuan.

| Plugin | Yang ditambahkannya |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Server FTP dan FTPS, berbagi Windows dan Samba, Amazon S3 dan penyimpanan yang kompatibel, serta setiap remote yang dimiliki rclone |
| `containers`, `k8s` | Kontainer Docker dan Podman, perangkat Android melalui adb, pod Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument, dan lainnya ditampilkan sebagai halaman oleh `F3` |
| `encryption` | *Berkas > Enkode > Enkripsi*, dengan GnuPG atau age |
| `dirsizes` | *Disk > Ukuran direktori*: apa yang memakan ruang di bawah sebuah direktori |
| `preview` | *Editor > Opsi > Pratinjau terpisah*: Tampilkan teks Markdown atau HTML dengan render di sampingnya |
| `lsp` | *Editor > Server bahasa*: Buka teks di server bahasa yang disebut lsp.ini untuknya |
| `api` | *Utilitas > Plugin > Klien API*: permintaan HTTP dikirim dan disimpan seperti Bruno menyimpannya, dengan lingkungan dan riwayat; impor dari Postman, OpenAPI, dan cURL |
| `irc` | *Utilitas > Plugin > Klien IRC*: IRC seperti mIRC memakainya, satu tab untuk setiap kanal dan obrolan pribadi, dengan log dan transfer berkas DCC |
| `projects` | *Berkas > Proyek*: pohon sebuah folder di samping editor, berkas-berkasnya dalam tab |
| `processes`, `services` | Daftar proses dan monitor sistem; layanan-layanan sistem |
| `git`, `vcs` | Log, commit, dan branch git; huruf status untuk git, Mercurial, Subversion, dan Jujutsu |

Katalog mencantumkan sisanya: cadangan, snapshot, brankas, tag, foto, musik, alat PDF, pemutar musik, tugas cron,
berbagi lewat web, asisten, dan permainan.

## Kotak Plugin

`Opsi > Kelola plugin` mencantumkan setiap plugin, beserta versi dan statusnya:

| Status | Artinya |
|---|---|
| Berjalan | Dimuat dan bekerja |
| Mati | Dinonaktifkan; Navigator tidak memuatnya |
| Gagal | Plugin memunculkan kesalahan saat dimuat atau dimulai, dan ditinggalkan. Baris-baris di bawah daftar menyebutkan alasannya lebih dulu; [`Mengapa`](#bila-plugin-gagal) menampilkan laporan lengkapnya |
| Untuk Navigator lain | Plugin ditulis untuk versi lain Navigator, atau antarmuka pluginnya, dan tidak dimuat |
| Aktif setelah restart, Mati setelah restart, Dihapus setelah restart, *versi* setelah restart | Perubahan yang menunggu Navigator dimulai lagi |

Baris-baris di bawah daftar adalah tentang plugin di bawah kursor: mengapa plugin itu gagal atau ditinggalkan, jika
demikian, lalu deskripsinya, kategori dan tagnya, lalu asalnya: dipasang oleh Navigator, dipasang dengan pip, atau
direktori di `plugins/` di samping `navigator.ini`.

| Tombol | Fungsinya |
|---|---|
| Aktifkan, Nonaktifkan | Menyalakan atau mematikan plugin mulai dari start berikutnya. Ini ditulis di `navigator.ini`, di bawah `[plugins]` |
| Hapus | Menghapus plugin yang dipasang Navigator, dan menanyakan apakah pengaturannya, tabelnya di basis data, dan berkas-berkasnya juga dihapus. Plugin yang dipasang dengan pip dihapus dengan pip; plugin di `plugins/` dengan menghapus direktorinya |
| Pasang | Memasang plugin dari berkas atau alamat (lihat di bawah) |
| Katalog | Membuka [katalog](#katalog) |
| Pengaturan | Membuka halaman plugin di `Opsi > Pengaturan`, untuk plugin yang berjalan dan memilikinya |
| Mengapa | Untuk plugin yang gagal atau ditinggalkan: [alasannya](#bila-plugin-gagal), selengkapnya |
| Mulai ulang | Memulai Navigator lagi, mempertahankan jendela-jendela di desktop, agar perubahan berlaku. Ia menanyakan teks yang belum disimpan dan pekerjaan di latar belakang seperti saat keluar |
| Tutup | Menutup kotak. Apa yang telah dilakukan tombol-tombol tetap disimpan |

## Bila plugin gagal

`Mengapa` membuka kotak berisi alasan plugin gagal dan, di bawahnya, laporan yang ditulis Navigator di `errors.log`
(di samping basis datanya) ketika plugin memunculkan kesalahan saat diimpor, didaftarkan, atau dimulai: kesalahannya
dan baris-baris kode asalnya, dengan baris terakhir berupa kesalahan itu sendiri. `Salin` menaruh alasan dan laporan
di papan klip, untuk dikirim kepada pemelihara plugin. Plugin yang ditinggalkan sebelum kodenya sempat berjalan
(`plugin.toml`-nya tidak dapat dibaca, atau ia untuk Navigator lain) tidak memiliki laporan: hanya alasannya saja.

Alasan yang umum:

| Alasan | Yang perlu dilakukan |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Plugin membutuhkan pustaka yang tidak terpasang. Pasang ulang dari katalog, yang memasang apa yang dibutuhkannya, atau pasang pustaka itu |
| `... is not an installed package` | Sebuah entry point menyebut paket yang tidak dapat ditemukan Python: plugin yang dihapus dengan pip tetapi tidak tuntas. Pasang ulang atau hapus dengan pip |
| `... has the id` | Dua plugin memiliki id yang sama; yang pertama ditemukan dimuat dan yang lain ditinggalkan |

## Katalog

`Katalog` membaca indeks plugin, daftar plugin yang telah dibaca para pemelihara Navigator, dan menampilkannya dalam
kisi sebesar yang dimungkinkan layar. Ketik di `Cari` (atau langsung ketik di kisi) untuk menyisakan plugin yang
memuat setiap kata yang diketik di nama, deskripsi, atau tagnya. `Kategori` menyisakan satu jenis: berkas dan drive,
penampil dan dokumen, pengembangan, sistem, multimedia, produktivitas, AI, permainan, atau semuanya. Setiap baris
menampilkan:

| Kolom | Yang ditampilkan |
|---|---|
| Status | *Terpasang*, *Pembaruan* (rilis yang lebih baru dari milik Anda sudah ada), *Tidak tersedia* (tidak ada rilis yang cocok untuk Navigator, Python, atau komputer ini), atau kosong: belum terpasang |
| Plugin, Nama | Id dan nama plugin |
| Kategori | Jenis plugin (pada layar yang cukup lebar; jika tidak, ditampilkan di bawah kisi) |
| Terbaru | Rilis terbarunya yang cocok untuk Navigator, Python, dan komputer ini |
| Terpasang | Versi yang Anda miliki, jika ada |
| Deskripsi | Apa yang dilakukannya (pada layar yang cukup lebar; jika tidak, ditampilkan di bawah kisi) |

Plugin yang terpasang digambar dengan warna sorotan daftar, pembaruan dengan huruf tebal, dan yang tidak tersedia
dengan redup. Klik judul kolom untuk mengurutkan menurut kolom itu, dan klik lagi untuk membalik urutan. Baris di atas
kisi menghitung plugin yang tercantum, berapa yang terpasang, dan berapa yang punya pembaruan. Di bawah kisi ada
deskripsi plugin di kursor, kategori dan tagnya, dan apa yang terpasang darinya.

Tombol di sampingnya mengatakan apa yang akan dilakukannya: `Pasang` memasang rilis terbaru yang cocok, `Perbarui`
mengganti versi Anda dengan rilis itu, dan tombol bertuliskan `Terpasang` (dan tidak melakukan apa-apa) bila Anda
sudah memiliki yang terbaru. Klik ganda pada sebuah baris, atau `Enter` di atasnya, melakukan hal yang sama. Katalog
tetap terbuka, barisnya berubah menjadi *Terpasang*, sehingga Anda dapat lanjut ke plugin berikutnya. `Perbarui
semua`, di bagian atas, memperbarui setiap plugin yang punya pembaruan, satu demi satu di bawah bilah kemajuan;
`Batal` berhenti setelah plugin yang sedang dipasang selesai, dan plugin yang gagal disebutkan di akhir sementara
sisanya tetap diperbarui. Apa yang dipasang berjalan sejak Navigator dimulai berikutnya: menutup katalog kembali ke
kotak Plugin, tempat `Mulai ulang` melakukannya.

Setiap plugin dan setiap pustaka yang dibutuhkannya diunduh dan diperiksa terhadap checksum yang diberikan indeks;
berkas yang berbeda ditolak. Indeks ditandatangani, dan Navigator memeriksa tanda tangannya bila `gpg` terpasang. Bila
baris di bagian bawah katalog mengatakan bahwa indeks tidak terverifikasi, Navigator tidak dapat memeriksanya, dan
mengandalkan koneksi yang aman serta checksum.

## Memasang dari berkas

`Pasang` meminta wheel sebuah plugin (berkas `.whl`), `.zip` dari paketnya, atau alamat `https://` dari salah satunya.
Tidak ada yang meninjau plugin yang dipasang dengan cara ini, jadi Navigator bertanya dulu sebelum memasangnya.

## Dari baris perintah

Perintah `nav plugin` melakukan hal yang sama tanpa membuka Navigator:

```
nav plugin list                    setiap plugin dan statusnya
nav plugin search WORDS            plugin katalog yang memuat kata-kata itu (--category ID: satu jenis)
nav plugin install NAME            plugin dari katalog (NAME==VERSION untuk satu rilis)
nav plugin install FILE.whl        plugin dari berkas atau alamat https://, setelah bertanya
nav plugin update                  rilis yang lebih baru dari apa yang dipasang katalog
nav plugin disable NAME            dan enable
nav plugin remove NAME             --purge juga menghapus pengaturan, tabel, dan berkasnya
nav plugin info NAME               apa yang dikatakan plugin tentang dirinya, dan di mana ia berada
```

`nav --no-plugins` memulai Navigator tanpa plugin apa pun, yang membantu ketika sebuah plugin membuat Navigator tidak
dapat bekerja.

## Tempat plugin disimpan

Navigator menyimpan plugin yang dipasangnya di `~/.local/share/navigator/plugins/` (di bawah `$XDG_DATA_HOME` bila itu
diatur), dan berkas-berkas milik plugin di `~/.local/share/navigator/plugin-data/`. Navigator tidak memuat plugin dari
direktori yang dapat diubah pengguna lain. Halaman bantuan sebuah plugin tercantum di halaman daftar isi bantuan ini,
di bawah *Plugin*.
