# Server bahasa

Server bahasa adalah program yang memahami satu bahasa -- Python, C, Rust, Go, TypeScript, dan lainnya -- dan
memberi tahu apa yang salah dalam sebuah teks selagi teks itu ditulis. Dengan *Editor > Opsi > Server bahasa* aktif,
penyunting membuka teks di server untuk jenis berkasnya, mengirimkan apa yang Anda ketik, dan menggarisbawahi apa yang
dilaporkan server. Dengan *Nomor baris* aktif, sebuah tanda di samping nomor menunjukkan jenis baris itu: galat,
peringatan, atau catatan.

Server juga mengenal nama-nama di dalam teks: di mana masing-masing didefinisikan, di mana dipakai, dan apa itu.

| Tombol | Fungsinya |
|---|---|
| `Alt+Down` | Pergi ke masalah berikutnya, berputar kembali ke yang pertama; pesannya ditampilkan sekilas |
| `Alt+Up` | Pergi ke masalah sebelumnya |
| `F12` | Pergi ke tempat nama di kursor didefinisikan, membuka berkasnya jika berkas lain -- dalam proyek (plugin *projects*), di tab jendela proyek; beberapa tempat ditawarkan dalam sebuah kotak |
| `Shift+F12` | Setiap tempat nama di kursor dipakai, dalam sebuah kotak; pilih salah satu untuk pergi ke sana |
| `Ctrl+Alt+Left` | Kembali ke tempat asal `F12` atau referensi terakhir; tekan lagi untuk yang sebelumnya |
| `Ctrl+Shift+I` | Apa yang dikatakan server tentang nama di kursor -- tipenya, dokumentasinya -- di sampingnya, sampai tombol berikutnya |
| `Ctrl+Space` | Nama-nama yang dapat ditaruh di kursor, dalam kotak di bawahnya; mengetik mempersempit daftar, `Enter` menaruh yang dipilih menggantikan nama yang sudah dimulai. Jika hanya ada satu, langsung dimasukkan |
| `Ctrl+Shift+Space` | Panggilan tempat kursor berada: parameternya, dengan yang sedang diketik dibedakan |
| `Ctrl+Alt+L` | Tata letak teks seperti yang dilakukan server: jorokan, baris kosong, pemisah baris. Dengan blok bertanda, hanya baris-barisnya, jika server mampu |
| `Shift+F6` | Ganti nama dari nama di kursor: ia menanyakan nama baru, lalu mengubahnya di semua tempat nama itu dipakai |
| `Alt+Enter` | Apa yang ditawarkan server untuk dilakukan di sini -- memperbaiki masalah di bawah kursor, merapikan impor -- dalam sebuah kotak; pilih salah satu untuk melakukannya |

Apa yang diubah oleh tombol-tombol ini diubah di penyunting, tidak pernah langsung di disk: berkas yang terkena
perubahan tetapi tidak terbuka akan dibuka di jendelanya sendiri, teksnya diubah dan dibiarkan belum tersimpan,
sehingga Anda dapat melihatnya dan menyimpannya -- atau mengurungkannya di sana, satu langkah untuk setiap berkas.
Pelengkapan yang memerlukan impor juga membawa impor itu, dalam langkah urungkan yang sama.

Sebagian datang dengan sendirinya saat Anda mengetik: setelah `.` kotak nama terbuka, dan setelah `(` parameter
panggilan ditampilkan di samping kursor dan mengikuti Anda dari satu parameter ke berikutnya saat Anda mengetik
koma -- karakter mana yang melakukan ini adalah pilihan server.

Semuanya ada di *Editor > Server bahasa* dan, dengan klik kanan di teks, di *Alat server bahasa*, bersama
*Masalah* (`Ctrl+Alt+P`), yang mencantumkan setiap masalah dalam sebuah kotak untuk dipilih. Mengistirahatkan tetikus
di atas kata yang digarisbawahi juga menampilkan pesannya. `Ctrl+Shift+I` dan `Ctrl+Shift+Space` hanya sampai ke
Navigator di terminal yang memahami protokol papan ketik kitty; di tempat lain gunakan menu.

Opsi ini nonaktif untuk penyunting baru; *Server bahasa* di *Opsi > Pengaturan > Server bahasa* mengaktifkannya
untuk setiap penyunting. Server mana yang berjalan untuk berkas mana diatur oleh `lsp.ini`, di samping
`navigator.ini`, yang dibuka oleh *Opsi > Edit berkas server bahasa*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Setiap bagian adalah sebuah [masker berkas](../panels.md#masker-berkas); bagian pertama yang cocok dengan berkas memilih
  servernya.
- `command` adalah baris perintah server. Kosong, atau `none`, berarti tidak ada server untuk berkas-berkas itu.
- `language` adalah nama bahasa sebagaimana dikenal oleh server.
- `roots` menyebutkan berkas atau folder yang menandai folder teratas sebuah proyek, dicari dari folder berkas ke
  atas. Sebuah server dijalankan sekali untuk setiap proyek dan dipakai bersama oleh setiap berkas di dalamnya, dan
  dihentikan satu menit setelah berkas terakhirnya ditutup.

Berkas itu mencantumkan server-server yang umum: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server`, dan `jdtls`. Server-server itu bukan
bagian dari Navigator: pasang yang Anda inginkan. Server yang tidak terpasang diberitahukan sekali, saat sebuah berkas
pertama kali memintanya. Hanya berkas di disk yang dibuka di server; berkas di drive jarak jauh atau di dalam arsip
disunting seperti sebelumnya.
