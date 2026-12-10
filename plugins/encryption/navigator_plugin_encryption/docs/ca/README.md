# Xifratge

*Fitxer > Codificació > Xifratge* xifra i desxifra fitxers amb GnuPG (`gpg`) o `age`. Un programa que no és instal·lat
apareix en gris.

![El quadre Xifra fitxers: el programa, una frase de pas o les claus dels destinataris, i dues opcions](shots/encryption.svg)

*Xifra* actua sobre els fitxers marcats, i sobre tot el que hi ha dins d'un directori marcat. Cada fitxer s'escriu al
costat de si mateix com a `NAME.gpg` o `NAME.age`.

- *Programa* és *GnuPG (gpg)* o *age*.
- *Xifra per a* una *Frase de pas*, escrita dues vegades, o per a *Claus dels destinataris*. Els destinataris se
  separen amb espais: identificadors o empremtes de clau per a gpg, claus o fitxers de claus per a age. *Claus*
  tria entre les claus de gpg.
- *Cuirassa ASCII* escriu els fitxers xifrats com a text; gpg els anomena `NAME.asc`.
- *Suprimeix els originals* elimina cada fitxer un cop escrita la seva còpia xifrada.

*Desxifra* actua sobre els fitxers xifrats marcats, o sobre el que hi ha sota el cursor, i escriu cadascun de nou al
seu costat amb el seu nom sense la terminació. Només es demana una frase de pas quan un fitxer en necessita una, i
una sola vegada per a tots.
