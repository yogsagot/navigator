# Llocs que no són el disc

Un plafó pot mostrar més que els directoris del vostre disc. Estigui on estigui, els fitxers es visualitzen, s'editen,
es copien i se suprimeixen de la mateixa manera.

## Arxius

`Enter` sobre un arxiu, com un fitxer zip o tar, hi entra com si fos un directori. Copieu-ne fitxers cap a fora, o hi
copieu fitxers cap a dins, amb `F5`. [Arxius](archives.md) tracta de crear i extreure.

## Servidors, contenidors i dispositius

*Utilitats > Enllaç* obre un plafó en una altra màquina o servei. Cada entrada conserva una llista de les connexions
que heu fet, per tornar-hi a connectar; [Connexions](connections.md) en descriu el quadre.

| Entrada | Què abasta |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Un servidor per SSH |
| *FTP* | Un servidor FTP o FTPS |
| *SMB* | Un recurs compartit de Windows |
| *S3* | Un bucket d'S3 o d'un servei compatible |
| *Contenidor Docker*, *Contenidor Podman* | Els fitxers dins d'un contenidor en execució |
| *Dispositiu Android* | Un telèfon o una tauleta, per `adb` |
| *Remot rclone* | Qualsevol remot configurat a `rclone`, com Google Drive o Dropbox |
| *Enllaç GVfs/KIO* | Tot allò que l'escriptori pot abastar, com un telèfon per MTP o un servidor WebDAV |

Una entrada apareix en gris quan el programa que necessita no és instal·lat; el seu consell emergent n'indica el nom.

També podeu escriure una adreça allà on es demana un directori, com `sftp://user@host/dir` o `smb://host/share`.

*Utilitats > Intèrpret remot* obre un intèrpret al servidor, al contenidor o al dispositiu. *Utilitats >
Desconnecta*, `Alt+H`, tanca una connexió; un plafó que la mostrava torna al disc.

## Volums

*Disc > Volums* llista els discs i els mitjans extraïbles, i els munta, els desmunta i els expulsa.

![La finestra Volums: tres volums amb el seu tipus, el seu grau d'ocupació, i el seu espai lliure i mida](shots/volumes.svg)

### Imatges de disc

`Enter` sobre una imatge de disc, un fitxer `.iso` o `.img`, o *Disc > Munta la imatge* amb el cursor sobre una, la
munta en només lectura i l'obre al plafó. *Disc > Desmunta la imatge*, dins la imatge o sobre ella, la torna a
desmuntar i fa que els plafons que hi eren dins tornin al fitxer d'imatge. Això necessita udisks2, que la majoria
d'escriptoris executen; *RETORN munta imatges de disc* a la pàgina [Plafons de fitxers](settings.md#plafons-de-fitxers) de
la configuració desactiva la part d'`Enter`.

## La Paperera

![La Paperera en un plafó: un directori i quatre fitxers que es van esborrar, i d'on venia el que hi ha sota el cursor i quan es va suprimir](shots/trash.svg)

`F8` mou els fitxers del disc a la Paperera en lloc d'esborrar-los quan *F8 mou a la Paperera* és marcat a la pàgina
[Plafons de fitxers](settings.md#plafons-de-fitxers) de la configuració. El quadre [Esborra](file-operations.md#suprimir) té
llavors *Mou a la Paperera* marcat; desmarqueu-lo per esborrar els fitxers definitivament.
[Desfés](file-operations.md#desfer), `Ctrl+Z`, desfà l'últim moviment a la Paperera.

*Disc > Paperera*, o un doble clic sobre la paperera, mostra al plafó actiu els fitxers de la Paperera. La línia sota
el plafó diu d'on venia el fitxer que hi ha sota el cursor i quan es va esborrar.

- *Fitxer > Restaura de la Paperera* torna els fitxers seleccionats al lloc d'on venien.
- `F8` allà els esborra definitivament.
- `F5` els copia cap a fora, com des de qualsevol directori.

*Disc > Buida la Paperera* esborra definitivament tot el que hi ha a la Paperera, després de preguntar.

## Marcadors

`Alt+F1` i `Alt+F2` obren una llista de directoris marcats per al plafó esquerre i el dret, i `Alt+C` per a l'actiu.
[Marcadors](bookmarks.md) té les tecles de la llista.
