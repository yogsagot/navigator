# SMB (recurs de Windows)

El connector SMB obre en un plafó els fitxers d'un recurs compartit de Windows o Samba: podeu navegar-hi, visualitzar
i editar fitxers, i copiar-los cap a dins i cap a fora amb `F5`. Necessita el paquet de Python `smbprotocol`, que
s'instal·la amb el connector.

## Obrir un recurs

`Utilitats > Enllaç > SMB (recurs de Windows)...` (o *SMB* sota *Enllaç* a la llista d'`Alt+F1`/`Alt+F2`) obre un
gestor d'enllaços com el dels altres protocols (la pàgina *Connexions* de l'Ajuda). El primer nom de la línia
*Recurs/carpeta* és el recurs, i el que el segueix, un directori a dins: `public/docs`. Si es deixa buida, el plafó llista
els recursos del servidor.

La contrasenya es demana quan el servidor en vol una, i es pot desar a l'anell de claus de l'escriptori. Sense
*Usuari*, Navigator es connecta com a convidat, o amb un tiquet de Kerberos que ja tingueu.

Des de la línia d'ordres: `nav smb://user@server/share/dir`.

## Què funciona

Llistar, visualitzar, editar, copiar cap a dins i cap a fora, crear carpetes, canviar el nom i suprimir funcionen com
al disc. Els permisos de Windows no es mostren ni es canvien.
