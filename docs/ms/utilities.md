# Utiliti

## Senarai proses

*Utiliti > Senarai proses* memaparkan proses yang sedang berjalan.

![Tetingkap Senarai proses: lapan proses dengan pengguna, keadaan, bahagian CPU, memori dan arahannya](shots/process-list.svg)

| Kekunci | Fungsi |
|---|---|
| Menaip, `F4` | Tapis senarai kepada proses yang arahan, nama, pengguna atau nombornya mengandungi teks; `Esc` mengosongkannya |
| `Ctrl+T` | Paparkan proses sebagai pepohon induk dan anak |
| `Ctrl+H` | Paparkan hanya proses anda sendiri |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Isih mengikut nombor, pengguna, keadaan, beban CPU, memori, arahan |
| `Left`, `Right` | Tatal arahan yang panjang |
| `F3` | Paparkan butiran proses |
| `F7` | Hantar isyarat yang anda pilih |
| `F8`, `Del` | Tamatkan proses, selepas bertanya |
| `Ctrl+R` | Baca semula senarai |

Klik pada tajuk lajur mengisih mengikutnya. Apabila isyarat ditolak kerana tiada kebenaran, anda ditawarkan untuk menghantarnya
sebagai root.

## Perkhidmatan

*Utiliti > Perkhidmatan* menyenaraikan perkhidmatan sistem dan mengawalnya, melalui systemd, OpenRC, runit atau SysVinit.

![Tetingkap Perkhidmatan: tujuh unit dengan keadaannya dan sama ada ia bermula semasa boot](shots/services.svg)

| Kekunci | Fungsi |
|---|---|
| `Enter` | Paparkan butiran perkhidmatan |
| `F3` | Paparkan lognya, dan ikutinya |
| `F4` | Sunting konfigurasinya |
| `F5`, `F6`, `F7` | Mulakan, mulakan semula, muat semula |
| `F8`, `Del` | Hentikan, selepas bertanya |
| `Ctrl+E`, `Ctrl+D` | Dayakan dan nyahdayakan permulaan semasa boot |
| `Ctrl+U` | Paparkan perkhidmatan anda sendiri |
| `Ctrl+A` | Paparkan unit semua jenis |
| `Ctrl+S` | Tapis senarai |
| `Ctrl+R` | Baca semula senarai |

Mengubah perkhidmatan sistem biasanya memerlukan root, yang akan ditawarkan kepada anda.

## Pemantau sistem

*Utiliti > Pemantau sistem* memaparkan beban pada setiap pemproses, memori dan swap yang digunakan, serta suhu
dan kelajuan kipas yang dilaporkan oleh mesin.

![Tetingkap Pemantau sistem: satu bar bagi setiap pemproses, memori dan swap, dan dua suhu](shots/system-monitor.svg)

## Sunting persekitaran

*Utiliti > Sunting persekitaran* memaparkan pembolehubah persekitaran yang diberikan kepada program yang dimulakan daripada Navigator, dan
membolehkan anda mengubahnya.

![Editor Pembolehubah Persekitaran: pembolehubah dalam senarai dan nilai pembolehubah di bawah kursor](shots/environment.svg)

- *Pembolehubah* menyenaraikan nama. Nilai yang di bawah kursor berada pada baris *Nilai*, tempat anda boleh menyuntingnya.
- *Namakan semula* memberi pembolehubah itu nama lain.
- *Tambah* menambah pembolehubah baharu.
- *Padam* mengeluarkan pembolehubah di bawah kursor.
- *OK* mengekalkan perubahan; *Batal* membuang semuanya.

Perubahan itu sampai kepada program yang dimulakan Navigator mulai saat itu: pemapar dan editor luaran, arahan
menu pengguna, dan shell dalam konsol. Ia kekal sehingga anda keluar daripada Navigator.

## Maklumat sistem

*Utiliti > Maklumat Sistem* memaparkan apa itu mesin ini: *Papan induk* dan pemproses, *Pemacu cakera*,
*Memori*, dan di bawah *Lain* sistem, kernelnya, nama hos dan sudah berapa lama ia hidup.

![Kotak Maklumat Sistem: papan induk, cakera, memori dan sistem](shots/system-information.svg)

## Kalendar

