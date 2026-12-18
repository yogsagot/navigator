# Ranjau

Permainan ladang ranjau: beberapa kotak di lapangan menyembunyikan ranjau. Buka setiap kotak yang bukan ranjau; kotak
yang dibuka menunjukkan berapa ranjau yang bersentuhan dengannya. Buka ranjau, maka permainan kalah. Pilih
`≡ > Permainan > Ranjau`.

## Bermain

Kotak pertama Anda tidak pernah berisi ranjau, dan membuka sebuah area untuk memulai. Kotak yang tidak dikelilingi
ranjau ikut membuka kotak-kotak tetangganya. Tandai kotak yang Anda yakini dengan bendera; penghitung di atas
lapangan menunjukkan sisa ranjau, dikurangi bendera Anda.

| Tetikus | Fungsinya |
|---|---|
| Tombol kiri | Membuka kotak. Pada angka terbuka yang semua benderanya sudah dipasang, membuka semua kotak lain di sekitarnya |
| Tombol kanan | Memasang bendera pada kotak; sekali lagi, tanda tanya (lihat Atur); sekali lagi, tidak ada apa-apa |
| Tombol tengah | Membuka di sekitar angka terbuka, seperti yang dilakukan tombol kiri padanya |

| Tombol | Fungsinya |
|---|---|
| Panah, `Home`, `End`, `PgUp`, `PgDn` | Memindahkan kursor |
| `Space`, `Enter` | Membuka kotak, atau di sekitar angka terbuka |
| `F`, `Ins` | Bendera, tanda tanya, tidak ada apa-apa |
| `F2` | Permainan baru |
| `F4` | Waktu terbaik |
| `F5` | Atur |
| `Esc` | Menutup jendela |

Jam mulai berjalan pada kotak pertama dan berhenti selama Anda berada di jendela lain.

## Waktu terbaik

Sepuluh waktu terbaik disimpan untuk setiap lapangan. Waktu yang cukup baik untuk masuk daftar akan menanyakan nama
Anda.

## Atur

| Opsi | Fungsinya |
|---|---|
| Lapangan | Pemula (9 × 9, 10 ranjau), Menengah (16 × 16, 40 ranjau), Ahli (30 × 16, 99 ranjau), atau Kustom |
| Lebar, Tinggi, Ranjau | Lapangan kustom: lebar 5 sampai 30, tinggi 5 sampai 16, sedikitnya satu ranjau dan satu kotak kosong |
| Tanda tanya | Klik kanan kedua pada bendera memasang tanda tanya; jika dimatikan, klik itu menghapus bendera |

OK memulai permainan baru. Semuanya disimpan di `navigator.ini` di bawah `[plugin_mines]`.
