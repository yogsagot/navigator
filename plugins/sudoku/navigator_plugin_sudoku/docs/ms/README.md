# Sudoku

Isikan grid supaya setiap baris, setiap lajur dan setiap kotak 3 × 3 mengandungi digit 1 hingga 9, setiap satunya sekali sahaja. Pilih `≡ > Permainan > Sudoku`. Setiap teka-teki dijana baharu dan mempunyai tepat satu penyelesaian.

## Bermain

| Kekunci | Fungsi |
|---|---|
| Anak panah | Menggerakkan kursor (melepasi tepi, berpusing ke sebelah yang lain) |
| `1`–`9` | Memasukkan digit; digit yang sama sekali lagi mengosongkannya |
| `Del`, `Backspace`, `0` | Mengosongkan petak |
| `Ins`, `P` | Mod pensel hidup atau mati: digit kemudian menjadi nota |
| `Alt+1`–`Alt+9` | Nota, dalam mana-mana mod |
| `F3` | Petunjuk |
| `F6` | Semak |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Buat asal / Buat semula |
| `F2` | Teka-teki baharu |
| `F4` | Masa terbaik |
| `F5` | Tetapan |
| `Esc` | Menutup tetingkap |

Klik memilih petak. Digit asal teka-teki ditebalkan dan tidak boleh diubah. Digit yang bertembung dengan digit lain dalam baris, lajur atau kotaknya ditunjukkan dengan warna merah, dan setiap petak yang mengandungi digit di kursor ditandakan.

**Nota**: digit kecil dalam petak (sehingga tiga ditunjukkan; baris di bawah grid menyenaraikan semua nota petak di kursor). Memasukkan digit membuangnya daripada nota di sekelilingnya.

**Petunjuk** mengisi satu petak dan menerangkan sebabnya: satu-satunya digit yang muat di situ, atau satu-satunya tempat yang tinggal bagi sesuatu digit dalam baris, lajur atau kotaknya. **Semak** menandakan petak yang salah diisi, sehingga langkah anda yang seterusnya.

## Kembali kepada teka-teki

Tutup tetingkap, atau keluar dari Navigator, semasa teka-teki belum selesai, dan ia kembali seperti yang anda tinggalkan (nota, masa dan semuanya) apabila anda membuka Sudoku lain kali. `F2` memulakan yang baharu sebaliknya.

## Masa terbaik

Sepuluh masa terbaik disimpan bagi setiap tahap kesukaran. Teka-teki yang diselesaikan dengan petunjuk tidak disenaraikan.

## Tetapan

| Kesukaran | Apa yang diperlukan untuk menyelesaikannya |
|---|---|
| Mudah | Hanya petak yang muat satu digit sahaja; sekurang-kurangnya 36 digit diberi |
| Sederhana | Juga digit yang tinggal satu tempat sahaja dalam baris, lajur atau kotak |
| Sukar | Lebih daripada itu: pasangan, rantai, atau mencuba sesuatu digit |

OK membuat teka-teki baharu. Ia disimpan dalam `navigator.ini` sebagai `difficulty` di bawah `[plugin_sudoku]`.
