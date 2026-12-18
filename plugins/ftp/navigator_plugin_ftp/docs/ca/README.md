# FTP

El connector FTP obre en un plafó els fitxers d'un servidor FTP o FTPS: podeu navegar-hi, visualitzar i editar
fitxers, i copiar-los cap a dins i cap a fora amb `F5`. No cal instal·lar res: FTP forma part de Python.

## Obrir un servidor

`Utilitats > Enllaç > FTP...` (o *FTP* sota *Enllaç* a la llista d'`Alt+F1`/`Alt+F2`) obre un gestor d'enllaços com
el dels altres protocols (la pàgina *Connexions* de l'Ajuda), amb una línia més:

- *Xifra amb TLS (FTPS)*: marcada, la sessió i les dades passen per TLS (`ftps://`); desmarcada, FTP sense xifrar
  (`ftp://`). Un enllaç nou comença desmarcat.

Un *Usuari* deixat buit entra com a anonymous (anònim). La contrasenya es demana quan el servidor en vol una, i es pot
desar a l'anell de claus de l'escriptori.

Des de la línia d'ordres: `nav ftp://user@host/dir` o `nav ftps://host/`.

## Què funciona

Llistar, visualitzar, editar, copiar cap a dins i cap a fora, crear carpetes, canviar el nom, suprimir i canviar els
permisos funcionen com al disc. Un servidor que llista els fitxers amb `MLSD` en dona les hores exactes; el `LIST` d'un
servidor més antic es llegeix tan bé com es pot. Una connexió que el servidor talla es torna a establir.
