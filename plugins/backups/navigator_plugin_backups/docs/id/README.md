# Cadangan

Plugin backups membuka repositori [restic](https://restic.net) dan [BorgBackup](https://www.borgbackup.org) di sebuah
panel. Snapshot sebuah repositori ditampilkan sebagai direktori, dan di dalam masing-masing ada apa yang disimpannya.
`F3` menampilkan berkas seperti keadaannya saat itu, dan `F5` menyalin berkas dan direktori keluar ke panel lain: Anda
dapat memulihkan hanya yang Anda perlukan tanpa memulihkan seluruh snapshot. Tidak ada yang dapat diubah di repositori
dari sini.

Plugin ini menjalankan `restic` atau `borg` sendiri, jadi yang Anda gunakan harus terpasang. Bila sebuah perintah tidak
ada, entri menunya menjadi abu-abu dan memberi tahu apa yang perlu dipasang.

## Membuka repositori

- `Utilitas > Tautan > Repositori restic...` atau `Repositori borg...`, atau entri yang sama di bawah *Tautan* dalam
  daftar `Alt+F1`/`Alt+F2`. Ketik repositori seperti Anda memberikannya ke alat itu: sebuah direktori seperti
  `/srv/backup`, atau yang jarak jauh seperti `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` atau
  `ssh://ann@nas/./borg`.
- Pada direktori sebuah repositori di panel, *Plugin > Buka sebagai repositori cadangan* di menu klik kanan.

`Alt+H` (Putuskan) menutupnya, seperti koneksi apa pun.

## Apa yang ditampilkan

| Di mana | Apa |
|---|---|
| Akar | restic: setiap snapshot, dinamai menurut waktu pengambilannya dan id pendeknya (`2026-12-08_101500_ab12cd34`). borg: setiap arsip dengan namanya sendiri |
| Di dalam snapshot | Berkas dan direktori yang disimpannya, dengan ukuran, waktu, dan izinnya; tautan menunjukkan ke mana tujuannya dulu |

restic menampilkan satu direktori sekali waktu, jadi snapshot yang sangat besar pun terbuka dengan cepat. borg hanya
dapat menampilkan arsip secara utuh, jadi langkah pertama ke dalam arsip borg membaca semua nama berkasnya (sekali saja:
daftarnya disimpan). Arsip yang besar bisa memakan waktu.

`F3` mengambil seluruh berkas lebih dulu, karena kedua alat itu tidak dapat membaca sebagian berkas saja.

## Kata sandi

Bila repositori terenkripsi, Navigator meminta kata sandinya (borg menyebutnya frasa sandi), dan *Simpan di keyring*
menyimpannya di keyring desktop. Kata sandi sampai ke alat melalui lingkungannya (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), tidak pernah di baris perintah yang dapat dilihat program lain.

Jika lingkungan Anda sudah memberi alat itu kata sandinya (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` dan sejenisnya), tidak ada yang ditanyakan.

Plugin ini membaca repositori restic tanpa menguncinya (`--no-lock`), jadi ia dapat menjelajah selagi pencadangan
berjalan. Untuk borg, yang dipakai adalah baris perintah 1.x.
