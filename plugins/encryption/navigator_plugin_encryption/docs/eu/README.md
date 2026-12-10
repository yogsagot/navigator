# Zifratzea

*Fitxategia > Kodeketa > Zifratzea* aukerak fitxategiak zifratzen eta deszifratzen ditu GnuPG-rekin (`gpg`) edo
`age`-rekin. Instalatu gabeko programa bat grisez agertzen da.

![Zifratu fitxategiak koadroa: programa, pasaesaldi bat edo hartzaileen gakoak, eta bi aukera](shots/encryption.svg)

*Zifratu* aukerak markatutako fitxategien eta markatutako karpeta baten barruko guztiaren gainean lan egiten du.
Fitxategi bakoitza bere ondoan idazten da `IZENA.gpg` edo `IZENA.age` gisa.

- *Programa* da *GnuPG (gpg)* edo *age*.
- *Nori zifratu*: *Pasaesaldia* bati, birritan idatzia, edo *Hartzaileen gakoak* aukerari. Hartzaileak zuriuneekin
  bereizten dira: gakoen IDak edo hatz-markak gpg-rentzat, gakoak edo gako-fitxategiak age-rentzat. *Gakoak...*
  aukerak gpg-ren gakoen artean hautatzen du.
- *ASCII armadura* aukerak zifratutako fitxategiak testu gisa idazten ditu; gpg-k `IZENA.asc` izena ematen die.
- *Ezabatu jatorrizkoak* aukerak fitxategi bakoitza kentzen du bere kopia zifratua idatzi ondoren.

*Deszifratu* aukerak markatutako fitxategi zifratuen gainean lan egiten du, edo kurtsorearen azpikoaren gainean, eta
bakoitza bere ondoan idazten du amaierarik gabeko izenarekin. Pasaesaldia fitxategi batek behar duenean bakarrik
eskatzen da, eta behin guztientzat.
