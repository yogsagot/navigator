# Pemalam

Pemalam ialah kod yang ditulis oleh orang lain selain pengarang Navigator, yang dimuatkan oleh Navigator apabila ia
bermula. Pemalam boleh menambah arahan, item menu, tetingkap, tetapan, lajur panel, sambungan dan format arkib, atau
menolak sesuatu operasi (contohnya, pemalam boleh menghalang fail tertentu daripada dipadam). Pemalam bukan sebahagian
daripada DOS Navigator, yang tidak mempunyai sebarang pemalam.

**Pemalam berjalan dengan hak anda**: ia boleh membaca dan mengubah apa sahaja yang anda boleh. Pasang pemalam dari
katalog, yang pemalamnya telah dibaca oleh seseorang, atau daripada orang yang anda percayai.

Setiap perubahan pada pemalam berkuat kuasa apabila Navigator bermula lagi. Navigator tidak pernah memuatkan atau
menyahmuat pemalam semasa ia berjalan.

## Di mana pemalam menambah pada menu

Pemalam tidak memanjangkan menu Navigator. Permainan berada dalam `≡ > Permainan`, yang mengambil tempat *Permainan*
sebaik sahaja pemalam permainan dipasang, dengan permainan Navigator sendiri di tempat pertama. Apa yang ditambah oleh
pemalam pada menu lain berada dalam submenu *Pemalam* menu itu (`Utiliti > Pemalam`, `Cakera > Pemalam`), sebagaimana
apa yang ditambahnya pada menu klik kanan berada dalam submenu *Pemalam* menu tersebut. Setiap satu hanya muncul
apabila ada pemalam yang meletakkan sesuatu di dalamnya.

