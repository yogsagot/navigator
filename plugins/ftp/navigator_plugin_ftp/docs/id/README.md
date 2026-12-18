# FTP

Plugin FTP membuka berkas di server FTP atau FTPS di sebuah panel: jelajahi, tampilkan dan sunting berkas, serta salin berkas masuk dan keluar dengan `F5`. Plugin ini tidak memerlukan apa pun untuk dipasang: FTP adalah bagian dari Python.

## Membuka server

`Utilitas > Tautan > FTP...` (atau *FTP* di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`) membuka pengelola tautan seperti milik protokol lainnya (halaman *Koneksi* di Bantuan), dengan satu baris tambahan:

- *Enkripsi dengan TLS (FTPS)*: bila dicentang, sesi dan data melewati TLS (`ftps://`); bila tidak, FTP biasa
  (`ftp://`). Tautan baru dimulai tanpa centang.

*Login* yang dibiarkan kosong masuk sebagai anonim. Kata sandi diminta bila server menginginkannya, dan dapat disimpan di keyring desktop.

Dari baris perintah: `nav ftp://user@host/dir`, atau `nav ftps://host/`.

## Apa yang berfungsi

Menampilkan daftar, menampilkan, menyunting, menyalin masuk dan keluar, membuat direktori, mengganti nama, menghapus, dan mengubah izin berfungsi seperti di disk. Server yang mendaftar berkasnya dengan `MLSD` memberikan waktu yang tepat; `LIST` milik server yang lebih lama dibaca sebaik mungkin. Koneksi yang diputus oleh server dibuat lagi.
