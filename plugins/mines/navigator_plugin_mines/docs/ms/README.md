# Periuk Api

Permainan padang periuk api: sesetengah petak di padang menyembunyikan periuk api. Buka setiap petak yang bukan periuk api; petak yang anda buka menunjukkan berapa banyak periuk api yang menyentuhnya. Buka periuk api dan permainan kalah. Pilih `≡ > Permainan > Periuk api`.

## Bermain

Petak pertama anda tidak pernah periuk api, dan ia membuka satu kawasan untuk dimulakan. Petak tanpa periuk api di sekelilingnya turut membuka petak jirannya. Tandakan petak yang anda pasti dengan bendera; pembilang di atas padang menunjukkan periuk api yang tinggal, ditolak bendera anda.

| Tetikus | Fungsi |
|---|---|
| Butang kiri | Membuka petak. Pada nombor terbuka yang semua benderanya sudah diletakkan, membuka setiap petak lain di sekelilingnya |
| Butang kanan | Meletakkan bendera pada petak; sekali lagi, tanda soal (lihat Tetapan); sekali lagi, tiada apa-apa |
| Butang tengah | Membuka di sekeliling nombor terbuka, seperti yang dilakukan butang kiri padanya |

| Kekunci | Fungsi |
|---|---|
| Anak panah, `Home`, `End`, `PgUp`, `PgDn` | Menggerakkan kursor |
| `Space`, `Enter` | Membuka petak, atau di sekeliling nombor terbuka |
| `F`, `Ins` | Bendera, tanda soal, tiada apa-apa |
| `F2` | Permainan baharu |
| `F4` | Masa terbaik |
| `F5` | Tetapan |
| `Esc` | Menutup tetingkap |

Jam bermula dengan petak pertama dan berhenti semasa anda berada dalam tetingkap lain.

## Masa terbaik

Sepuluh masa terbaik disimpan bagi setiap padang. Masa yang cukup baik untuk senarai itu meminta nama anda.

## Tetapan

| Pilihan | Fungsi |
|---|---|
| Padang | Pemula (9 × 9, 10 periuk api), Pertengahan (16 × 16, 40 periuk api), Pakar (30 × 16, 99 periuk api), atau Tersuai |
| Lebar, Tinggi, Jumlah | Padang tersuai: lebar 5 hingga 30, tinggi 5 hingga 16, sekurang-kurangnya satu periuk api dan satu petak kosong |
| Tanda soal | Klik kanan kedua pada bendera menjadikannya tanda soal; jika dimatikan, ia membuang bendera |

OK memulakan permainan baharu. Semuanya disimpan dalam `navigator.ini` di bawah `[plugin_mines]`.
