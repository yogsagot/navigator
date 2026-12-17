# Layanan

*Utilitas > Plugin > Layanan* mendaftar layanan sistem dan mengendalikannya, melalui systemd, OpenRC, runit, atau SysVinit.

![Jendela Layanan: tujuh unit dengan statusnya dan apakah unit itu dimulai saat boot](shots/services.svg)

| Tombol | Fungsinya |
|---|---|
| `Enter` | Menampilkan rincian sebuah layanan |
| `F3` | Menampilkan lognya, dan mengikutinya |
| `F4` | Menyunting konfigurasinya |
| `F5`, `F6`, `F7` | Memulai, memulai ulang, memuat ulang |
| `F8`, `Del` | Menghentikan, setelah bertanya |
| `Ctrl+E`, `Ctrl+D` | Mengaktifkan dan menonaktifkan mulai saat boot |
| `Ctrl+U` | Menampilkan layanan milik Anda sendiri |
| `Ctrl+A` | Menampilkan unit dari segala jenis |
| `Ctrl+S` | Menyaring daftar |
| `Ctrl+R` | Membaca ulang daftar |

Mengubah layanan sistem biasanya memerlukan root, yang akan ditawarkan kepada Anda.
