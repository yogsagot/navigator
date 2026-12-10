# Enkripsi

*Berkas > Enkode > Enkripsi* mengenkripsi dan mendekripsi berkas dengan GnuPG (`gpg`) atau `age`. Program yang
tidak terpasang tampil kelabu.

![Kotak Enkripsi Berkas: program, frasa sandi atau kunci penerima, dan dua opsi](shots/encryption.svg)

*Enkripsi* bekerja pada berkas bertanda, dan semua isi direktori bertanda. Setiap berkas ditulis di sampingnya
sebagai `NAME.gpg` atau `NAME.age`.

- *Program* adalah *GnuPG (gpg)* atau *age*.
- *Enkripsi untuk* sebuah *Frasa sandi*, yang diketik dua kali, atau untuk *Kunci penerima*. Penerima dipisahkan
  dengan spasi: ID kunci atau sidik jari untuk gpg, kunci atau berkas kunci untuk age. *Kunci* memilih dari kunci
  gpg.
- *ASCII armor* menulis berkas terenkripsi sebagai teks; gpg menamainya `NAME.asc`.
- *Hapus aslinya* menghapus setiap berkas setelah salinan terenkripsinya ditulis.

*Dekripsi* bekerja pada berkas terenkripsi yang bertanda, atau berkas di bawah kursor, dan menulis masing-masing
kembali di sampingnya dengan namanya tanpa akhiran. Frasa sandi hanya diminta bila sebuah berkas memerlukannya, dan
hanya sekali untuk semuanya.
