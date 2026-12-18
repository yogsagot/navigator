# Reversi

Permainan papan untuk dua pihak, gelap dan terang. Bermain menentang komputer, atau menentang orang lain pada papan kekunci yang sama. Pilih `≡ > Permainan > Reversi`.

## Peraturan

Setiap langkah meletakkan satu kepingan warna anda pada petak kosong supaya ia memerangkap satu garis lurus (melintang, menegak atau pepenjuru) kepingan pihak lawan antara kepingan itu dengan satu lagi kepingan anda. Setiap kepingan yang terperangkap terbalik menjadi warna anda. Gelap jalan dahulu. Pihak yang tiada langkah akan lepas; apabila kedua-dua pihak tidak dapat bergerak, permainan tamat dan pihak yang mempunyai lebih banyak kepingan menang.

## Bermain

Petak tempat anda boleh melangkah ditandai dengan titik kecil.

| Kekunci | Fungsi |
|---|---|
| Anak panah | Menggerakkan kursor |
| `Enter`, `Space` | Bermain pada petak kursor |
| `Ctrl+Z`, `Alt+Backspace` | Buat asal: menentang komputer, kembali ke langkah terakhir anda |
| `F2` | Permainan baharu |
| `F4` | Rekod anda menentang komputer |
| `F5` | Tetapan |
| `Esc` | Menutup tetingkap |

Klik pada petak bermain di situ. Kepingan setiap pihak dikira di atas papan. Di bawahnya tetingkap menyatakan giliran siapa, petak mana yang dimainkan oleh komputer, bila sesuatu pihak lepas, dan siapa yang menang. Langkah terakhir komputer ditunjukkan pada warna yang berbeza.

## Rekod

Permainan yang anda menang, kalah dan seri menentang komputer disimpan bagi setiap kekuatan.

## Tetapan

| Pilihan | Fungsi |
|---|---|
| Lawan | Komputer, atau Orang lain (anda bergilir-gilir di papan kekunci) |
| Kekuatan | Mudah (melihat satu langkah ke hadapan, dan tidak selalu betul), Normal (tiga langkah ke hadapan), Kuat (berfikir sehingga satu saat bagi setiap langkah, sejauh yang dapat dicapainya) |
| Anda bermain | Gelap, yang jalan dahulu, atau Terang |

OK memulakan permainan baharu. Semuanya disimpan dalam `navigator.ini` di bawah `[plugin_reversi]`.
