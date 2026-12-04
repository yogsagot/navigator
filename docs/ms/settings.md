# Tetapan

*Pilihan > Tetapan* menghimpunkan semua tetapan pada lima belas halaman. `Ctrl+PgUp` dan `Ctrl+PgDn` menukar halaman;
item di bawah *Pilihan > Konfigurasi* dan *Pilihan > Pengurus Fail* membuka kotak ini pada halamannya sendiri.
Letakkan tetikus pada sesuatu pilihan untuk melihat fungsinya.

*OK* menggunakan perubahan serta-merta dan menulisnya ke `navigator.ini`. *Batal* membuangnya.

![Kotak Tetapan pada halaman Pengesahan, dengan tab halaman di sepanjang bahagian atas](shots/settings.svg)

## Sistem

![Kotak Tetapan pada halaman Sistem: pilihan, direktori sementara, tindakan apabila berlaku kegagalan tidak dijangka, laporan tersekat dan akses root](shots/settings-system.svg)

- *Editor dalaman* dan *Pemapar dalaman*: `F4` dan `F3` menggunakan editor dan pemapar Navigator sendiri. Jika
  dimatikan, kedua-duanya menjalankan atur cara yang dinamakan dalam `$EDITOR` dan `$PAGER`.
- *Guna papan keratan sistem*: salin ke dan tampal dari papan keratan desktop. Jika dimatikan, Navigator
  menyimpan papan keratannya sendiri.
- *Paparkan fail tersembunyi*: panel baharu memaparkan fail tersembunyi. `Ctrl+H` menukarnya untuk satu panel.
- *Segerak selepas menyalin*: setiap fail yang disalin ditulis terus ke cakera sebelum dikira selesai.
- *Guna terminal dalaman*: `Ctrl+O` memaparkan konsol di dalam Navigator. Jika dimatikan, seluruh terminal
  diserahkan kepada shell.
- *Tetingkap arahan dizum* dan *Tetingkap arahan modal*: cara arahan yang dijalankan dalam tetingkapnya sendiri
  dibuka.
- *Direktori sementara*: tempat fail sementara disimpan. Kosong bermaksud `$TMPDIR`.
- *Kegagalan tidak dijangka*: ralat yang tidak dijangka sama ada memaparkan mesej beserta butirannya, atau
  menutup Navigator dan mencetak butiran itu.
- *Laporkan tersekat selepas*: berapa saat Navigator boleh berhenti bertindak balas sebelum puncanya ditulis ke
  `errors.log`.
- *Akses root*: cara langkah yang ditolak kebenarannya boleh dilakukan semula sebagai root: melalui `sudo`,
  melalui `pkexec`, atau tidak sama sekali.
- *Root tetap terbuka*: berapa minit akses root kekal terbuka selepas digunakan kali terakhir. Lihat
  [Bekerja sebagai root](as-root.md).

## Mula

![Kotak Tetapan pada halaman Mula: pilihan semasa mula dan tamat](shots/settings-startup.svg)

- *Jalankan Menu Pengguna automatik*: menu pengguna (`F2`) dibuka apabila Navigator bermula.
- *Padam sejarah*: entri sejarah yang tidak disematkan dibuang pada setiap permulaan.
- *Keluar selepas sejam melahu*: Navigator keluar selepas satu jam tanpa sebarang kekunci atau klik.
- *Simpan desktop automatik*: tetingkap disimpan apabila anda keluar dan dikembalikan pada permulaan berikutnya.
- *Kekalkan direktori*: panel aktif mengekalkan direktorinya selepas sesuatu arahan, dan dalam desktop yang
  dipulihkan.

## Antara muka

![Kotak Tetapan pada halaman Antara muka: pilihan skrin, saiz sejarah dan jeda petua alat, serta bahasa, warna, glif, tanda, arah, tab dan bar tetingkap](shots/settings-interface.svg)

- *Paparkan jam*, *Sembunyikan menu*, *Sembunyikan baris status*: jam pada bar menu, bar menu itu sendiri sehingga
  `F10`, dan bar kekunci pada baris paling bawah.
- *ESC untuk skrin pengguna*: `Esc` pada baris arahan yang kosong memaparkan konsol sehingga kekunci seterusnya.
- *Sembunyikan baris arahan* dan *Sembunyikan baris arahan automatik*: sembunyikan baris arahan sentiasa, atau
  semasa ia kosong.
- *Kursor blok semasa sisip*: kursor blok pada baris arahan.
- *Simpan kedudukan editor* dan *Simpan kedudukan pemapar*: fail dibuka semula dalam tetingkap, dan di tempat,
  yang ditinggalkan.
- *Jejak sejarah sunting*, *Jejak sejarah lihat*, *Jejak direktori*: simpan senarai yang dipaparkan oleh
  `Alt+PgUp`, `Alt+PgDn` dan `Alt+Backspace`.