Ciri yang dahulunya sebahagian daripada Navigator sebelum menjadi salah satu
[pemalam Navigator sendiri](#pemalam-navigator-sendiri) kekal di tempat lamanya: *Fail > Projek*, *Fail >
Pengekodan > Penyulitan*, *Editor > Pilihan > Pratonton berpisah*, *Editor > Pelayan bahasa*, *Cakera > Saiz direktori*, dan entri *Utiliti > Pautan* serta *Utiliti > Shell jauh*.

## Pemalam Navigator sendiri

Pengarang Navigator juga menulis pemalam ini, tetapi ia bukan sebahagian daripada pakej Navigator: pasangnya dari
[katalog](#katalog) atau dengan `nav plugin install ID`. Setelah dipasang, manualnya disenaraikan di bawah *Pemalam*
di hujung kandungan Bantuan.

| Pemalam | Apa yang ditambahnya |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Pelayan FTP dan FTPS, perkongsian Windows dan Samba, Amazon S3 dan storan yang serasi, dan setiap remote yang ada pada rclone |
| `containers`, `k8s` | Bekas Docker dan Podman, peranti Android melalui adb, pod Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument dan lain-lain dipaparkan sebagai halaman oleh `F3` |
| `encryption` | *Fail > Pengekodan > Penyulitan*, dengan GnuPG atau age |
| `dirsizes` | *Cakera > Saiz direktori*: apa yang mengambil ruang di bawah sesuatu direktori |
| `preview` | *Editor > Pilihan > Pratonton berpisah*: Paparkan teks Markdown atau HTML dengan render di sebelahnya |
| `lsp` | *Editor > Pelayan bahasa*: Buka teks pada pelayan bahasa yang dinamakan oleh lsp.ini untuknya |
| `api` | *Utiliti > Pemalam > Klien API*: permintaan HTTP dihantar dan disimpan seperti Bruno menyimpannya, dengan persekitaran dan sejarah; import daripada Postman, OpenAPI dan cURL |
| `irc` | *Utiliti > Pemalam > Klien IRC*: IRC seperti mIRC menggunakannya, satu tab untuk setiap saluran dan sembang peribadi, dengan log dan pemindahan fail DCC |
| `projects` | *Fail > Projek*: pepohon sesuatu folder di sebelah editor, failnya dalam tab |
| `processes`, `services` | Senarai proses dan pemantau sistem; perkhidmatan sistem |
| `git`, `vcs` | Log, commit dan cabang git; huruf status untuk git, Mercurial, Subversion dan Jujutsu |

Katalog menyenaraikan selebihnya: sandaran, snapshot, peti besi, tag, foto, muzik, alat PDF, pemain muzik, kerja
cron, perkongsian web, pembantu dan permainan.

## Kotak Pemalam

`Pilihan > Tambahan` menyenaraikan setiap pemalam, dengan versi dan keadaannya:

| Keadaan | Maksudnya |
|---|---|
| Berjalan | Dimuatkan dan berfungsi |
| Mati | Dinyahdayakan; Navigator tidak memuatkannya |
| Gagal | Ia menimbulkan ralat semasa dimuatkan atau dimulakan, dan ditinggalkan. Baris di bawah senarai menyatakan sebabnya dahulu; [`Mengapa`](#apabila-pemalam-gagal) menunjukkan laporan penuh |
| Untuk Navigator lain | Ia ditulis untuk versi lain Navigator, atau antara muka pemalamnya, dan tidak dimuatkan |
| Hidup bila mula semula, Mati bila mula semula, Padam bila mula semula, *versi* bila mula semula | Perubahan yang menunggu Navigator bermula semula |

Baris di bawah senarai adalah tentang pemalam di bawah kursor: mengapa ia gagal atau ditinggalkan, jika begitu,
kemudian keterangannya, kategori dan tagnya, kemudian dari mana ia datang: dipasang oleh Navigator, dipasang dengan
pip, atau direktori dalam `plugins/` di sebelah `navigator.ini`.

| Butang | Apa yang dilakukannya |
|---|---|
| Dayakan, Nyahdayakan | Menghidupkan atau mematikan pemalam mulai permulaan seterusnya. Ia ditulis dalam `navigator.ini`, di bawah `[plugins]` |
| Padam | Membuang pemalam yang dipasang oleh Navigator, dan bertanya sama ada tetapannya, jadualnya dalam pangkalan data dan failnya turut dibuang. Pemalam yang dipasang dengan pip dibuang dengan pip; yang dalam `plugins/` dengan memadam direktorinya |
| Pasang | Memasang pemalam dari fail atau alamat (lihat di bawah) |
| Katalog | Membuka [katalog](#katalog) |
| Tetapan | Membuka halaman pemalam dalam `Pilihan > Tetapan`, bagi pemalam yang sedang berjalan dan mempunyainya |
| Mengapa | Bagi pemalam yang gagal atau ditinggalkan: [sebabnya](#apabila-pemalam-gagal), sepenuhnya |
| Mula semula | Memulakan Navigator semula, mengekalkan tetingkap di desktop, supaya perubahan berkuat kuasa. Ia bertanya tentang teks yang belum disimpan dan kerja di latar belakang sama seperti semasa keluar |
| Tutup | Menutup kotak. Apa yang telah dilakukan oleh butang dikekalkan |

## Apabila pemalam gagal

`Mengapa` membuka kotak dengan sebab pemalam itu gagal dan, di bawahnya, laporan yang ditulis Navigator dalam
`errors.log` (di sebelah pangkalan datanya) apabila pemalam menimbulkan ralat semasa diimport, didaftarkan atau
dimulakan: ralat itu dan baris kod asalnya, baris terakhir ialah ralat itu sendiri. `Salin` meletakkan sebab dan
laporan pada papan keratan, untuk dihantar kepada penyelenggara pemalam. Pemalam yang ditinggalkan sebelum mana-mana
kodnya berjalan (`plugin.toml`-nya tidak dapat dibaca, atau ia untuk Navigator lain) tidak mempunyai laporan: hanya
sebab itulah yang ada.

Sebab biasa:

| Sebab | Apa yang perlu dilakukan |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | Pemalam memerlukan pustaka yang tidak dipasang. Pasang semula dari katalog, yang memasang apa yang diperlukannya, atau pasang pustaka itu |
| `... is not an installed package` | Sesuatu entry point menamakan pakej yang tidak dapat ditemui Python: pemalam yang dibuang dengan pip tetapi tidak sepenuhnya. Pasang semula atau buangnya dengan pip |
| `... has the id` | Dua pemalam mempunyai id yang sama; yang ditemui dahulu dimuatkan dan yang satu lagi ditinggalkan |

## Katalog

`Katalog` membaca indeks pemalam, senarai pemalam yang telah dibaca oleh penyelenggara Navigator, dan memaparkannya
dalam grid sebesar yang dibenarkan skrin. Taip dalam `Cari` (atau taip terus dalam grid) untuk mengekalkan pemalam
yang mengandungi setiap perkataan yang ditaip dalam nama, keterangan atau tagnya. `Kategori` mengekalkan satu jenis:
fail dan pemacu, pemapar dan dokumen, pembangunan, sistem, multimedia, produktiviti, AI, permainan, atau semuanya.
Setiap baris menunjukkan:

| Lajur | Apa yang ditunjukkannya |
|---|---|
| Status | *Dipasang*, *Kemas kini* (keluaran yang lebih baharu daripada milik anda sudah ada), *Tidak tersedia* (tiada keluaran yang sesuai dengan Navigator, Python atau komputer ini), atau kosong: tidak dipasang |
| Pemalam, Nama | Id dan nama pemalam |
| Kategori | Jenis pemalam itu (pada skrin yang cukup lebar; jika tidak, ia ditunjukkan di bawah grid) |
| Terkini | Keluaran terbaharunya yang sesuai dengan Navigator, Python dan komputer ini |
| Dipasang | Versi yang anda ada, jika ada |
| Deskripsi | Apa yang dilakukannya (pada skrin yang cukup lebar; jika tidak, ia ditunjukkan di bawah grid) |

Pemalam yang dipasang dilukis dengan warna serlahan senarai, kemas kini dengan huruf tebal, dan yang tidak tersedia
dengan malap. Klik tajuk lajur untuk mengisih mengikutnya, dan sekali lagi untuk menterbalikkannya. Baris di atas grid
mengira pemalam yang disenaraikan, berapa yang dipasang dan berapa yang ada kemas kini. Di bawah grid ialah keterangan
pemalam di kursor, kategori dan tagnya, dan apa yang dipasang daripadanya.

Butang di sebelahnya menyatakan apa yang akan dilakukannya: `Pasang` memasang keluaran sesuai yang terbaharu, `Kemas
kini` menggantikan versi anda dengannya, dan ia tertulis `Dipasang` (dan tidak melakukan apa-apa) apabila anda sudah
ada yang terkini. Klik dua kali pada baris, atau `Enter` padanya, melakukan perkara yang sama. Katalog kekal terbuka,
barisnya bertukar menjadi *Dipasang*, supaya anda boleh beralih ke pemalam seterusnya. `Kemas kini semua`, di bahagian
atas, mengemas kini setiap pemalam yang ada kemas kini, satu demi satu di bawah bar kemajuan; `Batal` berhenti setelah
pemalam yang sedang dipasang selesai, dan pemalam yang gagal dinyatakan di akhir sementara yang lain terus dikemas
kini. Apa yang dipasang berjalan mulai permulaan Navigator seterusnya: menutup katalog kembali ke kotak Pemalam, tempat
`Mula semula` melakukannya.

Setiap pemalam dan setiap pustaka yang diperlukannya dimuat turun dan disemak berbanding checksum yang diberikan
indeks; fail yang berbeza ditolak. Indeks ditandatangani, dan Navigator menyemak tandatangannya apabila `gpg`
dipasang. Apabila baris di bahagian bawah katalog menyatakan bahawa indeks tidak disahkan, Navigator tidak dapat
menyemaknya, dan bergantung pada sambungan selamat dan checksum.

## Memasang dari fail

`Pasang` meminta wheel sesuatu pemalam (fail `.whl`), `.zip` pakejnya, atau alamat `https://` salah satu daripadanya.
Tiada sesiapa yang menyemak pemalam yang dipasang dengan cara ini, jadi Navigator bertanya sebelum memasangnya.

## Dari baris arahan

Arahan `nav plugin` melakukan perkara yang sama tanpa membuka Navigator:

```
nav plugin list                    setiap pemalam dan keadaannya
nav plugin search WORDS            pemalam katalog dengan perkataan itu (--category ID: satu jenis)
nav plugin install NAME            pemalam dari katalog (NAME==VERSION untuk satu keluaran)
nav plugin install FILE.whl        pemalam dari fail atau alamat https://, selepas bertanya
nav plugin update                  keluaran lebih baharu bagi apa yang dipasang oleh katalog
nav plugin disable NAME            dan enable
nav plugin remove NAME             --purge turut membuang tetapan, jadual dan failnya
nav plugin info NAME               apa yang dikatakan pemalam tentang dirinya, dan di mana ia berada
```

`nav --no-plugins` memulakan Navigator tanpa sebarang pemalam, yang membantu apabila pemalam menghalang Navigator
daripada berfungsi.

## Tempat pemalam disimpan

Navigator menyimpan pemalam yang dipasangnya dalam `~/.local/share/navigator/plugins/` (di bawah `$XDG_DATA_HOME`
apabila ia ditetapkan), dan fail milik pemalam dalam `~/.local/share/navigator/plugin-data/`. Navigator tidak
memuatkan pemalam dari direktori yang boleh diubah oleh pengguna lain. Halaman bantuan sesuatu pemalam disenaraikan
pada halaman kandungan bantuan ini, di bawah *Pemalam*.
