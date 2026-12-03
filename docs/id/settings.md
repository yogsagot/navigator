# Pengaturan

*Opsi > Pengaturan* memuat semua pengaturan dalam lima belas halaman. `Ctrl+PgUp` dan `Ctrl+PgDn` berpindah
halaman; butir di bawah *Opsi > Konfigurasi* dan *Opsi > Pengelola Berkas* membuka kotak ini pada halamannya
sendiri. Menahan mouse di atas sebuah opsi menampilkan apa fungsinya.

*OK* langsung menerapkan perubahan dan menuliskannya ke `navigator.ini`. *Batal* membuangnya.

![Kotak Pengaturan pada halaman Konfirmasi, dengan tab halaman di sepanjang bagian atas](shots/settings.svg)

## Sistem

![Kotak Pengaturan pada halaman Sistem: opsi-opsinya, direktori sementara, tindakan saat terjadi kegagalan tak terduga, laporan macet dan akses root](shots/settings-system.svg)

- *Editor internal* dan *Penampil internal*: `F4` dan `F3` memakai editor dan penampil milik Navigator sendiri.
  Jika dimatikan, keduanya menjalankan program yang disebut dalam `$EDITOR` dan `$PAGER`.
- *Pakai papan klip sistem*: menyalin ke dan menempel dari papan klip desktop. Jika dimatikan, Navigator memakai
  papan klipnya sendiri.
- *Tampilkan berkas tersembunyi*: panel baru menampilkan berkas tersembunyi. `Ctrl+H` mengubahnya untuk satu
  panel.
- *Sinkron setelah menyalin*: setiap berkas yang disalin ditulis sampai ke disk sebelum dianggap selesai.
- *Pakai terminal internal*: `Ctrl+O` menampilkan konsol di dalam Navigator. Jika dimatikan, seluruh terminal
  diserahkan kepada shell.
- *Jendela perintah diperbesar* dan *Jendela perintah modal*: bagaimana perintah yang dijalankan dalam jendelanya
  sendiri dibuka.
- *Direktori sementara*: tempat berkas sementara disimpan. Kosong berarti `$TMPDIR`.
- *Kegagalan tak terduga*: galat tak terduga akan menampilkan pesan beserta rinciannya, atau menutup Navigator
  dan mencetak rincian itu.
- *Laporkan macet setelah*: berapa detik Navigator boleh berhenti merespons sebelum penyebabnya ditulis ke
  `errors.log`.
- *Akses root*: bagaimana langkah yang ditolak izinnya dapat diulang sebagai root: melalui `sudo`, melalui
  `pkexec`, atau tidak pernah.
- *Root tetap terbuka*: berapa menit akses root tetap terbuka setelah terakhir dipakai. Lihat
  [Bekerja sebagai root](as-root.md).

## Mulai

![Kotak Pengaturan pada halaman Mulai: opsi saat memulai dan saat menutup](shots/settings-startup.svg)

- *Jalankan Menu Pengguna otomatis*: menu pengguna (`F2`) terbuka saat Navigator dimulai.
- *Hapus riwayat*: entri riwayat yang tidak disematkan dihapus setiap kali dimulai.
- *Keluar setelah sejam diam*: Navigator keluar setelah satu jam tanpa tombol atau klik.
- *Simpan desktop otomatis*: jendela-jendela disimpan saat Anda keluar dan dikembalikan pada saat dimulai
  berikutnya.
- *Pertahankan direktori*: panel aktif mempertahankan direktorinya setelah sebuah perintah, dan dalam desktop yang
  dipulihkan.

## Antarmuka

![Kotak Pengaturan pada halaman Antarmuka: opsi layar, ukuran riwayat dan jeda tooltip, serta bahasa, warna, glif, tanda, arah, tab dan bilah jendela](shots/settings-interface.svg)

- *Tampilkan jam*, *Sembunyikan menu*, *Sembunyikan baris status*: jam pada bilah menu, bilah menu itu sendiri
  sampai `F10` ditekan, dan bilah tombol pada baris paling bawah.
- *ESC untuk layar pengguna*: `Esc` pada baris perintah yang kosong menampilkan konsol sampai tombol berikutnya.
- *Sembunyikan baris perintah* dan *Sembunyikan baris perintah otomatis*: menyembunyikan baris perintah
  selalu, atau selama kosong.
- *Kursor blok saat sisip*: kursor blok pada baris perintah.
- *Simpan posisi editor* dan *Simpan posisi penampil*: berkas dibuka kembali di jendela, dan di tempat, saat
  terakhir ditinggalkan.
- *Catat riwayat edit*, *Catat riwayat lihat*, *Catat direktori*: menyimpan daftar yang ditampilkan oleh
  `Alt+PgUp`, `Alt+PgDn` dan `Alt+Backspace`.