- *Saiz sejarah*: bilangan entri yang disimpan oleh setiap senarai sejarah.
- *Jeda petua alat (ms)*: berapa lama tetikus berhenti sebelum petua alat dipaparkan; 0 bermaksud tiada.
- *Bahasa*: bahasa kapsyen dan mesej.
- *Warna*: bilangan warna yang dihantar ke terminal.
- *Glif*: aksara yang dianggap ada pada fon terminal: ASCII biasa, Unicode, atau ikon Nerd Font.
- *Malapkan belakang dialog*: apa yang berada di belakang dialog dilukis malap.
- *Tanda*: cara kotak semak dan butang radio dilukis.
- *Arah teks*: kiri ke kanan, kanan ke kiri, atau mengikut bahasa.
- *Tab tetapan*: tempat kotak ini memaparkan tabnya.
- *Bar tetingkap*: sama ada tetingkap yang terbuka disenaraikan pada bar menu, mengikut nombor atau dengan
  tajuknya.

## Pengesahan

Setiap kotak menjadikan Navigator bertanya sebelum tindakan itu: memadam satu fail, memadam beberapa fail,
memadam direktori yang tidak kosong, memadam fail baca sahaja, mencipta direktori yang dinamakan oleh sesuatu
salinan, seret dan lepas, keluar, menyimpan dalam editor, memadam tanda buku, dan menutup tetingkap arahan yang
arahannya masih berjalan.

## Penyelamat

![Kotak Tetapan pada halaman Penyelamat: penyelamat skrin yang dipilih dan yang tersedia, serta masa sebelum satu bermula](shots/settings-savers.svg)

Penyelamat skrin mengambil alih skrin selepas suatu tempoh tanpa sebarang kekunci atau klik.

- *Dipilih* bergilir-gilir. *Tambah* memindahkan satu dari *Tersedia*, dan *Buang* mengeluarkannya.
- *Masa* ialah berapa lama menunggu, atau *Tidak pernah*.
- *Guna tetikus untuk memanggil*: menggerakkan penuding ke sudut kanan atas memulakan penyelamat serta-merta;
  selagi ia berada di sudut kanan bawah, tiada yang bermula.

## Negara

![Kotak Tetapan pada halaman Negara: format tarikh, masa, hari pertama minggu, kalendar dan contoh](shots/settings-country.svg)

- *Format tarikh*: susunan tarikh ditulis, atau *Tersuai* dengan format yang ditulis penuh pada baris *Format
  tersuai*.
- *Masa*: jam 12 jam atau 24 jam.
- *Minggu bermula*: hari pertama minggu dalam kalendar.
- *Sistem kalendar* dan *Paparan kalendar*: kalendar yang dipaparkan oleh tetingkap Kalendar, dan sama ada ia
  diletakkan di sebelah kalendar Gregorian.

*Contoh* memaparkan tarikh dan masa yang ditulis mengikut pilihan.

## Editor/Pemapar

![Kotak Tetapan pada halaman Editor/Pemapar: pilihan editor, pilihan pemapar, jidar, saiz tab, akhir baris dan pengekodan sandaran](shots/settings-editor-viewer.svg)

Perkara yang menjadi permulaan tetingkap editor atau pemapar baharu. Kebanyakan pilihan editor boleh ditukar untuk
satu tetingkap daripada menu *Pilihan*nya.

Pilihan editor:

- *Cipta sandaran (.bak)*: menyimpan dengan `F2` mengekalkan fail lama sebagai `NAMA.bak`.
- *Backspace padam inden*: `Backspace` dalam ruang kosong di hadapan baris kembali ke inden sebuah baris di atas.
- *Kurungan automatik*: menaip `(`, `{` atau `[` turut menaip pasangannya.
- *Inden automatik*: `Enter` meninden baris baharu seperti baris di atasnya.
- *Balut baris automatik* dan *Jajarkan semasa balut baris*: baris yang ditaip melepasi jidar kanan dibalut, dan
  baris yang ditinggalkan dilebarkan hingga ke jidar.
- *Blok vertikal*: blok ditandai sebagai lajur.
- *Isian optimum*: ruang kosong yang sampai ke perhentian tab ditulis sebagai satu tab.
- *Serlah baris* dan *Serlah lajur*: baris dan lajur kursor diserlahkan.
- *Blok kekal*: blok kekal bertanda apabila kursor bergerak. *Tulis ganti blok*, apabila itu dimatikan: menaip dan
  menampal menggantikan blok.
