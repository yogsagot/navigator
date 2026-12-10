# Şifrələmə

*Fayl > Kodlaşdırma > Şifrələmə* faylları GnuPG (`gpg`) və ya `age` ilə şifrələyir və deşifrə edir. Quraşdırılmamış
proqram solğun göstərilir.

![Faylları şifrələ pəncərəsi: proqram, parol ifadəsi və ya alıcıların açarları və iki seçim](shots/encryption.svg)

*Şifrələ* işarələnmiş faylları və işarələnmiş qovluğun içindəki hər şeyi şifrələyir. Hər fayl öz yanında
`NAME.gpg` və ya `NAME.age` kimi yazılır.

- *Proqram* *GnuPG (gpg)* və ya *age*-dir.
- *Kimə şifrələ* iki dəfə yazılan *Parol ifadəsi*-nə və ya *Alıcıların açarları*-na. Alıcılar boşluqla ayrılır: gpg
  üçün açar ID-ləri və ya barmaq izləri, age üçün açarlar və ya açar faylları. *Açarlar...* gpg-nin açarlarından
  seçir.
- *ASCII zireh* şifrələnmiş faylları mətn kimi yazır; gpg onları `NAME.asc` adlandırır.
- *Orijinalları sil* şifrələnmiş nüsxə yazıldıqdan sonra hər faylı silir.

*Deşifrə et* işarələnmiş şifrələnmiş faylları və ya kursorun altındakıları emal edir və hər birini öz yanında
sonluqsuz adla geri yazır. Parol ifadəsi yalnız fayl tələb etdikdə və hamısı üçün bir dəfə soruşulur.