- *Ukuran riwayat*: berapa entri yang disimpan setiap daftar riwayat.
- *Jeda tooltip (md)*: berapa lama mouse diam sebelum tooltip muncul; 0 untuk tidak sama sekali.
- *Bahasa*: bahasa keterangan dan pesan.
- *Warna*: berapa banyak warna yang dikirim ke terminal.
- *Glif*: karakter apa yang dianggap dimiliki fon terminal: ASCII biasa, Unicode, atau ikon Nerd Font.
- *Redupkan di balik dialog*: apa yang ada di balik dialog digambar redup.
- *Tanda*: bagaimana kotak centang dan tombol radio digambar.
- *Arah teks*: kiri ke kanan, kanan ke kiri, atau sesuai arah baca bahasanya.
- *Tab pengaturan*: di mana kotak ini menampilkan tab-tabnya.
- *Bilah jendela*: apakah jendela yang terbuka didaftar pada bilah menu, menurut nomor atau dengan judulnya.

## Konfirmasi

Setiap kotak centang membuat Navigator bertanya sebelum tindakan: menghapus satu berkas, menghapus beberapa,
menghapus direktori yang tidak kosong, menghapus berkas hanya-baca, membuat direktori yang disebut oleh sebuah
penyalinan, seret dan lepas, keluar, menyimpan di editor, menghapus markah, dan menutup jendela perintah yang
perintahnya masih berjalan.

## Penghemat

![Kotak Pengaturan pada halaman Penghemat: penghemat layar yang terpilih dan yang tersedia, serta waktu sebelum salah satunya dimulai](shots/settings-savers.svg)

Penghemat layar mengambil alih layar setelah beberapa waktu tanpa tombol atau klik.

- Penghemat di *Terpilih* tampil bergiliran. *Tambah* memindahkan satu dari *Tersedia* ke dalamnya, dan *Buang*
  mengeluarkannya.
- *Waktu* adalah berapa lama menunggu, atau *Tidak pernah*.
- *Pakai mouse untuk memanggil*: menggerakkan penunjuk ke sudut kanan atas langsung memulai penghemat; selama
  penunjuk berada di sudut kanan bawah, tidak ada yang dimulai.

## Negara

![Kotak Pengaturan pada halaman Negara: format tanggal, waktu, hari pertama dalam minggu, kalender dan contoh](shots/settings-country.svg)

- *Format tanggal*: urutan penulisan tanggal, atau *Kustom* dengan formatnya ditulis pada baris *Format kustom*.
- *Waktu*: jam 12 jam atau 24 jam.
- *Minggu mulai*: hari pertama dalam minggu pada kalender.
- *Sistem kalender* dan *Tampilan kalender*: kalender mana yang ditampilkan jendela Kalender, dan apakah kalender
  itu berdiri di samping kalender Gregorius.

*Contoh* menampilkan tanggal dan waktu yang ditulis sesuai pilihan.

## Editor/Penampil

![Kotak Pengaturan pada halaman Editor/Penampil: opsi editor, opsi penampil, margin, lebar tab, akhir baris dan enkode cadangan](shots/settings-editor-viewer.svg)

Apa yang dimiliki jendela editor atau penampil baru saat dibuka. Sebagian besar opsi editor dapat diubah untuk
satu jendela dari menu *Opsi* jendela itu.

Opsi editor:

- *Buat cadangan (.bak)*: menyimpan dengan `F2` mempertahankan berkas lama sebagai `NAME.bak`.
- *Backspace hapus indentasi*: `Backspace` di dalam spasi awal kembali ke indentasi baris di atasnya.
- *Kurung otomatis*: mengetik `(`, `{` atau `[` juga mengetik pasangannya.
- *Indentasi otomatis*: `Enter` mengindentasi baris baru seperti baris di atasnya.
- *Pindah baris otomatis* dan *Ratakan saat pindah baris*: baris yang diketik melewati margin kanan dipindahkan
  ke baris baru, dan baris yang tertinggal dilebarkan sampai margin.
- *Blok vertikal*: blok ditandai sebagai kolom.
- *Isian optimal*: spasi yang mencapai perhentian tab ditulis sebagai tab.
- *Sorot baris* dan *Sorot kolom*: baris dan kolom kursor disorot.
- *Blok permanen*: blok tetap tertandai saat kursor bergerak. *Timpa blok*, jika opsi itu mati: mengetik dan
  menempel menggantikan blok.
