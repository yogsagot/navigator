# SMB (share Windows)

Plugin SMB membuka berkas di share Windows atau Samba di sebuah panel: jelajahi, tampilkan dan sunting berkas, serta salin berkas masuk dan keluar dengan `F5`. Plugin ini memerlukan paket Python `smbprotocol`, yang ikut terpasang saat plugin dipasang.

## Membuka share

`Utilitas > Tautan > SMB (share Windows)...` (atau *SMB* di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`) membuka pengelola tautan seperti milik protokol lainnya (halaman *Koneksi* di Bantuan). Nama pertama di baris *Share/dir* adalah share-nya, dan yang mengikutinya adalah direktori di dalamnya: `public/docs`. Bila dibiarkan kosong, panel menampilkan daftar share milik server.

Kata sandi diminta bila server menginginkannya, dan dapat disimpan di keyring desktop. Tanpa *Login*, Navigator tersambung sebagai tamu, atau dengan tiket Kerberos yang sudah Anda miliki.

Dari baris perintah: `nav smb://user@server/share/dir`.

## Apa yang berfungsi

Menampilkan daftar, menampilkan, menyunting, menyalin masuk dan keluar, membuat direktori, mengganti nama, dan menghapus berfungsi seperti di disk. Izin Windows tidak ditampilkan maupun diubah.
