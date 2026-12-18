# SMB (share Windows)

Pemalam SMB membuka fail share Windows atau Samba dalam panel: semak imbas, papar dan sunting fail itu, dan salinnya masuk dan keluar dengan `F5`. Ia memerlukan pakej Python `smbprotocol`, yang turut dipasang bersama pemalam ini.

## Membuka share

`Utiliti > Pautan > SMB (share Windows)...` (atau *SMB* di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`) membuka pengurus pautan seperti protokol yang lain (halaman bantuan *Sambungan*). Nama pertama dalam baris *Share/dir* ialah share itu, dan yang mengikutinya ialah direktori di dalamnya: `public/docs`. Jika dibiarkan kosong, panel menyenaraikan share pelayan.

Kata laluan diminta apabila pelayan memerlukannya, dan boleh disimpan dalam keyring desktop. Tanpa *Login*, Navigator bersambung sebagai tetamu, atau dengan tiket Kerberos yang sudah anda miliki.

Dari baris arahan: `nav smb://user@server/share/dir`.

## Apa yang berfungsi

Menyenaraikan, memapar, menyunting, menyalin masuk dan keluar, membuat direktori, menamakan semula dan memadam berfungsi seperti pada cakera. Kebenaran Windows tidak ditunjukkan atau diubah.
