# Penyulitan

*Fail > Pengekodan > Penyulitan* menyulitkan dan menyahsulitkan fail dengan GnuPG (`gpg`) atau `age`. Program yang
tidak dipasang dikelabukan.

![Kotak Sulitkan Fail: program, frasa laluan atau kunci penerima, dan dua pilihan](shots/encryption.svg)

*Sulitkan* berfungsi pada fail bertanda, dan segala isi dalam direktori bertanda. Setiap fail ditulis di
sebelahnya sebagai `NAMA.gpg` atau `NAMA.age`.

- *Program* ialah *GnuPG (gpg)* atau *age*.
- *Sulitkan untuk* *Frasa laluan*, ditaip dua kali, atau untuk *Kunci penerima*. Penerima dipisahkan dengan ruang:
  ID kunci atau cap jari bagi gpg, kunci atau fail kunci bagi age. *Kunci* memilih daripada kunci gpg.
- *ASCII armor* menulis fail tersulit sebagai teks; gpg menamakannya `NAMA.asc`.
- *Padam asalnya* membuang setiap fail selepas salinan tersulitnya ditulis.

*Nyahsulit* berfungsi pada fail tersulit yang bertanda, atau yang di bawah kursor, dan menulis setiap satu kembali
di sebelahnya dengan namanya tanpa akhiran. Frasa laluan hanya diminta apabila fail memerlukannya, dan sekali
sahaja untuk kesemuanya.
