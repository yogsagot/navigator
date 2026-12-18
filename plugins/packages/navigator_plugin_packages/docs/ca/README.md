# Paquets

El connector packages us diu de quin paquet instal·lat prové un fitxer i us permet explorar què ha instal·lat cada
paquet. Llegeix la base de dades de paquets del mateix sistema: la de dpkg a Debian i Ubuntu, la de pacman a Arch i la
de rpm a Fedora i openSUSE.

## La columna Paquet

El quadre *Configuració de columnes* (`Alt+K`) té una columna *Paquet* per a la vista detallada, desactivada al
principi: el paquet que va instal·lar cada fitxer. Els fitxers que no ha instal·lat cap paquet, i els directoris que
comparteixen diversos paquets, no mostren res. `Alt+B` (l'ordre del plafó) té *per paquet*.

La primera vegada que es mostra la columna, la base de dades de paquets es llegeix en segon pla, cosa que triga uns
quants segons en un sistema amb molts paquets; la columna s'omple quan ha acabat. Només es torna a llegir després
d'instal·lar o eliminar paquets.

## Paquet d'aquest fitxer

*Paquet d'aquest fitxer* al menú contextual d'un fitxer (sota *Connectors*) diu quin paquet el va instal·lar, amb la
seva versió, i ofereix llistar tots els fitxers d'aquell paquet com un llistat de cerca, per visualitzar-los o copiar-los;
`..` torna al directori.

En un sistema on `/bin` és un enllaç a `/usr/bin`, un fitxer es troba sigui quin sigui dels dos camins el que va indicar
el seu paquet.

## Paquets instal·lats

`Utilitats > Enllaç > Paquets instal·lats...`, o l'adreça `pkg:///`, obre un plafó amb tots els paquets instal·lats, amb
la seva mida instal·lada. Dins d'un paquet hi ha els fitxers que va instal·lar, als seus directoris, tal com són ara al
disc: `F3` en visualitza un i `F5` el copia cap a fora. No s'hi pot canviar res.

En aquest plafó, *Vés al fitxer al disc* al menú contextual (sota *Connectors*) porta el plafó al fitxer allà on és
realment.
