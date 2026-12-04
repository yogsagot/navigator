# Editor

`F4` membuka fail di bawah kursor dalam editor. Setiap arahan juga terdapat dalam menu *Editor*, yang berada pada bar
menu semasa editor dibuka.

![Editor pada fail Python: teks berwarna, dan baris, lajur, pengakhir baris serta pengekodan pada bingkai bawah](shots/editor.svg)

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| `F2` | Simpan |
| `Shift+F2` | Simpan dengan nama lain |
| `Ctrl+F4` | Tutup editor; ia bertanya dahulu jika teks telah diubah |
| `Alt+Backspace` | Buat asal |
| `Alt+Shift+Backspace` | Buat semula |
| `Ctrl+Y` | Padam baris |
| `Ctrl+Backspace` | Padam perkataan di sebelah kiri |
| `Ctrl+N` | Sisip baris |
| `F7`, `Ctrl+F7` | [Cari dan ganti](#cari-dan-ganti) |
| `Alt+G` | [Pergi ke baris](#pergi-ke-baris) |
| `Alt+PgUp` | Senaraikan fail yang disunting sebelum ini |

## Membuka fail

| Kekunci atau item | Apa yang dibukanya |
|---|---|
| `F4` | Fail di bawah kursor |
| `Alt+F4`, `Ctrl+K`, *Fail > Sunting > Editor lain* | Fail di bawah kursor dalam editor yang satu lagi: lihat di bawah |
| `Shift+F4`, *Fail > Sunting > Sunting fail baharu* | Fail yang anda namakan dalam [kotak fail](dialogs.md#memilih-fail). Nama yang belum wujud dicipta apabila anda menyimpan |
| *Fail > Sunting > Buka* | Fail yang anda pilih dalam kotak fail, tanpa memerlukan pengurus fail. Nama yang belum wujud dicipta apabila anda menyimpan |
| `Alt+PgUp` | Fail daripada senarai fail yang disunting sebelum ini |

`F4` menggunakan editor Navigator, dan *Editor lain* menggunakan program lain: yang dinamakan `editors.ini` untuk fail
itu ([perkaitan fail](user-menu.md#perkaitan-fail)), jika tiada, senarai editor yang dipasang dalam terminal, seperti
`vim` atau `nano`, dengan yang anda pilih berjalan dalam tetingkapnya sendiri. Apabila *Editor dalaman* tidak ditanda
pada halaman [Sistem](settings.md#sistem) dalam tetapan, kedua-dua kekunci bertukar tempat: `F4` menjalankan program
`editors.ini`, jika tiada `$EDITOR`, dan *Editor lain* menggunakan editor Navigator. `Ctrl+K` ada kerana banyak
pengurus tetingkap menutup terminal pada `Alt+F4`.

`F4` pada direktori membuka [atribut failnya](file-operations.md#atribut-fail).

Fail yang pernah disunting dibuka di tempat anda meninggalkannya.

## Blok dan papan keratan

Tahan `Shift` sambil menggerakkan kursor, atau seret dengan tetikus, untuk menanda blok.

| Kekunci | Fungsinya |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Salin blok |
| `Shift+Del`, `Ctrl+X` | Potong blok |
| `Shift+Ins`, `Ctrl+V` | Tampal |
| `Ctrl+Del` | Padam blok |
| `Alt+Shift+I`, `Alt+Shift+O` | Inden dan nyahinden blok |
| `Alt+Shift+U`, `Alt+Shift+L` | Jadikan blok huruf besar, huruf kecil |
| `Alt+T` | Isih baris blok |
| `Alt+H` | Sembunyikan atau tunjukkan blok |

[Salin dan tampal](clipboard.md) menerangkan kekunci salin dan tampal mana yang berfungsi dalam terminal mana.

Submenu *Pilihan* menukar kelakuan tetingkap ini, seperti inden automatik, nombor baris dan serlahan sintaks. Apa yang
dimulakan oleh editor baharu ditetapkan pada halaman [Editor/Pemapar](settings.md#editorpemapar) dalam tetapan.

## Cari dan ganti

`F7` mencari teks dan `Ctrl+F7` menggantinya. `Shift+F7` mengulangi carian terakhir, termasuk penggantian.

Kotak dibuka dengan andaian tentang apa yang anda cari: teks bertanda jika ia pada satu baris, jika tidak perkataan di
bawah kursor.

![Kotak Ganti editor: teks dicari, teks baharu, pilihan, arah, skop dan asal](shots/editor-replace.svg)

- *Teks dicari* ialah teks yang hendak dicari. `Down` pada baris itu membuka sejarah carian terdahulu.
- *Teks baharu*, semasa menggantikan, ialah apa yang hendak diletakkan sebagai gantinya.

### Pilihan

- *Sensitif huruf besar* membezakan huruf besar daripada huruf kecil.
- *Hanya kata penuh* melangkau padanan yang menjadi sebahagian daripada perkataan yang lebih panjang.
- *Tanya semasa mengganti* bertanya sebelum setiap penggantian: *Ya*, *Tidak*, *Semua* untuk yang ini dan setiap yang
  kemudian, atau *Batal*.

### Tempat mencari

- *Arah*: *Ke hadapan* ke arah hujung teks, atau *Ke belakang* ke arah permulaannya.
- *Skop*: *Global* mencari seluruh teks, *Teks dipilih* hanya blok bertanda.
- *Asal*: *Semua skop* bermula pada permulaan skop, *Dari kursor* pada kursor.

### Menggantikan

*OK* menggantikan padanan pertama. *Ganti semua* menggantikan setiap satu, dan memberitahu berapa banyak yang
diganti. Setiap penggantian boleh dibuat asal secara berasingan.

### Bar cari

`Ctrl+F` dan `Ctrl+R` membuka bar di dalam tetingkap editor sebagai ganti kotak. Ia mencari semasa anda menaip,
menyerlahkan setiap padanan pada skrin, dan boleh mencari dengan ungkapan nalar.

## Pergi ke baris

![Kotak Ke Baris dengan 120, nombor yang terakhir ditaip, pada barisnya](shots/go-to-line.svg)

`Alt+G` meminta nombor baris dan meletakkan kursor pada baris itu. Baris dikira dari 1. Kotak dibuka dengan nombor
yang terakhir anda taip.

## Margin

![Kotak Margin Format: margin kiri 0, margin kanan 72 dan inden perenggan 4](shots/margins.svg)

*Editor > Perenggan > Margin* menetapkan tiga nombor yang menjadi had pemformatan perenggan. Ia hanya berlaku pada
tetingkap editor ini; nilai permulaan datang daripada tetapan editor.

- *Margin kiri* ialah lajur tempat setiap baris bermula.
- *Margin kanan* ialah lajur terakhir yang boleh dicapai sesuatu baris.
- *Perenggan* ialah lajur tempat baris pertama perenggan bermula.

Untuk memformat perenggan, tandakannya sebagai blok dan tekan `Alt+J` untuk meratakannya kiri dan kanan, `Alt+L` untuk
menyandarkannya pada margin kiri, `Alt+R` pada margin kanan, atau `Alt+C` untuk memusatkannya. Seluruh blok dianggap
sebagai satu perenggan.

## Serlahan sintaks

Editor dan pemapar mewarnakan teks program, halaman web, fail konfigurasi dan banyak lagi mengikut apa setiap
bahagian itu. Pewarnaan yang diperoleh sesuatu fail ditentukan oleh namanya, dalam `highlight.ini`, dan untuk skrip
tanpa akhiran yang dikenali oleh baris pertamanya, seperti `#!/bin/sh`: *Pilihan > Sunting fail serlahan* membuka fail
itu dalam editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Setiap seksyen ialah [topeng fail](panels.md#topeng-fail). Seksyen pertama yang sepadan dengan fail dan menamakan
  `lexer` memilih bahasa; fail yang tidak diambil oleh sebarang seksyen diserahkan kepada Pygments untuk diteka.
- `lexer` menamakan bahasa, seperti yang dinamakan oleh Pygments (`python3 -m pygments -L lexers` menyenaraikannya).
  `none` tidak mewarnakan apa-apa; `auto` membiarkan Pygments meneka daripada nama dan kandungan.
- Satu seksyen juga boleh menetapkan pilihan editor untuk fail itu, dengan nama yang ada pada seksyen `[editor]`
  dalam `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`, `right_margin`,
  `line_ending` dan lain-lain. Setiap satu datang daripada seksyen pertama yang sepadan dan menetapkannya. Komen fail
  itu sendiri menyenaraikan semuanya. Fail yang pernah disunting mengekalkan pilihan yang ditinggalkan padanya.

Untuk satu tetingkap, *Editor > Jenis fail* (`Ctrl+Shift+H`) memilih bahasa lain, dan *Editor > Pilihan > Serlah
sintaks* mematikan dan menghidupkan pewarnaan. Warnanya ialah milik tema.

## Pratonton berpisah

*Editor > Pilihan > Pratonton berpisah* (`Ctrl+Shift+P`, atau `‖` pada bingkai bawah) menunjukkan fail Markdown atau HTML yang
dirender di sebelah kanan teksnya, seperti yang ditunjukkan oleh [paparan markup](viewer.md#apa-yang-dipaparkan-secara-khas) `F3`, dan
mengemas kininya semasa anda menaip. Bahagian yang dirender mengikut teks: bahagian atasnya ialah bahagian yang
dimiliki oleh baris pertama teks pada skrin. Seret garisan di antara kedua-duanya untuk melebarkan mana-mana
bahagian; klik dua kali membahagikannya sama rata semula. Item itu kelabu untuk fail lain. Fail dibuka semula dengan
pembahagian seperti yang anda tinggalkan.

![Editor pada fail Markdown: teks di sebelah kiri, nota yang sama dirender di sebelah kanan](shots/editor-preview.svg)

## Pelayan bahasa

Pelayan bahasa ialah program yang memahami satu bahasa -- Python, C, Rust, Go, TypeScript dan lain-lain -- dan
memberitahu apa yang salah dengan teks semasa ia ditulis. Dengan *Editor > Pilihan > Pelayan bahasa* dihidupkan,
editor membuka teks pada pelayan untuk jenis failnya, menghantar apa yang anda taip, dan menggariskan apa yang
dilaporkan pelayan. Dengan *Nombor baris* dihidupkan, tanda di sebelah nombor menunjukkan baris itu: ralat, amaran,
atau nota.

Pelayan juga mengetahui nama dalam teks: di mana setiap satu ditakrifkan, di mana ia digunakan, dan apa ia.

| Kekunci | Fungsinya |
|---|---|
| `Alt+Down` | Pergi ke masalah seterusnya, berpusing ke yang pertama; mesejnya dipaparkan semasa melalui |
| `Alt+Up` | Pergi ke yang sebelumnya |
| `F12` | Pergi ke tempat nama di kursor ditakrifkan, membuka failnya jika ia fail lain -- dalam projek, dalam tab tetingkap projek; beberapa tempat ditawarkan dalam kotak |
| `Shift+F12` | Setiap tempat nama di kursor digunakan, dalam kotak; pilih satu untuk pergi ke sana |
| `Ctrl+Alt+Left` | Kembali ke tempat `F12` atau rujukan terakhir diambil; sekali lagi untuk yang sebelumnya |
| `Ctrl+Shift+I` | Apa yang dikatakan pelayan tentang nama di kursor -- jenisnya, dokumentasinya -- di sebelahnya, sehingga kekunci seterusnya |
| `Ctrl+Space` | Nama yang boleh diletakkan di kursor, dalam kotak di bawahnya; menaip menyempitkan senarai, `Enter` meletakkan yang dipilih menggantikan nama yang dimulakan. Satu nama sahaja masuk serta-merta |
| `Ctrl+Shift+Space` | Panggilan yang dimasuki kursor: parameternya, yang sedang ditaip diasingkan |
| `Ctrl+Alt+L` | Susun atur teks seperti yang dilakukan pelayan: inden, ruang kosong, pemisah baris. Dengan blok bertanda, hanya barisnya, jika pelayan boleh |
| `Shift+F6` | Namakan semula nama di kursor: ia meminta nama baharu, kemudian mengubahnya di mana-mana ia digunakan |
| `Alt+Enter` | Apa yang ditawarkan pelayan untuk dilakukan di sini -- membaiki masalah di bawah kursor, mengemaskan import -- dalam kotak; pilih satu untuk melakukannya |

Apa yang diubah olehnya diubah dalam editor, tidak pernah terus pada cakera: fail yang dicapai perubahan itu dan tidak
terbuka dibuka dalam tetingkapnya sendiri, teksnya diubah dan dibiarkan tidak disimpan, supaya anda boleh melihatnya
dan menyimpannya -- atau membuatnya asal di sana, satu langkah untuk setiap fail. Pelengkapan yang memerlukan import
turut membawanya, dalam langkah buat asal yang sama.

Sebahagiannya datang dengan sendirinya semasa anda menaip: selepas `.` kotak nama dibuka, dan selepas `(` parameter
panggilan dipaparkan di sebelah kursor dan mengikut anda dari satu ke satu yang lain semasa anda menaip koma -- aksara
mana yang melakukan ini ialah pilihan pelayan.

Kesemuanya ada pada *Editor > Pelayan bahasa* dan, dengan klik kanan pada teks, pada *Alat pelayan bahasa*, bersama
*Masalah...* (`Ctrl+Alt+P`), yang menyenaraikan setiap masalah dalam kotak untuk memilih satu. Merehatkan tetikus pada
perkataan bergaris bawah juga menunjukkan mesejnya. `Ctrl+Shift+I` dan `Ctrl+Shift+Space` hanya sampai kepada
Navigator dalam terminal yang menggunakan protokol papan kekunci kitty; di tempat lain gunakan menu.

Pilihan itu mati untuk editor baharu; *Pelayan bahasa* dalam *Pilihan > Konfigurasi > Editor/Pemapar* menghidupkannya
untuk setiap editor. Pelayan mana yang berjalan untuk fail mana ialah `lsp.ini`, di sebelah `navigator.ini`, yang
dibuka oleh *Pilihan > Sunting fail pelayan bahasa*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Setiap seksyen ialah [topeng fail](panels.md#topeng-fail); yang pertama sepadan dengan fail memilih pelayan.
- `command` ialah baris arahan pelayan. Kosong, atau `none`, bermakna tiada pelayan untuk fail itu.
- `language` ialah nama bahasa seperti yang diketahui pelayan.
- `roots` menamakan fail atau folder yang menandakan folder teratas projek, dicari dari folder fail ke atas. Pelayan
  dimulakan sekali untuk setiap projek dan dikongsi oleh setiap fail di dalamnya, dan dihentikan seminit selepas
  failnya yang terakhir ditutup.

Fail itu menyenaraikan pelayan yang biasa: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` dan `jdtls`. Ia bukan sebahagian daripada Navigator: pasang yang anda
mahu. Pelayan yang tidak dipasang diberitahu sekali, apabila fail mula-mula memintanya. Hanya fail pada cakera dibuka
pada pelayan; fail pada pemacu jauh atau dalam arkib disunting seperti sebelumnya.

## Projek

![Projek: pepohon foldernya di sebelah kiri, dua fail dalam tab, dan teks yang kedua](shots/project.svg)

*Fail > Projek > Buka...* memilih folder daripada [pepohon](trees.md#tukar-direktori) dan membukanya sebagai projek:
tetingkap editor dengan fail folder itu dalam pepohon di sebelah kiri dan tab untuk setiap fail terbuka di atas teks.
Folder itu boleh berada pada cakera atau di mana-mana panel boleh mencapai, seperti pelayan SFTP, arkib atau bekas;
fail daripada pemacu lain diambil dan diletakkan semula apabila anda menyimpannya, seperti yang dilakukan `F4` di
sana.

| Kekunci atau tetikus | Fungsinya |
|---|---|
| `Enter` atau klik dua kali pada fail dalam pepohon | Buka dalam tab, atau bawa tabnya ke hadapan |
| `Enter` pada direktori, `+`, `-` | Buka atau tutup cabang |
| `Alt+F1` | Berpindah antara pepohon dan teks |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Tab seterusnya, yang sebelumnya |
| Klik pada tab | Tunjukkan failnya |
| Klik pada `×` tab | Tutupnya; ia bertanya dahulu jika teks telah diubah |
| Menyeret tab | Gerakkannya sepanjang jalur |
| Klik kanan pada tab | *Tutup*, *Tutup semua*, *Tutup yang lain* |
| Menyeret garisan antara pepohon dan teks | Lebarkan atau sempitkan pepohon; klik dua kali mengembalikannya |
| `Ctrl+R`, `Ctrl+H` dalam pepohon | Baca pepohon semula; tunjukkan atau sembunyikan fail titik |

Setiap tab mengekalkan kursor, blok, penanda dan buat asalnya sendiri, dan `F2`, cari dan menu *Editor* berfungsi
pada tab yang dipaparkan. `Ctrl+F2` menyimpan setiap tab yang diubah. Menutup tetingkap bertanya tentang setiap fail
yang diubah satu demi satu.

*Fail > Projek > Senarai...* menyenaraikan projek yang dibuka sebelum ini, yang terbaharu dahulu, seperti senarai fail
yang disunting sebelum ini (`Space` menyematkan satu, `Delete` melupakannya). Projek dibuka semula seperti yang anda
tinggalkan: tabnya, yang dipaparkan, tempat setiap fail, lebar pepohon dan cabangnya yang terbuka. Lima projek
terakhir yang dibuka juga disenaraikan pada penghujung menu *Projek* itu sendiri, bernombor `1` hingga `5`.
