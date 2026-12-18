# Direktori HTTP

Pemalam Direktori HTTP membuka senarai direktori pelayan web dalam panel: halaman yang dibuat oleh Apache, nginx, lighttpd, Caddy atau `python -m http.server` bagi sesebuah direktori, seperti cermin sesebuah distribusi, muat turun pelayan binaan atau folder kongsi rakan sekerja. Failnya disenaraikan seperti fail sesebuah direktori. `F3` memaparkan satu fail, `F5` menyalin fail keluar ke panel yang lain, dan `Enter` masuk ke dalam direktori.

## Membukanya

- `Utiliti > Pautan > Direktori HTTP...`, atau *Direktori HTTP...* di bawah *Pautan* dalam senarai `Alt+F1`/`Alt+F2`: taip alamatnya, seperti `https://mirror.example.org/pub/`.
- Dari baris arahan semasa bermula: `nav https://mirror.example.org/pub/`.

`Alt+H` (Putuskan) menutupnya, seperti mana-mana pautan.

## Apa yang ditunjukkan

Nama datang daripada pautan halaman itu: setiap pautan kepada sesuatu dalam direktori itu ialah satu entri, dan pautan yang berakhir dengan `/` ialah direktori. Pautan ke tempat lain, pautan isihan halaman itu dan direktori induknya ditinggalkan. Masa dan saiz ialah apa yang ditunjukkan oleh halaman itu. Banyak pelayan membundarkan saiz (`12K`), jadi saiz dalam panel mungkin anggaran; saiz yang digunakan semasa memapar atau menyalin ialah saiz tepat daripada pelayan.

`F3` membaca fail besar sebahagian demi sebahagian apabila pelayan membenarkannya, jadi fail besar dibuka serta-merta. Jika tidak, fail itu diambil sepenuhnya dahulu. Tiada apa-apa yang boleh ditulis: menyalin ke dalam panel, memadam, menamakan semula dan membuat direktori dikelabukan.

## Kata laluan

Pelayan yang meminta kata laluan memerlukan nama log masuk dalam alamat: `https://ann@files.example.org/private/`. Navigator kemudian meminta kata laluan, dan *Simpan di keyring* menyimpannya dalam keyring desktop. Ia dihantar kepada pelayan itu sahaja, dan tidak diteruskan ke mana-mana tempat pelayan itu mengubah hala.

Utamakan alamat `https://` untuk apa-apa yang memerlukan kata laluan: melalui `http://` kata laluan dihantar tanpa disulitkan.
