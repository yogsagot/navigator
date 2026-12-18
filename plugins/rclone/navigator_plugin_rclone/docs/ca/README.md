# rclone

El connector rclone obre en un plafó qualsevol remot que `rclone` conegui -- Google Drive, OneDrive, Dropbox, Box,
pCloud, Mega, Backblaze B2, un servidor WebDAV i una setantena més: podeu navegar-hi, visualitzar i editar fitxers, i
copiar-los cap a dins i cap a fora amb `F5`. Necessita l'ordre `rclone`; sense ella, la seva entrada queda en gris.

## Obrir un remot

`Utilitats > Enllaç > Remot rclone...` (o *Remot rclone* sota *Enllaç* a la llista d'`Alt+F1`/`Alt+F2`) obre un gestor
d'enllaços com el dels altres protocols (la pàgina *Connexions* de l'Ajuda). Sota els enllaços desats, llista tots els
remots que `rclone config` ha configurat, amb el seu tipus; trieu-ne un i premeu *Connecta*. `Ctrl+R` torna a llegir
la llista.

- *Remote* és el nom del remot, exactament com l'ha anomenat `rclone config`.
- *Directori* és on comença el plafó; buit és l'arrel del remot.
- *Configura...* executa `rclone config` en una finestra, per configurar remots, canviar-los o retirar-los.

Una configuració de rclone desada xifrada demana la contrasenya una sola vegada, i es pot desar a l'anell de claus de
l'escriptori.

Des de la línia d'ordres: `nav rclone://REMOTE/dir`.

## Què funciona

Llistar, visualitzar, editar, copiar cap a dins i cap a fora, crear carpetes, canviar el nom i suprimir funcionen com
al disc, fins on el servei ho permet: en un remot que no pot canviar el nom d'una carpeta, la carpeta es copia i
l'original se suprimeix.
