# Krüpteerimine

*Fail > Kodeering > Krüpteerimine* krüpteerib ja dekrüpteerib faile GnuPG-ga (`gpg`) või programmiga `age`.
Paigaldamata programm on hallina.

![Failide krüpteerimise aken: programm, parool või saajate võtmed ja kaks valikut](shots/encryption.svg)

*Krüpteeri* töötab märgitud failidega ja märgitud kataloogi kogu sisuga. Iga fail kirjutatakse selle enda kõrvale
nimega `NAME.gpg` või `NAME.age`.

- *Programm* on *GnuPG (gpg)* või *age*.
- *Meetod* on *Parool*, mis sisestatakse kaks korda, või *Saajate võtmed*. Saajad eraldatakse tühikutega: gpg puhul
  võtme ID-d või sõrmejäljed, age puhul võtmed või võtmefailid. *Võtmed...* valib gpg võtmete hulgast.
- *ASCII armor* kirjutab krüpteeritud failid tekstina; gpg nimetab need `NAME.asc`.
- *Kustuta originaalid* eemaldab iga faili pärast selle krüpteeritud koopia kirjutamist.

*Dekrüpteeri* töötab märgitud krüpteeritud failidega või kursori all oleva failiga ja kirjutab iga tagasi selle enda
kõrvale nimega ilma laiendita. Parooli küsitakse ainult siis, kui fail seda vajab, ja üks kord kõigi jaoks.