- *Kunci berkas*: editor memegang kunci atas berkasnya yang dapat dilihat program lain.
- *Tombol Tab menyisipkan tab*: `Tab` menyisipkan karakter tab, bukan spasi.
- *Nomor baris*: baris diberi nomor di sebelah kiri.
- *Server bahasa*: editor baru membuka teksnya pada [server bahasa](editor.md#server-bahasa) yang disebut
  `lsp.ini` untuknya. Mati secara bawaan, karena opsi ini menjalankan sebuah program.
- *Bilah opsi*: bingkai bawah menampilkan opsi jendela, dan klik mengubah salah satunya.

Opsi penampil: *Mode hex* membuka berkas dalam hex, *Lipat baris panjang* melipat baris yang panjang, dan *Bilah
opsi* sama seperti milik editor.

- *Margin kiri*, *Margin kanan*, *Paragraf*: margin untuk [pemformatan paragraf](editor.md#margin).
- *Lebar tab*: lebar sebuah tab.
- *Akhir baris (editor)*: akhir baris yang diberikan kepada berkas baru.
- *Enkode cadangan*: sebagai apa editor membaca berkas yang bukan UTF-8.

## Jenis penampil

![Kotak Pengaturan pada halaman Jenis penampil: setiap jenis berkas yang ditampilkan F3 secara khusus, dengan kotak centang untuk mengaktifkannya dan masker berkasnya](shots/settings-viewer-types.svg)

Berkas mana yang ditampilkan `F3` sebagai sesuatu selain teksnya: Markdown, reStructuredText dan HTML sebagai
halaman, PDF sebagai teksnya, gambar sebagai gambar, CSV dan TSV sebagai tabel, dan berkas terstruktur (JSON,
YAML, TOML, XML) sebagai pohon. Masing-masing memiliki kotak centang untuk mengaktifkannya dan baris
[masker berkas](panels.md#masker-berkas) yang menyatakan berkas mana yang dicakupnya. *Basis data SQLite* adalah
masker untuk berkas yang dibuka sebagai basis data.

## Panel berkas

![Kotak Pengaturan pada halaman Panel berkas: perilaku panel dan opsi tampilannya, tombol kanan, dan mengingat pengaturan direktori](shots/settings-file-manager.svg)

Perilaku:

- *Ganti direktori otomatis*: panel mengikuti kursor di pohon di sebelahnya.
- *Seret dan lepas dari kolom*: berkas dapat diseret keluar dari panel dengan mouse.
- *Bunyi setelah menyalin*: bel terminal berbunyi saat penyalinan selesai.
- *ENTER membuka arsip*: `Enter` pada arsip masuk ke dalamnya seperti ke direktori.
- *ENTER memasang image disk*: `Enter` pada berkas `.iso` atau `.img` memasangnya lalu membukanya.
- *SPASI mengubah pilihan*, *DEL menghapus berkas*, *BS - ke direktori atas*: tombol-tombol ini bekerja pada panel
  selama baris perintah kosong.
- *Pakai tombol ←/→ (k)*: panah, `Home` dan `End` menyunting baris perintah yang berisi teks. Jika dimatikan,
  tombol-tombol itu melakukannya bersama `Shift`.
- *Perbarui panel otomatis*: panel membaca direktorinya lagi saat direktori itu berubah di disk.
- *F8 memindah ke Tempat Sampah*: `F8` memindahkan berkas ke Tempat Sampah alih-alih menghapusnya.
- *Serahkan berkas lain ke desktop*: `Enter` pada berkas yang tidak memiliki program yang ditetapkan untuknya
  membukanya di aplikasi desktop.
- *Kursor kembali ke posisi akhir*: kembali ke sebuah direktori menempatkan kursor di tempat terakhir
  ditinggalkan.
- *Lebar kolom Miller*: lebar satu kolom dalam tampilan Miller.

Tampilan:

- *Judul kolom*: baris judul di atas kolom.
- *Pembatas info*: garis di atas total di bawah daftar.
- *Karakter tanda* dan *Tanda*: berkas bertanda diberi sebuah tanda, dan tanda yang mana.
- *Baris tujuan tautan*: baris di bawah panel menampilkan ke mana tautan simbolik menunjuk.
- *Flag opsi*: bingkai bawah menampilkan opsi panel, dan klik mengubah salah satunya.
- *Status git*: di dalam pohon kerja git, status setiap berkas, dan cabangnya pada judul.

*Tombol kanan* memilih apa yang dilakukan tombol kanan mouse di panel: membuka menu konteks, atau menandai berkas.
*Ingat pengaturan direktori* memilih direktori mana yang menyimpan urutan, tampilan, kolom dan masker berkasnya
sendiri.

## Panel info

![Kotak Pengaturan pada halaman Panel info: baris-baris yang ditampilkan panel informasi, semuanya dicentang](shots/settings-drive-info.svg)

Baris mana yang ditampilkan panel informasi (`Ctrl+L`): nama direktori, totalnya, berkas di bawah kursor, rincian
media, ukuran volume, ruang kosong dan labelnya, memori mesin, dan berkas informasi direktori.

## Bawaan panel

![Kotak Pengaturan pada halaman Bawaan panel: urutan, baris di bawah daftar, panel kiri dan mode panel](shots/settings-panel-defaults.svg)

Bagaimana panel-panel pengelola berkas baru dimulai.

- *Urut menurut* dan *Urutan terbalik*: urutan berkas didaftar.
- *Ukuran direktori*: ukuran setiap direktori dihitung dan ditampilkan.
- *Berkas saat ini*, *Berkas terpilih*, *Total*, *Ruang kosong*: baris-baris di bawah daftar.
- *Sorot berkas*: berkas diwarnai menurut jenisnya.
- *Eksekusi dulu* dan *Arsip dulu*: berkas-berkas itu didaftar sebelum yang lain.
- *Panel kiri di Pengelola baru akan*: panel berkas, panel informasi, pohon, atau tidak ada.
- *Mode panel*: tampilan sederhana, rinci atau daftar.

## Kolom

![Kotak Pengaturan pada halaman Kolom: kolom untuk disk, untuk pencarian berkas dan untuk arsip](shots/settings-column-defaults.svg)

Kolom mana yang ditampilkan panel dalam tampilan rincinya, diatur terpisah untuk tiga jenis daftar. `Alt+K`
mengubahnya untuk satu panel; lihat [Atur Kolom](panels.md#atur-kolom).

- *Drive disk*: direktori di disk atau di server. Kolomnya adalah *Ukuran*, *Atribut*, *Tautan* (berapa nama yang
  dimiliki berkas), *Pemilik* dan *Tanggal*.
- *Cari*: daftar yang diisikan [Cari Berkas](panels.md#cari-berkas) ke dalam panel. Kolomnya sama.
- *Arsip*: di dalam arsip. *Ukuran asli*, *Ukuran terkemas*, *Rasio* (seberapa banyak dikemas), *Atribut*,
  *Pemilik* dan *Tanggal*.

## Sorotan

![Kotak Pengaturan pada halaman Sorotan: masker berkas dari lima kelompok yang diwarnai panel](shots/settings-highlight-groups.svg)

[Masker berkas](panels.md#masker-berkas) dari lima kelompok yang diwarnai panel: *Gambar*, *Audio dan video*,
*Dokumen*, *Kode sumber* dan *Berkas sementara*. Berkas yang cocok dengan masker sebuah kelompok didaftar dengan
warna kelompok itu selama *Sorot berkas* dicentang untuk panel tersebut. Warnanya sendiri berasal dari tema, dan
diubah di *Opsi > Warna* ([Warna](customizing.md#warna)).

Kelompok-kelompok ini mewarnai nama di panel; warna apa yang didapat teks di dalam berkas pada penampil dan editor
diatur dalam `highlight.ini` ([Penyorotan sintaksis](editor.md#penyorotan-sintaks)).

## Komunikasi

![Kotak Pengaturan pada halaman Komunikasi: pengaturan waktu sambungan, berkas unduhan, integrasi desktop, opsi ssh dan pemberitahuan](shots/settings-remote.svg)

- *Keep-alive tiap*: seberapa sering pesan dikirim untuk menjaga sambungan ke server tetap terbuka.
- *Tunggu sambungan*: berapa lama menunggu server menjawab.
- *Tutup sambungan menganggur*: berapa lama sambungan yang tidak dipakai tetap terbuka.
- *Cek perubahan tiap*: seberapa sering direktori server diperiksa perubahannya.
- *Berkas unduhan yang diubah program dikirim balik*: apakah berkas semacam itu diunggah lagi: setelah
  bertanya, selalu, atau tidak pernah.
- *Integrasi desktop*: layanan desktop mana yang dipakai untuk volume, koneksi dan membuka berkas.
- *Opsi ssh shell jarak jauh*: kata-kata yang ditambahkan ke perintah `ssh` setiap shell jarak jauh.
- *Beri tahu bila operasi panjang selesai tanpa diawasi*: bagaimana desktop diberi tahu bahwa operasi panjang
  telah selesai saat terminal berada di latar belakang.

## Alat

![Kotak Pengaturan pada halaman Alat: berkas identitas age, dan seberapa sering daftar proses, layanan dan pemantau sistem membaca](shots/settings-tools.svg)

- *Berkas identitas age*: berkas kunci yang dipakai `age` untuk mendekripsi.
- *Daftar proses dibaca tiap*, *Layanan dibaca tiap*, *Pemantau sistem dibaca tiap*: seberapa sering
  jendela-jendela itu diperbarui.
- *Pengelola layanan*: pengelola layanan mana yang diajak bicara oleh jendela Layanan.
- *Baris jurnal awal di F3*: seberapa banyak log layanan yang ditampilkan saat `F3` membukanya.
