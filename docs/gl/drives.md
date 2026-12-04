# Lugares distintos do disco

Un panel pode mostrar algo máis que os directorios do seu disco. Estea onde estea, os ficheiros vense, edítanse, cópianse e elimínanse do mesmo xeito.

## Arquivos

`Enter` sobre un arquivo, como un ficheiro zip ou tar, entra nel coma se fose un directorio. Copie ficheiros fóra del, ou dentro del, con `F5`. [Arquivos](archives.md) trata da creación e da extracción.

## Servidores, contedores e dispositivos

*Utilidades > Ligazón* abre un panel noutra máquina ou servizo. Cada entrada garda unha lista das conexións que fixo, para conectar de novo; [Conexións](connections.md) describe a súa caixa.

| Entrada | A que chega |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Un servidor por SSH |
| *FTP* | Un servidor FTP ou FTPS |
| *SMB* | Unha compartición de Windows |
| *S3* | Un bucket de S3 ou dun servizo compatible |
| *Contedor Docker*, *Contedor Podman* | Os ficheiros dentro dun contedor en execución |
| *Dispositivo Android (adb)* | Un teléfono ou unha tableta, por `adb` |
| *Remoto rclone* | Calquera remoto configurado en `rclone`, como Google Drive ou Dropbox |
| *Ligazón GVfs/KIO* | O que o escritorio poida alcanzar, como un teléfono por MTP ou un servidor WebDAV |

Unha entrada aparece en gris cando o programa que necesita non está instalado; a súa axuda emerxente nomea o programa.

Tamén pode escribir un enderezo onde se pide un directorio, como `sftp://user@host/dir` ou `smb://host/share`.

*Utilidades > Shell remoto* abre un shell no servidor, no contedor ou no dispositivo. *Utilidades > Desconectar*, `Alt+H`, pecha unha conexión; un panel que a mostraba volve ao disco.

## Volumes

*Disco > Volumes* lista os discos e os soportes extraíbeis, e móntaos, desmóntaos e expúlsaos.

![A xanela Volumes: tres volumes co seu tipo, canto están cheos, e o seu espazo libre e tamaño](shots/volumes.svg)

### Imaxes de disco

`Enter` sobre unha imaxe de disco, un ficheiro `.iso` ou `.img`, ou *Disco > Montar imaxe* co cursor sobre unha, móntaa só de lectura e ábrea no panel. *Disco > Desmontar imaxe*, dentro da imaxe ou sobre ela, desmóntaa de novo e devolve ao ficheiro da imaxe os paneis que estaban dentro. Isto precisa udisks2, que usan a maioría dos escritorios; *INTRO monta imaxes de disco* na páxina [Paneis de ficheiros](settings.md#paneis-de-ficheiros) da configuración desactiva a parte de `Enter`.

## A Papeleira

![A Papeleira nun panel: un directorio e catro ficheiros que se borraron, e de onde veu o que está baixo o cursor e cando se eliminou](shots/trash.svg)

`F8` move á Papeleira os ficheiros do disco en lugar de borralos cando *F8 move á Papeleira* está marcada na páxina [Paneis de ficheiros](settings.md#paneis-de-ficheiros) da configuración. A caixa [Borrar](file-operations.md#eliminar) ten entón marcada *Mover á Papeleira*; desmárquea para borrar os ficheiros definitivamente. [Desfacer](file-operations.md#desfacer), `Ctrl+Z`, recupera o último movemento á Papeleira.

*Disco > Papeleira*, ou un dobre clic na papeleira, mostra no panel activo os ficheiros da Papeleira. A liña baixo o panel di de onde veu o ficheiro que está baixo o cursor e cando se borrou.

- *Ficheiro > Restaurar da Papeleira* devolve os ficheiros seleccionados ao lugar de onde viñan.
- `F8` alí bórraos definitivamente.
- `F5` cópiaos fóra, como de calquera directorio.

*Disco > Baleirar a Papeleira* borra definitivamente todo o que hai na Papeleira, despois de preguntar.

## Marcadores

`Alt+F1` e `Alt+F2` abren unha lista de directorios marcados para o panel esquerdo e o dereito, e `Alt+C` para o activo. [Marcadores](bookmarks.md) ten as teclas da lista.
