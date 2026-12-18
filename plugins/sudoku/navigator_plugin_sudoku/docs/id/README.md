# Sudoku

Isi kisi sehingga setiap baris, setiap kolom, dan setiap kotak 3 × 3 memuat angka 1 sampai 9 masing-masing satu kali.
Pilih `≡ > Permainan > Sudoku`. Setiap puzzle dibuat baru dan memiliki tepat satu penyelesaian.

## Bermain

| Tombol | Fungsinya |
|---|---|
| Panah | Memindahkan kursor (melewati tepi, berputar ke sisi seberang) |
| `1`–`9` | Memasukkan angka; angka yang sama sekali lagi menghapusnya |
| `Del`, `Backspace`, `0` | Mengosongkan sel |
| `Ins`, `P` | Menyalakan atau mematikan Mode pensil: angka lalu menjadi catatan |
| `Alt+1`–`Alt+9` | Sebuah catatan, dalam mode mana pun |
| `F3` | Petunjuk |
| `F6` | Cek |
| `Ctrl+Z`, `Alt+Backspace` / `Ctrl+Y` | Urungkan / ulangi |
| `F2` | Puzzle baru |
| `F4` | Waktu terbaik |
| `F5` | Atur |
| `Esc` | Menutup jendela |

Klik memilih sebuah sel. Angka bawaan puzzle dicetak tebal dan tidak dapat diubah. Angka yang bentrok dengan angka
lain di baris, kolom, atau kotaknya ditampilkan merah, dan setiap sel yang berisi angka di kursor ditandai.

**Catatan**: angka kecil di dalam sel (paling banyak tiga yang ditampilkan; baris di bawah kisi mencantumkan semua
catatan sel di kursor). Memasukkan angka akan menghapus angka itu dari catatan di sekitarnya.

**Petunjuk** mengisi satu sel dan menjelaskan alasannya: satu-satunya angka yang cocok di sel itu, atau
satu-satunya tempat tersisa untuk sebuah angka di baris, kolom, atau kotaknya. **Cek** menandai sel yang diisi
salah, sampai langkah Anda berikutnya.

## Kembali ke puzzle

Tutup jendela, atau keluar dari Navigator, saat puzzle belum selesai, dan puzzle itu kembali seperti yang Anda
tinggalkan (catatan, waktu, dan semuanya) saat berikutnya Anda membuka Sudoku. `F2` memulai puzzle baru sebagai
gantinya.

## Waktu terbaik

Sepuluh waktu terbaik disimpan untuk setiap tingkat kesulitan. Puzzle yang diselesaikan dengan petunjuk tidak masuk
peringkat.

## Atur

| Kesulitan | Yang dibutuhkan untuk menyelesaikannya |
|---|---|
| Mudah | Hanya sel yang cuma cocok untuk satu angka; sedikitnya 36 angka diberikan |
| Sedang | Juga angka yang tinggal punya satu tempat di baris, kolom, atau kotak |
| Sulit | Lebih dari itu: pasangan, rantai, atau mencoba sebuah angka |

OK membuat puzzle baru. Pengaturan ini disimpan di `navigator.ini` sebagai `difficulty` di bawah `[plugin_sudoku]`.
