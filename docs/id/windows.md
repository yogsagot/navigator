# Jendela

Pengelola berkas, penampil, penyunting, dan alat masing-masing terbuka di jendelanya sendiri di desktop. Menu
*Jendela* mengatur letaknya.

## Bekerja dengan jendela

| Tombol | Fungsinya |
|---|---|
| `F9` | Pergi ke jendela berikutnya |
| `Shift+F9` | Pergi ke jendela sebelumnya |
| `Alt+0` | Mendaftar jendela |
| `Alt+Z` | Memperbesar jendela ke seluruh desktop, dan kembali |
| `Ctrl+F5` | Memindahkan jendela dengan tombol panah, atau mengubah ukurannya dengan `Shift` dan tombol panah; `Enter` mempertahankannya, `Esc` mengembalikannya |
| `Ctrl+F4` | Menutup jendela |

*Jendela > Ubin* dan *Bertumpuk* mengatur semua jendela sekaligus, dan *Tutup semua* menutup semuanya. Dengan
tetikus, seret jendela pada tepi atasnya, ubah ukurannya pada sudut kanan bawahnya, dan klik sebuah jendela untuk
membawanya ke depan.

Setiap jendela memiliki nomor, yang ditampilkan di daftar jendela.

## Dua tampilan dari satu teks

*Jendela > Tampilan baru*, atau *Editor > Berkas > Tampilan baru*, membuka jendela kedua pada teks penyunting yang
ada di depan. Keduanya menampilkan teks yang sama: apa yang Anda ketik di satu jendela muncul di jendela lainnya,
dan keduanya berbagi satu riwayat urungkan dan satu penyimpanan. Masing-masing memiliki kursor, guliran, dan
bloknya sendiri, sehingga Anda dapat bekerja di dua tempat dalam berkas yang panjang sekaligus.

## Operasi di latar belakang

Penyalinan, pemindahan, atau penghapusan dapat dikirim ke latar belakang dengan *Latar belakang* di kotak
kemajuannya. Persentase di bilah menu lalu menunjukkan sejauh mana kemajuannya, dan `?` menunjukkan bahwa operasi
itu menunggu jawaban. *Jendela > Operasi latar belakang*, atau klik pada persentase itu, memunculkan kembali kotak
kemajuan; jika lebih dari satu operasi berjalan, operasi-operasi itu didaftar lebih dulu, yang tertua lebih dulu,
dengan kursor pada operasi yang menunggu jawaban.

## Menyimpan desktop

*Opsi > Simpan desktop* menyimpan jendela yang terbuka: setiap pengelola berkas dengan direktori, tampilan, dan
pengurutan panelnya, setiap penyunting pada berkas dan posisinya, setiap penampil pada berkas dan posisinya,
setiap tabel pada rekamannya, jendela pohon, jendela Volume, kalkulator, kalender, dan letak setiap jendela.
*Opsi > Muat desktop* menutup jendela yang terbuka saat ini dan mengembalikan jendela yang disimpan; panel aktif
tetap di direktorinya saat ini, kecuali *Pertahankan direktori* dicentang di halaman [Mulai](settings.md#mulai)
di pengaturan. Jika *Simpan desktop otomatis* dicentang di sana, desktop disimpan saat Anda keluar dan dikembalikan
pada saat mulai berikutnya; direktori yang diberikan di [baris perintah](command-line.md) mengalahkan direktori
yang tersimpan.

## Daftar jendela

`Alt+0`, atau *Jendela > Daftar*, mendaftar jendela yang terbuka, yang paling depan lebih dulu.

![Kotak Pengelola Jendela yang mendaftar empat jendela: penyunting, penampil, kalkulator, dan pengelola berkas](shots/window-list.svg)

- *OK*, atau `Enter`, pergi ke jendela di bawah kursor.
- Sebuah angka langsung pergi ke jendela dengan nomor itu.
- *Tutup* menutup jendela di bawah kursor. Daftar tetap terbuka, sehingga Anda dapat menutup beberapa jendela.
- *Batal* membiarkan semuanya seperti semula.

## Palet perintah

`Alt+Shift+P`, atau *Palet perintah* di menu `≡`, mendaftar setiap perintah yang berlaku di tempat Anda berada:
butir-butir menu, termasuk menu milik jendela aktif, dan perintah yang hanya dijalankan oleh tombol. Masing-masing
ditampilkan dengan tombolnya, dan perintah yang tidak dapat dijalankan saat ini ditampilkan kelabu.

![Palet perintah dengan 'copy' diketikkan dan tiga perintah yang cocok](shots/command-palette.svg)

Ketikkan beberapa huruf dari sebuah perintah, secara berurutan, untuk mempersempit daftar. `Enter` menjalankan
perintah di bawah kursor, dan `Esc` menutup daftar.
