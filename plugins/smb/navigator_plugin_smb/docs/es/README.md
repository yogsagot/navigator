# SMB (recurso de Windows)

El complemento SMB abre en un panel los archivos de un recurso compartido de Windows o Samba: puede explorarlos, ver y editar archivos, y copiarlos hacia dentro y hacia fuera con `F5`. Necesita el paquete de Python `smbprotocol`, que se instala junto con el complemento.

## Abrir un recurso compartido

`Utilidades > Conexión > SMB (recurso de Windows)...` (o *SMB* bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`) abre un gestor de conexiones como el de los demás protocolos (la página *Conexiones* de la Ayuda). El primer nombre de la línea *Recurso/carpeta* es el recurso compartido, y lo que le sigue, un directorio dentro de él: `public/docs`. Si se deja vacía, el panel lista los recursos compartidos del servidor.

La contraseña se pide cuando el servidor la quiere, y puede guardarse en el llavero del escritorio. Sin *Usuario*, Navigator se conecta como invitado, o con un ticket de Kerberos que ya tenga.

Desde la línea de órdenes: `nav smb://user@server/share/dir`.

## Qué funciona

Listar, ver, editar, copiar hacia dentro y hacia fuera, crear directorios, renombrar y borrar funcionan como en el disco. Los permisos de Windows no se muestran ni se cambian.
