# Baris perintah dan konsol

Di bawah panel terdapat baris perintah, dan di belakang jendela terdapat konsol: terminal tempat shell Anda
berjalan.

## Baris perintah

Apa pun yang Anda ketik selama panel memegang papan ketik masuk ke baris perintah. `Enter` menjalankannya di
shell, di direktori panel aktif, dan keluarannya muncul di konsol.

![Baris perintah dengan 'cat s' terketik dan daftar dua nama yang melengkapinya](shots/completion.svg)

| Tombol | Fungsinya |
|---|---|
| `Enter` | Menjalankan perintah |
| `Ctrl+Enter` | Menaruh nama berkas di bawah kursor ke baris |
| `Ctrl+E`, `Ctrl+X` | Memanggil kembali perintah sebelumnya dan berikutnya |
| `Tab` | Melengkapi kata yang sedang diketik, bila baris berisi teks |
| `Esc` | Mengosongkan baris |

Selama baris berisi teks, `Left`, `Right`, `Home`, dan `End` menyuntingnya. `Enter` pada sebuah program di panel
menjalankannya.

Setelah sebuah perintah, panel membaca ulang direktorinya, dan panel aktif mengikuti shell bila perintah itu
berpindah direktori.

## Konsol

`Ctrl+O` menyembunyikan jendela dan menampilkan konsol; `Ctrl+O` sekali lagi memunculkannya kembali. Selama
jendela tersembunyi, tombol diteruskan ke shell, atau ke program yang berjalan di dalamnya.

![Konsol: dua perintah diketik di prompt shell, ls -l dan git status --short, beserta keluarannya, dan baris perintah di bagian bawah](shots/console.svg)

`Shift+PgUp` dan `Shift+PgDn` menggulir kembali apa yang telah ditampilkan konsol, dan `Shift+Up` serta
`Shift+Down` menggulir per baris.

Selama sebuah program berjalan di konsol, program itu menerima setiap tombol, termasuk `F1` dan `F10`; keluarlah
dahulu dari program itu dengan caranya sendiri.

## Perintah di jendela

Sebuah perintah dapat berjalan di jendelanya sendiri, di samping panel, alih-alih di konsol. Awali baris perintah
dengan `&`, atau tekan `Shift+Enter` sebagai ganti `Enter`.

![Shell jarak jauh di jendela berjudul ssh backup@files.example.org: sapaan server dan perintah df beserta keluarannya](shots/command-window.svg)

Program di jendela itu menerima setiap tombol kecuali yang memunculkan jendela lain ke depan. Ketika program
berakhir, jendela menyimpan keluarannya dan judulnya menyebutkan bagaimana program berakhir; `Esc` atau `Enter`
menutupnya. Menutup jendela selagi program berjalan akan mengakhiri program itu.

*Utilitas > Shell jarak jauh* membuka shell di server, di kontainer, atau di perangkat dalam jendela seperti itu.

## Menjalankan perintah

*Berkas > Jalankan perintah OS* meminta sebuah perintah pada baris yang berbagi riwayat dengan baris perintah.

- *Di jendela* menjalankannya di jendelanya sendiri, bukan di konsol.
- *Diperbesar* membuka jendela itu menutupi seluruh desktop.
- *Modal* menahan papan ketik di jendela itu sampai jendela ditutup.

## Riwayat perintah

`Alt+F8`, atau *Utilitas > Riwayat Perintah*, mendaftar perintah yang telah Anda ketik, yang terbaru paling bawah.

![Kotak Riwayat perintah: enam perintah, yang pertama ditandai disimpan, serta tombol Jalankan, Buang, Edit, Hapus, dan Batal](shots/command-history.svg)

- *Jalankan*, atau `Enter`, menjalankan perintah di bawah kursor.
- *Buang* menaruhnya di baris perintah tanpa menjalankannya.
- *Edit* mengubahnya di sebuah kotak; perintah yang diubah menjadi yang terbaru.
- *Hapus*, atau `Del`, menghapusnya dari riwayat.

Mengetik pada daftar masuk ke baris *Filter* di atasnya, dan daftar hanya menampilkan perintah yang memuat teks
itu, tanpa membedakan huruf besar dan kecil; `Esc` mengosongkannya, demikian pula *X* di sebelahnya.

*Utilitas > Cari riwayat fuzzy*, `Alt+Shift+F8`, mencari perintah yang diketik di sini dan di shell dengan `fzf`.

## Riwayat berkas

`Alt+PgDn` mendaftar berkas yang pernah dilihat dan `Alt+PgUp` berkas yang pernah disunting; keduanya adalah
*Riwayat Lihat Berkas* dan *Riwayat Edit Berkas* di menu *Utilitas*. *Buka* membuka kembali berkas di bawah
kursor, dan *Hapus catatan* menghapusnya dari daftar.
