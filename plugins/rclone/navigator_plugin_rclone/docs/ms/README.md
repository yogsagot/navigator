# rclone

Pemalam rclone membuka mana-mana remote yang dikenali oleh `rclone` dalam panel — Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, pelayan WebDAV dan kira-kira tujuh puluh lagi: semak imbas, papar dan sunting fail, dan salinnya masuk dan keluar dengan `F5`. Ia memerlukan arahan `rclone`; tanpanya entrinya dikelabukan.

## Membuka remote

`Utiliti > Pautan > Remote rclone...` (atau *Remote rclone* di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`) membuka pengurus pautan seperti protokol yang lain (halaman bantuan *Sambungan*). Di bawah pautan yang anda simpan, ia menyenaraikan setiap remote yang telah disediakan oleh `rclone config`, dengan jenisnya; pilih satu dan *Sambungkan*. `Ctrl+R` membaca senarai itu semula.

- *Remote* ialah nama remote, tepat seperti yang dinamakan oleh `rclone config`.
- *Direktori* ialah tempat panel bermula; kosong bermaksud akar remote.
- *Konfigurasi...* menjalankan `rclone config` dalam tetingkap, untuk menyediakan remote, mengubahnya atau membuangnya.

Konfigurasi rclone yang disimpan dalam bentuk tersulit meminta kata laluannya sekali, dan kata laluan itu boleh disimpan dalam keyring desktop.

Dari baris arahan: `nav rclone://REMOTE/dir`.

## Apa yang berfungsi

Menyenaraikan, memapar, menyunting, menyalin masuk dan keluar, membuat direktori, menamakan semula dan memadam berfungsi seperti pada cakera, setakat yang dibenarkan oleh perkhidmatan: pada remote yang tidak dapat menamakan semula direktori, direktori itu disalin dan yang asal dipadam.
