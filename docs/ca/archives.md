# Arxius

Navigator mostra un arxiu com un directori: `Enter` sobre un fitxer zip o tar hi entra, i els fitxers que conté es
poden veure i copiar cap a fora com qualssevol altres. Aquesta pàgina tracta d'obrir, crear i desempaquetar arxius.

## Obrir un arxiu

![Un fitxer zip obert en un plafó en la vista detallada: els seus directoris i fitxers amb la mida, la mida empaquetada, la proporció i la data, i la mida empaquetada i la proporció del fitxer que hi ha sota el cursor](shots/open-archive.svg)

`Enter` o `Ctrl+PgDn` sobre un arxiu hi entra; `..` a la part de dalt en torna a sortir. `Enter` reconeix un arxiu pel
seu nom: `.zip`, `.tar.gz`, `.7z`, `.deb` i similars. *Fitxer > Arxiu > Obre l'arxiu*, o `Ctrl+PgDn`, obre el fitxer
que hi ha sota el cursor com a arxiu sigui quin sigui el seu nom, que és la manera de mirar dins d'una biblioteca
estàtica (`.a`), o d'una AppImage, que `Enter` executaria. Si *RETORN obre arxius* no és marcat a la pàgina [Plafons
de fitxers](settings.md#plafons-de-fitxers) de la configuració, només ho fa `Ctrl+PgDn`.

A dins, `F5` copia fitxers cap a fora. On el format es pot canviar, `F8` suprimeix fitxers i també se'n poden copiar
a dins. La vista detallada mostra la mida empaquetada de cada fitxer i quant s'ha comprimit.

| Format | Què necessita | Es pot canviar |
|---|---|---|
| ZIP, TAR, i TAR empaquetat amb gzip, bzip2 o xz | Res | Sí |
| Un sol fitxer empaquetat amb gzip, bzip2, xz o lzma | Res | Només aquell fitxer |
| TAR o un sol fitxer empaquetat amb zstd | El programa `zstd`, abans de Python 3.14 | Sí; un sol fitxer, només aquell fitxer |
| 7Z | 7-Zip (`7z`, `7zz` o `7za`) | Sí |
| RAR | `unrar`, o el `7z` o `7zz` de 7-Zip | Només amb el `rar` de RARLAB |
| Paquets Debian i RPM, CPIO, biblioteques estàtiques (`.a`) | Res | No |
| Imatges SquashFS i AppImages | `unsquashfs`, de squashfs-tools | No |

Quan falta un programa, `Enter` diu quin cal instal·lar en lloc d'executar el fitxer. Un arxiu amb contrasenya la
demana.

## Provar un arxiu

*Fitxer > Arxiu > Prova l'arxiu*, dins d'un arxiu, llegeix els fitxers seleccionats i en comprova cadascun, o tot
l'arxiu quan el cursor és sobre `..` i no hi ha res de marcat. Un fitxer que no passa la comprovació és anomenat.
*Només prova* al quadre [Extreu fitxers](#extreure-fitxers) fa el mateix des de fora.

## Crear un arxiu

`Shift+F1`, o *Fitxer > Arxiu > Crea un arxiu*, empaqueta la selecció en un arxiu nou.

![El quadre Crea un arxiu: el nom de l'arxiu, el seu tipus, la compressió i tres opcions](shots/create-archive.svg)

- *Arxiva a* és el nom de l'arxiu. La línia s'obre amb el directori de l'altre plafó; un nom sense directori crea
  l'arxiu al directori actual. *Arbre* tria el directori en un arbre. Si l'arxiu ja hi és, se us pregunta si hi
  voleu afegir o substituir-lo.
- *Tipus d'arxiu* tria el format. La terminació del nom segueix el tipus, i escriure una terminació tria el tipus. Un
  tipus que necessita un programa que no teniu instal·lat apareix en gris, i la línia de sobre dels botons diu quin.
- *Compressió* canvia temps per mida, de *Cap* a *Ultra*. Els nivells que un format no té apareixen en gris; un TAR
  senzill no en té cap.
- *Contrasenya* xifra l'arxiu. Està disponible per a ZIP i 7Z quan 7-Zip és instal·lat, i per a RAR. Se us demana
  que l'escriviu una segona vegada.

Opcions:

- *Desa els camins* manté els directoris de cada fitxer dins de l'arxiu, no només el seu nom.
- *Mou els fitxers* suprimeix els fitxers un cop són a l'arxiu.
- *Segueix enllaços* empaqueta allò a què apunta un enllaç, no l'enllaç mateix.

## Extreure fitxers

![El quadre Extreu fitxers: on extreure, Extreu amb camins marcat, Només prova, i els botons OK, Cancel·la, Arbre i Ajuda](shots/extract.svg)

`Shift+F2` sobre un arxiu, o *Fitxer > Arxiu > Extreu l'arxiu*, el desempaqueta al directori que anomeneu. Dins d'un
arxiu, *Extreu a* desempaqueta la selecció.

- *Extreu amb camins* crea els directoris de l'arxiu. Sense aquesta opció, tots els fitxers van directament al
  directori de destinació.
- *Només prova* comprova que l'arxiu no tingui errors i no escriu res.

*Arbre* tria el directori de destinació en un arbre.
