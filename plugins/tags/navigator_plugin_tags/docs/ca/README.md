# Etiquetes

El connector d'etiquetes us permet etiquetar fitxers i directoris amb paraules vostres («feina», «factures», «per
llegir») i tornar-los a trobar per etiqueta. Les etiquetes són les que fa servir el Dolphin de KDE: es desen amb cada
fitxer en el seu atribut estès `user.xdg.tags`, de manera que una etiqueta posada al Navigator es veu al Dolphin i a
l'inrevés, i viatgen amb el fitxer quan es copia o es mou dins del mateix tipus de disc.

## Veure les etiquetes

- Un nom etiquetat porta un `•` al darrere als plafons.
- El quadre *Configuració de columnes* (`Alt+K`) té una columna *Etiquetes* per a la vista detallada, desactivada al
  principi, que mostra les etiquetes de cada fitxer.
- `Alt+B` (ordre) té *per etiquetes*: primer els fitxers etiquetats, agrupats per les seves etiquetes, i els no
  etiquetats al final.

## Etiquetar

Seleccioneu els fitxers (o poseu el cursor sobre un) i trieu `Utilitats > Connectors > Etiquetes > Etiqueta...`, o
*Etiquetes...* al menú contextual del plafó (sota *Connectors*). El quadre mostra les etiquetes que tots els fitxers
comparteixen, separades per comes. Canvieu-les i premeu `Enter`:

- una etiqueta que afegiu s'afegeix a cada fitxer seleccionat;
- una etiqueta que traieu es treu de cada fitxer seleccionat;
- les altres etiquetes de cada fitxer no es toquen.

Si buideu la línia, es treuen les etiquetes compartides. Una etiqueta no pot contenir cap coma.

Les etiquetes s'escriuen com els atributs dels fitxers (`Alt+E`), de manera que un connector que protegeixi els vostres
fitxers ho pot refusar, i s'ofereix *Com a root* on no teniu permís. `Fitxer > Desfés` (`Ctrl+Z`) torna les etiquetes
a com eren.

## Cercar per etiqueta

`Utilitats > Connectors > Etiquetes > Cerca per etiqueta...` demana una etiqueta i llista tots els fitxers i
directoris sota el directori del plafó que la tenen, sense distingir majúscules i minúscules (`Red` troba `red`). La
llista és un llistat de cerca: treballeu amb els fitxers com en qualsevol plafó, i `..` us torna enrere.

## On funcionen les etiquetes

Només en fitxers del disc d'aquest ordinador, i només on el sistema de fitxers desa atributs estesos. Els sistemes de
fitxers habituals de Linux ho fan (ext4, Btrfs, XFS, i tmpfs en nuclis recents); les unitats FAT i exFAT no, i algunes
comparticions de xarxa tampoc. Un fitxer allà senzillament no té etiquetes. Els arxius i els plafons remots tampoc no
en tenen.
