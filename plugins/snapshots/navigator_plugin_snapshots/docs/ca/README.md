# Instantànies

El connector Instantànies mostra versions anteriors d'un directori o d'un fitxer a partir de les instantànies que el
vostre sistema de fitxers ja conserva:

| Tipus | D'on provenen |
|---|---|
| snapper | Instantànies Btrfs fetes per snapper (openSUSE, Fedora i altres), amb les seves dates i descripcions |
| Timeshift | Les instantànies de Timeshift, en mode Btrfs i en mode rsync (també en un altre disc) |
| ZFS | Les instantànies d'un conjunt de dades ZFS |
| `.snapshot` | Les instantànies que ofereix un NetApp o un altre servidor de fitxers per NFS o SMB |

No es canvia res: les instantànies només es llegeixen, i recuperar alguna cosa és una còpia ordinària.

## Versions anteriors

`Disc > Connectors > Versions anteriors...` llista les instantànies que contenen el directori del plafó actiu, de la
més nova a la més antiga, per data, tipus, nom i descripció. Una instantània presa abans que existís el directori diu
*(no hi era llavors)*. Trieu-ne una: el plafó actiu va al directori tal com era en aquella instantània, i l'altre plafó
al directori tal com és ara. Per restaurar un fitxer, copieu-lo a l'altre costat amb `F5`.

Quan el plafó ja és dins d'una instantània, la llista comença amb *Versió actual*, que el torna al directori tal com és
ara.

## Compara amb instantània

`Disc > Connectors > Compara amb instantània...` demana una instantània de la mateixa manera, posa els plafons l'un al
costat de l'altre i obre la finestra *Sincronitza*: cada fitxer que difereix entre la instantània i ara, al llarg dels
dos arbres. La seva `F5` copia el costat triat a l'altre, com a `Compara directoris`.

## Versions d'un fitxer

*Versions d'aquest fitxer*, al menú contextual d'un fitxer (sota *Connectors*), llista la còpia d'aquest fitxer en cada
instantània que en té una, de la més nova a la més antiga. Les mides i les dates mostren quines són diferents. `F3` en
visualitza una, `F5` la copia de tornada i `..` torna al directori.

## Quan no es troba res

- El directori és en un sistema de fitxers sense instantànies (ext4, XFS sense instantànies LVM): no hi ha res a
  mostrar.
- Les instantànies pertanyen a root. A openSUSE, `/.snapshots` només el pot llegir root, i el connector ho diu en lloc
  de no trobar res. Executeu Navigator com a root, o permeteu que el vostre usuari llegeixi les instantànies, per
  veure-les.
- Les instantànies ZFS es llisten pel nom sense mirar-ne l'interior, de manera que una instantània presa abans que
  existís el directori només es descobreix quan l'obriu.
