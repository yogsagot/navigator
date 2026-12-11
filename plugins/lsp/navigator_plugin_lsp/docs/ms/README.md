# Pelayan bahasa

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
| `F12` | Pergi ke tempat nama di kursor ditakrifkan, membuka failnya jika ia fail lain -- dalam projek (pemalam *projects*), dalam tab tetingkap projek; beberapa tempat ditawarkan dalam kotak |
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

Pilihan itu mati untuk editor baharu; *Pelayan bahasa* dalam *Pilihan > Tetapan > Pelayan bahasa* menghidupkannya
untuk setiap editor. Pelayan mana yang berjalan untuk fail mana ialah `lsp.ini`, di sebelah `navigator.ini`, yang
dibuka oleh *Pilihan > Sunting fail pelayan bahasa*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Setiap seksyen ialah [topeng fail](../panels.md#topeng-fail); yang pertama sepadan dengan fail memilih pelayan.
- `command` ialah baris arahan pelayan. Kosong, atau `none`, bermakna tiada pelayan untuk fail itu.
- `language` ialah nama bahasa seperti yang diketahui pelayan.
- `roots` menamakan fail atau folder yang menandakan folder teratas projek, dicari dari folder fail ke atas. Pelayan
  dimulakan sekali untuk setiap projek dan dikongsi oleh setiap fail di dalamnya, dan dihentikan seminit selepas
  failnya yang terakhir ditutup.

Fail itu menyenaraikan pelayan yang biasa: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` dan `jdtls`. Ia bukan sebahagian daripada Navigator: pasang yang anda
mahu. Pelayan yang tidak dipasang diberitahu sekali, apabila fail mula-mula memintanya. Hanya fail pada cakera dibuka
pada pelayan; fail pada pemacu jauh atau dalam arkib disunting seperti sebelumnya.