- *Kunci fail*: editor memegang kunci pada failnya yang boleh dilihat oleh atur cara lain.
- *Kekunci Tab menyisipkan tab*: `Tab` menyisipkan aksara tab, bukan ruang.
- *Nombor baris*: baris dinomborkan di sebelah kiri.
- *Pelayan bahasa*: editor baharu membuka teksnya pada [pelayan bahasa](editor.md#pelayan-bahasa) yang dinamakan
  `lsp.ini` untuknya. Dimatikan secara lalai, kerana ia memulakan sebuah atur cara.
- *Bar pilihan*: bingkai bawah memaparkan pilihan tetingkap, dan satu klik menukar sesuatu pilihan.

Pilihan pemapar: *Mod hex* membuka fail dalam hex, *Balut baris panjang* membalut baris yang panjang, dan *Bar
pilihan* sama seperti milik editor.

- *Margin kiri*, *Margin kanan*, *Perenggan*: jidar untuk [pemformatan perenggan](editor.md#margin).
- *Saiz tab*: lebar satu tab.
- *Akhir baris (editor)*: pengakhir baris yang diberikan kepada fail baharu.
- *Pengekodan sandaran*: cara editor membaca fail apabila ia bukan UTF-8.

## Jenis pemapar

![Kotak Tetapan pada halaman Jenis pemapar: setiap jenis fail yang dipaparkan secara khas oleh F3, dengan kotak untuk menghidupkannya dan topeng failnya](shots/settings-viewer-types.svg)

Fail yang dipaparkan oleh `F3` sebagai sesuatu selain teksnya: Markdown, reStructuredText dan HTML sebagai
halaman, PDF sebagai teksnya, gambar sebagai gambar, CSV dan TSV sebagai jadual, dan fail berstruktur (JSON, YAML,
TOML, XML) sebagai pepohon. Setiap satu mempunyai kotak untuk menghidupkannya dan satu baris
[topeng fail](panels.md#topeng-fail) yang menyatakan fail mana yang terpakai. *Pangkalan data SQLite* ialah topeng
untuk fail yang dibuka sebagai pangkalan data.

## Panel fail

![Kotak Tetapan pada halaman Panel fail: tingkah laku dan pilihan paparan panel, butang kanan, dan mengingat tetapan direktori](shots/settings-file-manager.svg)

Tingkah laku:

- *Ganti direktori automatik*: panel mengikuti kursor dalam pepohon di sebelahnya.
- *Seret dan lepas dari lajur*: fail boleh diseret keluar dari panel dengan tetikus.
- *Bunyi selepas menyalin*: loceng terminal berbunyi apabila salinan tamat.
- *ENTER membuka arkib*: `Enter` pada arkib masuk ke dalamnya sebagai direktori.
- *ENTER melekapkan imej cakera*: `Enter` pada fail `.iso` atau `.img` melekapkannya dan membukanya.
- *SPACE mengubah pilihan*, *DEL memadam fail*, *BS - ke direktori atas*: kekunci ini berfungsi pada panel
  selagi baris arahan kosong.
- *Guna kekunci ←/→*: anak panah, `Home` dan `End` menyunting baris arahan yang ada teks. Jika dimatikan, ia
  berbuat demikian dengan `Shift`.
- *Kemas kini panel automatik*: panel membaca semula direktorinya apabila ia berubah pada cakera.
- *F8 mengalihkan ke Tong Sampah*: `F8` mengalihkan fail ke Tong Sampah dan bukannya memadamnya.
- *Serahkan fail lain ke desktop*: `Enter` pada fail yang tiada atur cara ditetapkan untuknya membukanya dalam
  aplikasi desktop.
- *Kursor kembali ke tempat akhir*: kembali ke sesebuah direktori meletakkan kursor di tempat ia ditinggalkan.
- *Lebar lajur Miller*: lebar satu lajur dalam paparan Miller.

Paparan:

- *Tajuk lajur*: baris tajuk di atas lajur.
- *Pembahagi info*: satu garisan di atas jumlah di bawah senarai.
- *Aksara tanda* dan *Tanda*: fail bertanda ditandakan dengan satu simbol, dan simbol yang mana.
- *Baris destinasi pautan*: satu baris di bawah panel menunjukkan ke mana pautan simbolik menuju.
- *Bendera pilihan*: bingkai bawah memaparkan pilihan panel, dan satu klik menukar sesuatu pilihan.
- *Status git*: dalam pepohon kerja git, status setiap fail, dan cabang pada tajuk.

*Butang kanan* memilih fungsi butang kanan tetikus dalam panel: membuka menu konteks, atau menandakan fail.
*Ingat tetapan direktori* memilih direktori mana yang mengekalkan susunan isih, paparan, lajur dan topeng failnya
sendiri.

## Panel info

![Kotak Tetapan pada halaman Panel info: baris yang dipaparkan oleh panel maklumat, semuanya ditandakan](shots/settings-drive-info.svg)

Baris yang dipaparkan oleh panel maklumat (`Ctrl+L`): nama direktori, jumlahnya, fail di bawah kursor, butiran
media, saiz volum, ruang kosong dan labelnya, memori mesin, dan fail maklumat direktori.

## Lalai panel

![Kotak Tetapan pada halaman Lalai panel: susunan isih, baris di bawah senarai, panel kiri dan mod panel](shots/settings-panel-defaults.svg)

Cara panel pengurus fail baharu bermula.

- *Isih menurut* dan *Susunan songsang*: susunan fail disenaraikan.
- *Saiz direktori*: saiz setiap direktori dikira dan dipaparkan.
- *Fail semasa*, *Fail dipilih*, *Jumlah*, *Ruang kosong*: baris di bawah senarai.
- *Serlah fail*: fail diwarnakan mengikut jenisnya.
- *Boleh laku dahulu* dan *Arkib dahulu*: fail itu disenaraikan sebelum yang lain.
- *Panel kiri di Pengurus baharu akan...*: panel fail, panel maklumat, pepohon, atau tiada.
- *Mod panel*: paparan ringkas, terperinci atau senarai.

## Lajur

![Kotak Tetapan pada halaman Lajur: lajur untuk cakera, untuk carian fail dan untuk arkib](shots/settings-column-defaults.svg)

Lajur yang dipaparkan oleh panel dalam paparan terperincinya, diasingkan untuk tiga jenis senarai. `Alt+K`
menukarnya untuk satu panel; lihat [Tetapan lajur](panels.md#tetapan-lajur).

- *Cakera*: direktori pada cakera atau pelayan. Lajurnya ialah *Saiz*, *Atribut*, *Pautan* (berapa banyak nama
  yang dimiliki fail), *Pemilik* dan *Tarikh*.
- *Cari*: senarai yang diisi ke dalam panel oleh [Cari fail](panels.md#cari-fail). Lajur yang sama.
- *Arkib*: di dalam arkib. *Saiz asal*, *Saiz dimampatkan*, *Nisbah* (berapa banyak ia dimampatkan), *Atribut*,
  *Pemilik* dan *Tarikh*.

## Serlahan

![Kotak Tetapan pada halaman Serlahan: topeng fail bagi lima kumpulan yang diwarnakan oleh panel](shots/settings-highlight-groups.svg)

[Topeng fail](panels.md#topeng-fail) bagi lima kumpulan yang diwarnakan oleh panel: *Imej*, *Audio dan video*,
*Dokumen*, *Kod sumber* dan *Fail sementara*. Fail yang sepadan dengan topeng sesebuah kumpulan disenaraikan dalam
warna kumpulan itu selagi *Serlah fail* ditandakan untuk panel. Warna itu sendiri milik tema, yang diubah di bawah
*Pilihan > Warna* ([Warna](customizing.md#warna)).

Kumpulan ini mewarnakan nama dalam panel; warna teks di dalam fail pada pemapar dan editor ditetapkan dalam
`highlight.ini` ([Serlahan sintaks](editor.md#serlahan-sintaks)).

## Komunikasi

![Kotak Tetapan pada halaman Komunikasi: masa sambungan, fail yang diambil, integrasi desktop, pilihan ssh dan pemberitahuan](shots/settings-remote.svg)

- *Keep-alive setiap*: kekerapan mesej dihantar untuk memastikan sambungan ke pelayan kekal terbuka.
- *Tunggu sambungan*: berapa lama menunggu pelayan menjawab.
- *Tutup sambungan melahu*: berapa lama sambungan yang tidak digunakan kekal terbuka.
- *Semak perubahan setiap*: kekerapan direktori pelayan disemak untuk perubahan.
- *Fail diambil yang diubah program dihantar balik*: sama ada fail sedemikian dimuat naik semula: selepas
  bertanya, sentiasa, atau tidak sama sekali.
- *Integrasi desktop*: perkhidmatan desktop mana yang digunakan untuk volum, pautan dan membuka fail.
- *Pilihan ssh shell jauh*: perkataan yang ditambah pada arahan `ssh` bagi setiap shell jauh.
- *Beri tahu apabila operasi panjang selesai tanpa diawasi*: cara desktop diberitahu bahawa operasi yang panjang
  telah tamat semasa terminal berada di latar belakang.

## Alat

![Kotak Tetapan pada halaman Alat: fail identiti age, dan kekerapan senarai proses, perkhidmatan dan pemantau sistem membaca](shots/settings-tools.svg)

- *Fail identiti age*: fail kunci yang digunakan `age` untuk menyahsulit.
- *Senarai proses dibaca setiap*, *Perkhidmatan dibaca setiap*, *Pemantau sistem dibaca setiap*: kekerapan
  tetingkap itu disegarkan.
- *Pengurus perkhidmatan*: pengurus perkhidmatan mana yang dihubungi oleh tetingkap Perkhidmatan.
- *Baris jurnal awal di F3*: berapa banyak log perkhidmatan yang dibuka oleh `F3` pada mulanya.
