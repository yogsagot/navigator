# Lugares distintos del disco

Un panel puede mostrar algo más que los directorios de su disco. Esté donde esté, los archivos se ven, se editan,
se copian y se eliminan de la misma manera.

## Archivos comprimidos

`Enter` sobre un archivo comprimido, como un zip o un tar, entra en él como si fuera un directorio. Copie archivos
desde él, o hacia él, con `F5`. [Archivos comprimidos](archives.md) explica cómo crearlos y extraerlos.

## Servidores, contenedores y dispositivos

*Utilidades > Conexión* abre un panel en otra máquina o servicio. Cada entrada guarda una lista de las conexiones
que ha establecido, para volver a conectarse; [Conexiones](connections.md) describe su cuadro.

| Entrada | Qué alcanza |
|---|---|
| *SSH (SFTP)*, `Alt+F11` | Un servidor mediante SSH |
| *FTP* | Un servidor FTP o FTPS |
| *SMB* | Un recurso compartido de Windows |
| *S3* | Un bucket en S3 o en un servicio compatible |
| *Contenedor Docker*, *Contenedor Podman* | Los archivos de un contenedor en ejecución |
| *Dispositivo Android* | Un teléfono o tableta, mediante `adb` |
| *Remoto rclone* | Cualquier remoto configurado en `rclone`, como Google Drive o Dropbox |
| *Conexión GVfs/KIO* | Todo lo que alcanza el escritorio, como un teléfono por MTP o un servidor WebDAV |

Una entrada aparece en gris cuando el programa que necesita no está instalado; su información emergente nombra el
programa.

También puede escribir una dirección donde se pide un directorio, como `sftp://user@host/dir` o
`smb://host/share`.

*Utilidades > Shell remoto* abre un shell en el servidor, en el contenedor o en el dispositivo. *Utilidades >
Desconectar*, `Alt+H`, cierra una conexión; un panel que la mostraba vuelve al disco.

## Volúmenes

*Disco > Volúmenes* lista los discos y los soportes extraíbles, y los monta, desmonta y expulsa.

![La ventana Volúmenes: tres volúmenes con su tipo, lo llenos que están, y su espacio libre y tamaño](shots/volumes.svg)

### Imágenes de disco

`Enter` sobre una imagen de disco, un archivo `.iso` o `.img`, o *Disco > Montar imagen* con el cursor sobre ella,
la monta en modo de solo lectura y la abre en el panel. *Disco > Desmontar imagen*, dentro de la imagen o sobre
ella, la desmonta de nuevo y devuelve al archivo de imagen los paneles que estaban dentro. Esto requiere udisks2,
que ejecutan la mayoría de los escritorios; *ENTER monta imágenes de disco* en la página
[Paneles](settings.md#paneles) de los ajustes desactiva lo que hace `Enter`.

## La Papelera

![La Papelera en un panel: un directorio y cuatro archivos eliminados, y de dónde procede el que está bajo el cursor y cuándo se eliminó](shots/trash.svg)

`F8` mueve los archivos del disco a la Papelera en lugar de eliminarlos cuando *F8 mueve a la papelera* está
marcado en la página [Paneles](settings.md#paneles) de los ajustes. El cuadro [Eliminar](file-operations.md#borrar)
tiene entonces marcado *Mover a la Papelera*; desmárquelo para eliminar los archivos definitivamente.
[Deshacer](file-operations.md#deshacer), `Ctrl+Z`, revierte el último movimiento a la Papelera.

*Disco > Papelera*, o un doble clic en la papelera, muestra en el panel activo los archivos que hay en la
Papelera. La línea bajo el panel indica de dónde procede el archivo bajo el cursor y cuándo se eliminó.

- *Archivo > Restaurar de la papelera* devuelve los archivos seleccionados al lugar de donde procedían.
- `F8` allí los elimina definitivamente.
- `F5` los copia fuera, como desde cualquier directorio.

*Disco > Vaciar papelera* elimina definitivamente todo lo que hay en la Papelera, tras preguntar.

## Marcadores

`Alt+F1` y `Alt+F2` abren una lista de directorios marcados para el panel izquierdo y el derecho, y `Alt+C` para
el activo. [Marcadores](bookmarks.md) tiene las teclas de la lista.