*Utiliti > Kalendar* memaparkan satu bulan, dengan hari ini ditandakan. Di bawah minggu, hari di bawah kursor ditulis
penuh dalam format tarikh tetapan [Negara](settings.md#negara).

![Tetingkap Kalendar yang memaparkan Januari 2026](shots/calendar.svg)

| Kekunci | Fungsi |
|---|---|
| Anak panah | Bergerak dari hari ke hari |
| `PgUp`, `PgDn` | Bulan sebelumnya dan seterusnya |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Tahun sebelumnya dan seterusnya |
| `M`, `Y` | Pilih bulan, atau tahun, daripada senarai |
| `T` | Pergi ke hari ini; juga butang *Ke tarikh semasa* |
| `C` | Tukar antara kalendar lain dengan kalendar Gregory |
| `Esc` | Tutup kalendar |

Menu *Kalendar* mempunyai arahan yang sama dan dua lagi. *Sistem kalendar* memaparkan bulan dalam kalendar lain,
seperti kalendar Ibrani, Islam atau Parsi. *Paparan kalendar* menyatakan apa yang dipaparkan di sebelah bulan
Gregory: bulannya sahaja, hari yang ditulis penuh di dalamnya di bawah bulan Gregory, bulannya dengan hari Gregory
yang ditulis penuh di bawahnya, atau kedua-dua bulan bersebelahan.

## Jadual aksara

`Ctrl+B`, atau *Utiliti > Jadual aksara*, mencari aksara dan menaipnya di tempat kursor berada.

![Kotak Jadual Aksara: blok di sebelah kiri, aksara Latin Asas, dan nama serta kod aksara yang dipilih](shots/character-table.svg)

- *Cari* mencari aksara mengikut nama, seperti `arrow` atau `euro`.
- Senarai di sebelah kiri memilih kumpulan aksara, dan baris di bawahnya menyempitkan kumpulan mengikut nama.
- Grid di sebelah kanan memaparkan kumpulan itu. Aksara di bawah kursor diperihalkan di bahagian bawah.
- *Sisipkan* menaip aksara itu, dan *Salin* meletakkannya pada papan keratan.

Pada terminal yang ditetapkan kepada aksara ASCII biasa, jadual ialah *Jadual ASCII* DOS Navigator: 256 aksara,
dengan kod aksara di bawah kursor dalam perpuluhan dan hex.

## SmartPad

`Alt+Q`, atau *SmartPad* dalam menu `≡`, membuka buku nota yang dikekalkan dari satu sesi ke sesi seterusnya. Setiap kali ia
dibuka, ia menambah baris dengan tarikh dan masa di hujung dan meletakkan kursor di bawahnya, jadi pad itu dibaca seperti log.
Ia ialah tetingkap [editor](editor.md), dan ia menyimpan dirinya sendiri apabila anda menutupnya.

## Menu sistem

Menu `≡`, di hujung kiri bar menu, mempunyai apa yang berkaitan dengan Navigator secara keseluruhan.

| Item | Fungsi |
|---|---|
| *Perihal* | Memaparkan versi, lesen dan pengarang |
| *Palet arahan* | Mencari mana-mana [arahan](windows.md#palet-arahan) melalui beberapa hurufnya |
| *Segarkan skrin* | Melukis semula seluruh skrin, di atas apa yang ditinggalkan oleh program lain |
| *Rehat skrin* | Memulakan penyelamat skrin sekarang |
| *Penangkap skrin*, `Shift+Alt+Ins` | Menyalin segi empat tepat skrin ke papan keratan |
| *Skrin pengguna*, `Alt+F5` | Memaparkan [konsol](console.md#konsol) sehingga kekunci ditekan |
| *Tetingkap output*, `Ctrl+O` | Menyimpan tetingkap untuk menaip dalam konsol, dan membawanya kembali |
| *SmartPad*, `Alt+Q` | Membuka [buku nota](#smartpad) |
| *Tong Sampah hidup/mati* | Memaparkan atau menyembunyikan tong sampah tempat fail dijatuhkan untuk dipadam |
| *Permainan > Tetris dan Pentix*, `Alt+F9` | Membuka [permainan](game.md) |

`Alt+X` meninggalkan Navigator. Ia bertanya dahulu; *Jangan tanya lagi* dalam soalan itu, atau *Pengesahan keluar* pada halaman
[Pengesahan](settings.md#pengesahan), mematikan soalan itu.
