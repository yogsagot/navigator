# Cron

Plugin cron menampilkan semua yang berjalan menurut jadwal di komputer ini dalam satu jendela: crontab Anda sendiri, crontab sistem (`/etc/crontab` dan `/etc/cron.d`), dan timer systemd, baik milik sistem maupun milik Anda sendiri.

## Jendela

`Utilitas > Plugin > Tugas cron dan timer...` membukanya. Setiap baris adalah sebuah tugas atau timer, yang berikutnya berjalan ada di atas:

| Kolom | Apa yang ditampilkan |
|---|---|
| *Berikutnya* | Kapan berjalan berikutnya, dihitung dari jadwal (untuk timer, menurut systemd); `@reboot` untuk tugas yang berjalan saat sistem dinyalakan |
| *Jadwal* | Jadwal cron (`*/15 * * * *`, `@daily`), atau *timer* |
| *Pengguna* | Sebagai siapa tugas itu berjalan |
| *Dari* | `crontab` untuk milik Anda, nama berkas sistem, atau unit timer (*(milik Anda)* untuk milik Anda sendiri) |
| *Perintah* | Apa yang berjalan, atau layanan yang dimulai oleh timer |

Tooltip sebuah baris memberi tahu kapan timer terakhir berjalan, dan di baris mana dari berkas mana sebuah tugas berada. Tugas yang tidak akan berjalan lagi menurut jadwalnya tampil redup. `Ctrl+R` membaca semuanya lagi.

## Tombol

| Tombol | Fungsinya |
|---|---|
| `F4`, `Enter` | *Edit*: crontab Anda, atau berkas sistem tempat tugas itu berada, di editor Navigator |
| `Ins` | *Baru*: crontab Anda di editor, dengan satu baris yang menjelaskan cara menulis tugas |
| `F3` | *Log*: jurnal layanan sebuah timer, diikuti di penampil (cron menulis keluaran tugasnya ke log sistem, atau mengirimkannya lewat surel) |
| `F5` | *Jalankan sekarang*: layanan sebuah timer dimulai sekarang; perintah tugas cron diletakkan di baris perintah agar Anda baca dan jalankan |

## Menyunting crontab Anda

`F4` pada salah satu tugas Anda (atau `Ins`) membuka crontab Anda di editor. Saat Anda menyimpannya (`F2`), crontab dipasang dengan `crontab`, dan jendela membacanya lagi. Bila cron menolaknya -- ada kesalahan dalam jadwal --, apa yang dikatakan cron ditampilkan dan tidak ada yang berubah: perbaiki barisnya dan simpan lagi.

Crontab sistem dibuka apa adanya; menyimpannya memerlukan root, yang ditawarkan oleh editor (*Sebagai root*). Timer adalah unit systemd: sunting di `Utilitas > Plugin > Layanan` (`F4`).
