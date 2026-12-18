# Solitaire Klondike

Permainan solitaire untuk seorang pemain. Pilih `≡ > Permainan > Solitaire Klondike`.

## Peraturan

Dek diagihkan kepada tujuh lajur, dengan kad terakhir setiap lajur terbuka; bakinya ialah stok, di kiri atas. Pindahkan kesemua 52 kad ke empat asas, di kanan atas: setiap asas bermula dengan As dan dibina menaik dalam satu sut hingga Raja.

- Dalam lajur, kad diletakkan pada kad yang satu nilai lebih tinggi dan berlainan warna (7 merah pada 8 hitam). Jujukan yang dibina begitu bergerak bersama-sama.
- Lajur kosong hanya menerima Raja (bersama apa sahaja yang dibina di atasnya).
- Apabila kad terbuka sesuatu lajur dialihkan, kad di bawahnya terbuka.
- Stok mengagih ke timbunan buangan di sebelahnya, satu kad setiap kali atau tiga (lihat Tetapan); hanya kad teratas timbunan buangan boleh dimainkan. Apabila stok kosong, ia mengambil semula timbunan buangan dan mengagih sekali lagi.

## Bermain

Dengan tetikus: klik kad untuk mengangkatnya, bersama kad di atasnya; klik timbunan untuk meletakkannya di situ. Klik pada stok mencabut kad. Klik dua kali menghantar kad ke asasnya.

| Kekunci | Fungsi |
|---|---|
| `Left`, `Right` | Menggerakkan kursor dari timbunan ke timbunan |
| `1`–`7` | Pergi ke lajur itu |
| `Up`, `Down` | Dalam lajur, kad yang hendak diangkat (dan bersamanya kad di bawahnya) |
| `Enter` | Mengangkat, atau meletakkan pada timbunan kursor |
| `Esc` | Meletakkan semula apa yang diangkat (jika tiada yang diangkat: menutup tetingkap) |
| `Space` | Mencabut dari stok |
| `F`, `Ins` | Menghantar kad kursor ke asasnya |
| `Ctrl+Z`, `Alt+Backspace` | Buat asal |
| `F3` | Mainkan bakinya: sebaik sahaja semua kad terbuka, semua yang tinggal naik dengan sendirinya |
| `F2` | Agihan baharu |
| `F4` | Keputusan |
| `F5` | Tetapan |

Apa yang anda angkat ditunjukkan dalam warna kuning. Kad tertutup sesuatu lajur dilipat menjadi satu kad dengan bilangannya tertera. Langkah dan masa dipaparkan di atas meja; jam bermula dengan langkah pertama anda dan berhenti semasa anda berada dalam tetingkap lain.

## Rekod

Bagi setiap cara mencabut: agihan yang dimainkan dan dimenangi, kemenangan terpantas dan kemenangan dengan langkah paling sedikit. Sesuatu agihan dikira sebagai dimainkan sebaik sahaja anda membuat satu langkah di dalamnya.

## Tetapan

*Cabut*: *Satu kad setiap kali* atau *Tiga kad setiap kali (lebih sukar)*. OK mengagih semula. Ia disimpan dalam `navigator.ini` sebagai `draw` di bawah `[plugin_klondike]`.
