# Pakej

Pemalam packages memberitahu anda pakej terpasang mana yang menjadi asal sesuatu fail, dan membolehkan anda melayari
apa yang dipasang oleh setiap pakej. Ia membaca pangkalan data pakej sistem itu sendiri: milik dpkg pada Debian dan
Ubuntu, milik pacman pada Arch, milik rpm pada Fedora dan openSUSE.

## Lajur Pakej

Kotak *Tetapan Lajur* (`Alt+K`) mempunyai lajur *Pakej* untuk paparan terperinci, dimatikan pada mulanya: pakej yang
memasang setiap fail. Fail yang tidak dipasang oleh mana-mana pakej, dan direktori yang dikongsi oleh beberapa pakej,
tidak menunjukkan apa-apa. `Alt+B` (susunan) mempunyai *mengikut pakej*.

Kali pertama lajur itu dipaparkan, pangkalan data pakej dibaca di latar belakang, yang mengambil masa beberapa saat
pada sistem yang mempunyai banyak pakej; lajur diisi apabila ia selesai. Ia dibaca semula hanya selepas pakej dipasang
atau dibuang.

## Pakej fail ini

*Pakej fail ini* dalam menu klik kanan sesuatu fail (di bawah *Pemalam*) menyatakan pakej mana yang memasangnya,
bersama versinya, dan menawarkan untuk menyenaraikan semua fail pakej itu sebagai senarai carian, untuk dilihat atau
disalin; `..` kembali ke direktori.

Pada sistem yang `/bin` ialah pautan ke `/usr/bin`, sesuatu fail ditemui tidak kira laluan mana antara kedua-duanya
yang disenaraikan oleh pakejnya.

## Pakej yang dipasang

`Utiliti > Pautan > Pakej dipasang...`, atau alamat `pkg:///`, membuka panel bagi setiap pakej yang dipasang, bersama
saiz terpasangnya. Di dalam sesuatu pakej terdapat fail yang dipasangnya, dalam direktori masing-masing, seperti
keadaannya pada cakera sekarang: `F3` melihat satu daripadanya dan `F5` menyalinnya keluar. Tiada apa-apa yang boleh
diubah di situ.

Dalam panel itu, *Pergi ke fail pada cakera* dalam menu klik kanan (di bawah *Pemalam*) membawa panel ke tempat fail
itu sebenarnya berada.
