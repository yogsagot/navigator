# Cron

Pemalam cron memaparkan semua yang berjalan mengikut jadual pada komputer ini dalam satu tetingkap: crontab anda
sendiri, crontab sistem (`/etc/crontab` dan `/etc/cron.d`), dan pemasa systemd, milik sistem dan milik anda sendiri.

## Tetingkap

`Utiliti > Pemalam > Tugas cron dan pemasa...` membukanya. Setiap baris ialah satu tugas atau satu pemasa, dengan yang
akan berjalan paling awal di atas:

| Lajur | Apa yang dipaparkan |
|---|---|
| *Berikutnya* | Bila ia akan berjalan seterusnya, dikira daripada jadual (bagi pemasa, seperti yang dinyatakan oleh systemd); `@reboot` bagi tugas yang berjalan semasa permulaan |
| *Jadual* | Jadual cron (`*/15 * * * *`, `@daily`), atau *pemasa* |
| *Pengguna* | Sebagai siapa ia berjalan |
| *Daripada* | `crontab` bagi milik anda, nama fail sistem, atau unit pemasa (*(milik anda)* bagi milik anda sendiri) |
| *Arahan* | Apa yang berjalan, atau perkhidmatan yang dimulakan oleh pemasa |

Petua alat sesebuah baris menyatakan bila pemasa kali terakhir berjalan, dan pada baris mana dalam fail mana sesuatu
tugas berada. Tugas yang tidak akan berjalan lagi mengikut jadualnya dimalapkan. `Ctrl+R` membaca semuanya semula.

## Kekunci

| Kekunci | Fungsi |
|---|---|
| `F4`, `Enter` | *Sunting*: crontab anda, atau fail sistem tempat tugas itu berada, dalam editor Navigator |
| `Ins` | *Baharu*: crontab anda dalam editor, dengan satu baris yang menerangkan cara menulis tugas |
| `F3` | *Log*: jurnal perkhidmatan pemasa, diikuti dalam pemapar (cron menulis output tugasnya ke log sistem, atau menghantarnya melalui mel) |
| `F5` | *Jalankan sekarang*: perkhidmatan pemasa dimulakan sekarang; arahan tugas cron diletakkan pada baris arahan untuk anda baca dan jalankan |

## Menyunting crontab anda

`F4` pada salah satu tugas anda (atau `Ins`) membuka crontab anda dalam editor. Apabila anda menyimpannya (`F2`), ia
dipasang dengan `crontab`, dan tetingkap membacanya semula. Jika cron menolaknya -- kesilapan dalam sesuatu jadual --
apa yang dikatakan oleh cron dipaparkan dan tiada apa-apa berubah: betulkan baris itu dan simpan semula.

Crontab sistem dibuka seadanya; menyimpannya memerlukan root, yang ditawarkan oleh editor (*Sebagai root*). Pemasa
ialah unit systemd: suntingnya dalam `Utiliti > Pemalam > Perkhidmatan` (`F4`).
