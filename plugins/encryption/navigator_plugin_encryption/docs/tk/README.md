# Şifrlemek

*Faýl > Kodirowka > Şifrlemek* faýllary GnuPG (`gpg`) ýa-da `age` bilen şifrleýär we şifrini açýar. Gurnalmadyk programma çalaryp görkezilýär.

![Faýllary şifrlemek gutusy: programma, parol sözlemi ýa-da alyjylaryň açarlary we iki parametr](shots/encryption.svg)

*Şifrlemek* bellenen faýllarda we bellenen bukjanyň içindäkilerde işleýär. Her faýl öz ýanynda `NAME.gpg` ýa-da `NAME.age` bolup ýazylýar.

- *Programma* *GnuPG (gpg)* ýa-da *age*.
- *Şifrlemek usuly*: ikiýaly ýazylýan *Parol sözlemi* ýa-da *Alyjylaryň açarlary*. Alyjylar boşluklar bilen bölünýär: gpg üçin açar ID-leri ýa-da barmak yzlary, age üçin açarlar ýa-da açar faýllary. *Açarlar...* gpg-niň açarlaryndan saýlaýar.
- *ASCII tekst* şifrlenen faýllary tekst edip ýazýar; gpg olary `NAME.asc` diýip atlandyrýar.
- *Asyl nusgalary pozmak* şifrlenen nusga ýazylandan soň her faýly aýyrýar.

*Şifri açmak* bellenen şifrlenen faýllarda ýa-da kursordaky faýlda işleýär we her birini giňeltmesiz adyň astynda ýanyna ýazýar. Parol sözlemi diňe faýl talap edende we hemmesi üçin bir gezek soralýar.
