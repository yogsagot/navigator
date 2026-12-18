# Ular

Pandu seekor ular mengelilingi padang menuju makanannya. Setiap gigitan memanjangkannya satu petak dan memberi skor; melanggar dinding atau badannya sendiri menamatkan permainan. Pilih `≡ > Permainan > Ular`.

## Bermain

Permainan menunggu kekunci anak panah yang pertama. Selepas itu ular terus bergerak ke arah ia terakhir dibelokkan:

| Kekunci | Fungsi |
|---|---|
| Anak panah | Membelok. Dua belokan pantas kedua-duanya disimpan, jadi pusingan U yang sempit berjaya; membelok terus ke belakang diabaikan |
| `Space`, `F3` | Jeda, atau sambung (anak panah juga menyambung) |
| `F2` | Permainan baharu |
| `F4` | Skor terbaik |
| `F5` | Tetapan |
| `Esc` | Menutup tetingkap |

Permainan berjeda dengan sendirinya setiap kali anda beralih ke tetingkap lain. Skor, panjang ular, kelajuan dan skor terbaik setakat ini ditunjukkan di atas padang. Penuhkan seluruh padang dan anda menang.

## Pemarkahan

Satu gigitan memberi skor sebanyak kelajuan (1 hingga 9), dua kali ganda jika dinding dihidupkan: permainan yang lebih laju dan lebih sukar memberi skor lebih banyak.

## Skor terbaik

Sepuluh permainan terbaik disimpan, berasingan bagi yang berdinding dan yang tanpa dinding. Permainan yang cukup baik untuk senarai itu meminta nama anda.

## Tetapan

| Pilihan | Fungsi |
|---|---|
| Kelajuan | 1 (paling perlahan) hingga 9 |
| Dinding | Ada, tepi padang menamatkan permainan. Tiada, ular keluar di sisi bertentangan (dan skor separuh) |

OK memulakan permainan baharu. Kedua-duanya disimpan dalam `navigator.ini` di bawah `[plugin_snake]` (`speed`, `walls`).
