# Reversi

Permainan papan untuk dua pihak, gelap dan terang. Bermainlah melawan komputer, atau melawan orang lain di papan
ketik yang sama. Pilih `≡ > Permainan > Reversi`.

## Aturan

Setiap langkah menaruh sebuah keping berwarna Anda di petak kosong sehingga keping itu mengapit satu garis lurus
(mendatar, menurun, atau diagonal) keping-keping pihak lawan di antara keping itu dan keping Anda yang lain. Setiap
keping yang terapit berbalik menjadi warna Anda. Gelap melangkah lebih dulu. Pihak yang tidak punya langkah melewatkan
gilirannya; jika kedua pihak tidak dapat melangkah, permainan selesai dan pihak dengan keping lebih banyak menang.

## Bermain

Petak-petak tempat Anda dapat melangkah ditandai dengan titik kecil.

| Tombol | Fungsinya |
|---|---|
| Panah | Memindahkan kursor |
| `Enter`, `Space` | Melangkah di petak kursor |
| `Ctrl+Z`, `Alt+Backspace` | Urungkan: melawan komputer, kembali ke langkah terakhir Anda |
| `F2` | Permainan baru |
| `F4` | Rekor Anda melawan komputer |
| `F5` | Atur |
| `Esc` | Menutup jendela |

Klik pada sebuah petak melangkah di sana. Keping setiap pihak dihitung di atas papan. Di bawahnya, jendela
menunjukkan giliran siapa, petak mana yang dimainkan komputer, kapan sebuah pihak melewatkan giliran, dan siapa yang
menang. Langkah terakhir komputer ditampilkan di atas warna yang berbeda.

## Rekor

Permainan yang Anda menangkan, yang Anda kalah, dan yang berakhir seri melawan komputer disimpan untuk setiap
kekuatan.

## Atur

| Opsi | Fungsinya |
|---|---|
| Lawan | Komputer, atau orang lain (Anda bergantian di papan ketik) |
| Kekuatan | Mudah (melihat satu langkah ke depan, dan tidak selalu benar), Normal (tiga langkah ke depan), Kuat (berpikir hingga satu detik per langkah, sejauh ke depan yang dapat dicapainya) |
| Anda bermain | Gelap, yang melangkah lebih dulu, atau Terang |

OK memulai permainan baru. Semuanya disimpan di `navigator.ini` di bawah `[plugin_reversi]`.
