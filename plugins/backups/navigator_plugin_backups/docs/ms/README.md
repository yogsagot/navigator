# Sandaran

Pemalam backups membuka repositori [restic](https://restic.net) dan [BorgBackup](https://www.borgbackup.org) dalam
panel. Snapshot sesebuah repositori disenaraikan sebagai direktori, dan di dalam setiap satu terdapat apa yang
disimpannya. `F3` memaparkan fail sebagaimana ia ketika itu, dan `F5` menyalin fail dan direktori keluar ke panel yang
satu lagi: anda boleh memulihkan hanya apa yang anda perlukan tanpa memulihkan seluruh snapshot. Tiada apa-apa dalam
repositori boleh diubah dari sini.

Pemalam menjalankan `restic` atau `borg` sendiri, jadi yang anda gunakan mesti dipasang. Arahan yang tiada
mengelabukan entri menunya, dan entri itu menyatakan apa yang perlu dipasang.

## Membuka repositori

- `Utiliti > Pautan > Repositori restic...` atau `Repositori borg...`, atau entri yang sama di bawah *Pautan* dalam
  senarai `Alt+F1`/`Alt+F2`. Taip repositori seperti anda memberikannya kepada alat itu: direktori seperti
  `/srv/backup`, atau yang jauh seperti `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` atau
  `ssh://ann@nas/./borg`.
- Pada direktori repositori dalam panel, menu klik kanan, *Pemalam > Buka sebagai repositori sandaran*.

`Alt+H` (Putuskan) menutupnya, seperti mana-mana pautan.

## Apa yang dipaparkan

| Di mana | Apa |
|---|---|
| Akar | restic: setiap snapshot, dinamakan mengikut bila ia diambil dan id pendeknya (`2026-12-08_101500_ab12cd34`). borg: setiap arkib di bawah namanya sendiri |
| Di dalam snapshot | Fail dan direktori yang disimpannya, dengan saiz, masa dan keizinannya; pautan menunjukkan ke mana ia menghala |

restic menyenaraikan satu direktori pada satu masa, jadi snapshot yang sangat besar pun dibuka dengan pantas. borg hanya
boleh menyenaraikan arkib secara keseluruhan, jadi langkah pertama ke dalam arkib borg membaca semua nama failnya
(sekali: senarai itu disimpan). Arkib yang besar boleh mengambil sedikit masa.

`F3` mengambil seluruh fail dahulu, kerana kedua-dua alat tidak boleh membaca sebahagian fail.

## Kata laluan

Apabila repositori disulitkan, Navigator meminta kata laluannya (borg memanggilnya frasa laluan), dan *Simpan di
keyring* menyimpannya dalam keyring desktop. Ia sampai kepada alat itu melalui persekitarannya (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), tidak sekali-kali pada baris arahan yang boleh dilihat oleh program lain.

Jika persekitaran anda sudah memberikan kata laluan kepada alat itu (`RESTIC_PASSWORD_FILE`,
`RESTIC_PASSWORD_COMMAND`, `BORG_PASSCOMMAND` dan seumpamanya), tiada apa-apa yang ditanya.

Pemalam membaca repositori restic tanpa menguncinya (`--no-lock`), jadi ia boleh menyemak imbas semasa sandaran sedang
berjalan. Untuk borg, baris arahan 1.x digunakan.
