# Bekerja sebagai root

Apabila satu langkah pada cakera anda ditolak kerana anda tiada kebenaran, Navigator boleh melakukannya semula
sebagai root. Ia meminta kata laluan anda melalui `sudo`, atau membiarkan `pkexec` memintanya. Kata laluan tidak
disimpan, tetapi akses root kekal terbuka selama beberapa minit selepas langkah terakhirnya, dan ditutup apabila
Navigator keluar.

## Soalan Sebagai root

Apabila menyalin, mengalihkan, memadam, menamakan semula, mencipta direktori atau pautan, menukar atribut,
menyimpan dalam editor atau membaca fail ditolak, mesej itu menawarkan *Sebagai root*: di sebelah *Langkau* dan
*Batal* apabila ada lebih banyak fail untuk diteruskan, seperti dalam menyalin atau memadam, dan di sebelah *Batal*
sahaja jika tidak. Pilihnya, berikan kata laluan anda, dan langkah itu dilakukan semula sebagai root -- begitu juga
setiap langkah berikutnya dalam operasi yang sama, tanpa bertanya lagi.

Memasuki direktori yang tidak boleh anda baca mengemukakan soalan yang sama. Apabila dijawab, panel menyenaraikan
direktori itu sebagai root: laluannya dipaparkan sebagai `root:///path`, dan menyalin, memadam, melihat,
menyunting dan selebihnya berfungsi di sana seperti di tempat lain. Arahan yang akan dijalankan sebagai anda dan
bukan sebagai root, seperti *Ke panel* dan *Paparkan pautan keras*, dikelabukan di sana. Naik ke direktori yang
boleh anda baca membawa panel kembali ke cakera.

## Akses root

*Utiliti > Naikkan akses root* meminta kata laluan sekali dan mengekalkan akses root terbuka: selagi ia tidak
ditutup, direktori yang tidak boleh anda baca dibuka sebagai root tanpa bertanya, dan [konsol](console.md)
menjalankan shell root yang mengikut panel. Semasa ia terbuka, *ROOT* dipaparkan pada bar menu di sebelah jam, dan
pada bar kekunci apabila bar menu disembunyikan atau konsol sedang dipaparkan.

*Utiliti > Tutup akses root* -- item yang sama, dinamakan semula semasa akses root terbuka -- atau klik pada *ROOT*
menutupnya: panel yang menyemak imbas sebagai root kembali ke cakera, dan konsol kembali ke shell anda sendiri.

Akses root juga ditutup dengan sendirinya selepas tidak digunakan seketika, dan sentiasa apabila Navigator keluar.

## Tetapan

Pada halaman [Sistem](settings.md#sistem) dalam tetapan:

- *Akses root* memilih cara menjadi root: *automatik* menggunakan `sudo`, jika tidak `pkexec`; *sudo* dan *pkexec*
  menggunakan yang satu itu; *Tiada tawaran* mematikannya. Dengan *Tiada tawaran*, atau tanpa kedua-dua program
  dipasang, tiada apa yang menawarkan *Sebagai root*.
- *Root tetap terbuka* ialah bilangan minit akses root kekal terbuka selepas langkah terakhirnya. Dengan `0` ia
  ditutup sebaik sahaja setiap operasi tamat.

Jika Navigator sudah dijalankan sebagai root, tiada apa yang ditawarkan: setiap langkah ialah milik root.
