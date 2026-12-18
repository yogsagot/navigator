# Eines PDF

Les eines PDF treballen sobre els fitxers PDF seleccionats al plafó: els marcats, o el que hi ha sota el cursor. Són a `Utilitats > Connectors > Eines PDF`; *Gira les pàgines* i *Extreu pàgines* també són al menú contextual d'un PDF (sota *Connectors*).

Cada fitxer nou es crea al costat de l'original, al mateix directori, i mai no se sobreescriu un fitxer existent: a un nom ja ocupat se li afegeix un número, com a `merged (2).pdf`. L'única excepció és *Gira les pàgines* amb *Reemplaça l'original*. Un fitxer s'escriu sencer o no s'escriu gens, i una operació llarga mostra el seu progrés i es pot aturar.

## Combina

`Combina...` posa les pàgines dels PDF seleccionats (dos o més) una darrere l'altra en un fitxer nou. El quadre els llista en l'ordre en què seguiran les seves pàgines: moveu-ne un amb *Puja* i *Baixa*, i doneu un nom al fitxer nou (`merged.pdf` al principi).

## Divideix en pàgines

Cada pàgina de cada PDF seleccionat esdevé un fitxer propi: `report.pdf` dona `report-001.pdf`, `report-002.pdf` i així successivament.

## Extreu pàgines

Demana quines pàgines i després les escriu, en l'ordre indicat, en un fitxer nou que porta el seu nom: `report-p1-3,5.pdf`. Les pàgines s'escriuen com en un diàleg d'impressió: `1-3, 5, 8-` són les pàgines de l'1 al 3, la pàgina 5 i de la pàgina 8 fins al final; `3,1` posa la pàgina 3 abans de la pàgina 1.

## Gira les pàgines

Demana quines pàgines (totes al principi) i cap a on: 90 graus cap a la dreta, 180 graus o 90 graus cap a l'esquerra. El resultat va a `report-rotated.pdf` o, amb *Reemplaça l'original*, damunt del mateix fitxer.

## Xifra i desxifra

`Xifra...` demana una contrasenya dues vegades i escriu `report-encrypted.pdf`, que demana aquesta contrasenya quan s'obre. Fa servir AES-256 quan el paquet de Python `cryptography` és instal·lat; sense ell, es fa servir el RC4, més feble, i se us n'avisa.

`Desxifra...` demana la contrasenya dels PDF xifrats seleccionats i escriu `report-decrypted.pdf` sense contrasenya.

Un PDF que necessita contrasenya no es pot combinar, dividir, girar ni se'n poden extreure pàgines: desxifreu-lo primer.
