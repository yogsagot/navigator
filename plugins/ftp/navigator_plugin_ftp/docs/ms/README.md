# FTP

Pemalam FTP membuka fail pelayan FTP atau FTPS dalam panel: semak imbas, papar dan sunting fail itu, dan salinnya masuk dan keluar dengan `F5`. Ia tidak memerlukan apa-apa dipasang: FTP sebahagian daripada Python.

## Membuka pelayan

`Utiliti > Pautan > FTP...` (atau *FTP* di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`) membuka pengurus pautan seperti protokol yang lain (halaman bantuan *Sambungan*), dengan satu baris tambahan:

- *Sulitkan dengan TLS (FTPS)*: jika ditanda, sesi dan data melalui TLS (`ftps://`); jika tidak ditanda, FTP biasa (`ftp://`). Pautan baharu bermula tanpa tanda.

*Login* yang dibiarkan kosong log masuk sebagai pengguna tanpa nama (anonymous). Kata laluan diminta apabila pelayan memerlukannya, dan boleh disimpan dalam keyring desktop.

Dari baris arahan: `nav ftp://user@host/dir` atau `nav ftps://host/`.

## Apa yang berfungsi

Menyenaraikan, memapar, menyunting, menyalin masuk dan keluar, membuat direktori, menamakan semula, memadam dan menukar kebenaran berfungsi seperti pada cakera. Pelayan yang menyenaraikan failnya dengan `MLSD` memberikan masa tepatnya; `LIST` pelayan yang lebih lama dibaca sebaik mungkin. Sambungan yang diputuskan oleh pelayan dibuat semula.
