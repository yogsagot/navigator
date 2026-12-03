# Bekerja sebagai root

Bila suatu langkah pada disk Anda ditolak karena Anda tidak memiliki izin, Navigator dapat melakukannya lagi
sebagai root. Navigator meminta kata sandi Anda melalui `sudo`, atau membiarkan `pkexec` yang memintanya. Kata sandi
tidak disimpan, tetapi akses root tetap terbuka selama beberapa menit setelah langkah terakhirnya, dan ditutup saat
Navigator keluar.

## Pertanyaan Sebagai root

Bila penyalinan, pemindahan, penghapusan, penggantian nama, pembuatan direktori atau tautan, pengubahan atribut,
penyimpanan di penyunting, atau pembacaan berkas ditolak, pesannya menawarkan *Sebagai root*: di samping *Lewati*
dan *Batal* bila masih ada berkas lain untuk dilanjutkan, seperti saat menyalin atau menghapus, dan di samping
*Batal* saja dalam kasus lain. Pilihlah, berikan kata sandi Anda, dan langkah itu dilakukan lagi sebagai root --
begitu pula setiap langkah berikutnya dari operasi yang sama, tanpa bertanya lagi.

Masuk ke direktori yang tidak boleh Anda baca mengajukan pertanyaan yang sama. Bila dijawab, panel mendaftar
direktori itu sebagai root: jalurnya ditampilkan sebagai `root:///path`, dan menyalin, menghapus, melihat,
menyunting, dan lainnya bekerja di sana seperti di tempat lain. Perintah yang akan berjalan sebagai Anda dan bukan
sebagai root, seperti *Ke panel* dan *Tampilkan tautan keras*, tampil kelabu di sana. Naik ke direktori yang boleh
Anda baca mengembalikan panel ke disk.

## Akses root

*Utilitas > Naikkan akses root* meminta kata sandi sekali dan menjaga akses root tetap terbuka: sampai ditutup,
direktori yang tidak boleh Anda baca dibuka sebagai root tanpa bertanya, dan [konsol](console.md) menjalankan shell
root yang mengikuti panel. Selama akses terbuka, *ROOT* ditampilkan di bilah menu di samping jam, dan di bilah
tombol bila bilah menu disembunyikan atau konsol sedang ditampilkan.

*Utilitas > Tutup akses root* -- butir yang sama, yang berganti nama selama akses root terbuka -- atau klik pada
*ROOT* menutupnya: panel yang sedang menjelajah sebagai root kembali ke disk, dan konsol kembali ke shell Anda
sendiri.

Akses root juga tertutup dengan sendirinya setelah beberapa waktu tidak digunakan, dan selalu saat Navigator
keluar.

## Pengaturan

Di halaman [Sistem](settings.md#sistem) pada pengaturan:

- *Akses root* memilih cara menjadi root: *Otomatis* memakai `sudo`, bila tidak ada, `pkexec`; *sudo* dan *pkexec*
  memakai program itu; *Tak ditawarkan* mematikannya. Dengan *Tak ditawarkan*, atau bila kedua program tidak
  terpasang, tidak ada yang menawarkan *Sebagai root*.
- *Root tetap terbuka* adalah berapa menit akses root tetap terbuka setelah langkah terakhirnya. Dengan `0` akses
  itu ditutup segera setelah setiap operasi selesai.

Bila Navigator sudah dijalankan sebagai root, tidak ada yang ditawarkan: setiap langkah adalah langkah root.
