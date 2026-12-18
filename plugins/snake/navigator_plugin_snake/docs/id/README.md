# Ular

Arahkan seekor ular mengelilingi lapangan menuju makanannya. Setiap gigitan membuatnya bertambah panjang satu ruas dan
memberi skor; menabrak dinding atau tubuhnya sendiri mengakhiri permainan. Pilih `≡ > Permainan > Ular`.

## Bermain

Permainan menunggu tombol panah pertama. Setelah itu ular terus bergerak ke arah terakhir ia dibelokkan:

| Tombol | Fungsinya |
|---|---|
| Panah | Berbelok. Dua belokan cepat sama-sama disimpan, jadi putar balik yang rapat bisa dilakukan; berbelok langsung ke arah sebaliknya diabaikan |
| `Space`, `F3` | Jeda, atau lanjut (panah juga melanjutkan) |
| `F2` | Permainan baru |
| `F4` | Skor terbaik |
| `F5` | Atur |
| `Esc` | Menutup jendela |

Permainan berhenti sejenak dengan sendirinya setiap kali Anda pindah ke jendela lain. Skor, panjang ular, kecepatan,
dan skor terbaik sejauh ini ditampilkan di atas lapangan. Penuhi seluruh lapangan dan Anda menang.

## Penilaian

Satu gigitan memberi skor sebesar kecepatan (1 sampai 9), dua kali lipat jika dinding hidup: permainan yang lebih
cepat dan lebih sulit memberi skor lebih tinggi.

## Skor terbaik

Sepuluh permainan terbaik disimpan, terpisah antara dengan dinding dan tanpa dinding. Permainan yang cukup baik untuk
masuk daftar akan menanyakan nama Anda.

## Atur

| Opsi | Fungsinya |
|---|---|
| Kecepatan | 1 (paling lambat) sampai 9 |
| Dinding | Hidup, tepi lapangan mengakhiri permainan. Mati, ular keluar di sisi seberang (dan skor separuh) |

OK memulai permainan baru. Keduanya disimpan di `navigator.ini` di bawah `[plugin_snake]` (`speed`, `walls`).
