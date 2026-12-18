# rclone

Plugin rclone membuka remote apa pun yang dikenal `rclone` di sebuah panel: Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, server WebDAV, dan sekitar tujuh puluh lainnya. Jelajahi, tampilkan dan sunting berkas, serta salin berkas masuk dan keluar dengan `F5`. Plugin ini memerlukan perintah `rclone`; tanpanya, entrinya berwarna abu-abu.

## Membuka remote

`Utilitas > Tautan > Remote rclone...` (atau *Remote rclone* di bawah *Tautan* dalam daftar `Alt+F1`/`Alt+F2`) membuka pengelola tautan seperti milik protokol lainnya (halaman *Koneksi* di Bantuan). Di bawah tautan Anda yang tersimpan, pengelola itu menampilkan setiap remote yang telah disiapkan oleh `rclone config`, beserta jenisnya; pilih salah satu lalu tekan *Sambungkan*. `Ctrl+R` membaca daftar itu lagi.

- *Remote* adalah nama remote, persis seperti yang diberikan `rclone config`.
- *Direktori* adalah tempat panel dimulai; kosong berarti root remote.
- *Konfigurasi...* menjalankan `rclone config` di sebuah jendela, untuk menyiapkan, mengubah, atau menghapus remote.

Konfigurasi rclone yang disimpan terenkripsi meminta kata sandinya sekali, dan kata sandi itu dapat disimpan di keyring desktop.

Dari baris perintah: `nav rclone://REMOTE/dir`.

## Apa yang berfungsi

Menampilkan daftar, menampilkan, menyunting, menyalin masuk dan keluar, membuat direktori, mengganti nama, dan menghapus berfungsi seperti di disk, sejauh yang diizinkan layanan: pada remote yang tidak dapat mengganti nama direktori, direktori itu disalin lalu yang asli dihapus.
