# Tempat selain disk

Panel dapat menampilkan lebih dari sekadar direktori di disk Anda. Di mana pun panel berada, berkas dilihat,
disunting, disalin, dan dihapus dengan cara yang sama.

## Arsip

`Enter` pada sebuah arsip, seperti berkas zip atau tar, masuk ke dalamnya seolah-olah arsip itu direktori. Salin
berkas keluar darinya, atau ke dalamnya, dengan `F5`. [Arsip](archives.md) membahas pembuatan dan pengekstrakan.

## Server, kontainer, dan perangkat

*Utilitas > Tautan* membuka panel di mesin atau layanan lain. Setiap entri menyimpan daftar koneksi yang pernah
Anda buat, untuk tersambung lagi; [Koneksi](connections.md) menjelaskan kotaknya.

| Entri | Yang dijangkaunya |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Server melalui SSH |
| *FTP* | Server FTP atau FTPS |
| *SMB* | Share Windows |
| *S3* | Bucket di S3 atau layanan yang kompatibel |
| *Kontainer Docker*, *Kontainer Podman* | Berkas di dalam kontainer yang sedang berjalan |
| *Perangkat Android* | Ponsel atau tablet, melalui `adb` |
| *Remote rclone* | Remote apa pun yang diatur di `rclone`, seperti Google Drive atau Dropbox |
| *Tautan GVfs/KIO* | Apa pun yang dapat dijangkau desktop, seperti ponsel melalui MTP atau server WebDAV |

Sebuah entri ditampilkan kelabu jika program yang diperlukannya tidak terpasang; keterangan alatnya menyebutkan
program itu.

Anda juga dapat mengetikkan alamat di tempat yang meminta direktori, seperti `sftp://user@host/dir` atau
`smb://host/share`.

*Utilitas > Shell jarak jauh* membuka shell di server, di dalam kontainer, atau di perangkat. *Utilitas >
Putuskan*, `Alt+H`, menutup koneksi; panel yang sedang menampilkannya kembali ke disk.

## Volume

*Disk > Volume* mendaftar disk dan media lepasan, serta memasang, melepas, dan mengeluarkannya.

![Jendela Volume: tiga volume dengan jenisnya, seberapa penuh, serta ruang kosong dan ukurannya](shots/volumes.svg)

### Image disk

`Enter` pada image disk, berkas `.iso` atau `.img`, atau *Disk > Pasang image* dengan kursor berada di atasnya,
memasangnya sebagai hanya-baca dan membukanya di panel. *Disk > Lepas image*, di dalam image atau di atasnya,
melepasnya lagi dan membawa panel yang berada di dalamnya kembali ke berkas image. Ini memerlukan udisks2, yang
dijalankan sebagian besar desktop; *ENTER memasang image disk* di halaman [Panel berkas](settings.md#panel-berkas)
di pengaturan mematikan peran `Enter` dalam hal ini.

## Tempat Sampah

![Tempat Sampah di sebuah panel: satu direktori dan empat berkas yang telah dihapus, serta asal berkas di bawah kursor dan kapan berkas itu dihapus](shots/trash.svg)

`F8` memindahkan berkas di disk ke Tempat Sampah alih-alih menghapusnya jika *F8 memindah ke Tempat Sampah*
dicentang di halaman [Panel berkas](settings.md#panel-berkas) di pengaturan. Kotak [Hapus](file-operations.md#menghapus)
lalu memiliki *Pindahkan ke Tempat Sampah* yang dicentang; hapus centangnya untuk menghapus berkas secara
permanen. [Urungkan](file-operations.md#urungkan), `Ctrl+Z`, mengembalikan pemindahan terakhir ke Tempat Sampah.

*Disk > Tempat Sampah*, atau klik ganda pada tempat sampah, menampilkan berkas di Tempat Sampah di panel aktif.
Baris di bawah panel menyebutkan dari mana berkas di bawah kursor berasal dan kapan berkas itu dihapus.

- *Berkas > Pulihkan dari Tempat Sampah* mengembalikan berkas yang dipilih ke tempat asalnya.
- `F8` di sana menghapusnya secara permanen.
- `F5` menyalinnya keluar, seperti dari direktori mana pun.

*Disk > Kosongkan Tempat Sampah* menghapus segala isi Tempat Sampah secara permanen, setelah bertanya.

## Markah

`Alt+F1` dan `Alt+F2` membuka daftar direktori bermarkah untuk panel kiri dan kanan, dan `Alt+C` untuk panel
aktif. [Markah](bookmarks.md) memuat tombol-tombol daftar itu.
