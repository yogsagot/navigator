# rclone

El complemento rclone abre en un panel cualquier remoto que `rclone` conozca (Google Drive, OneDrive, Dropbox, Box, pCloud, Mega, Backblaze B2, un servidor WebDAV y unos setenta más): puede explorarlos, ver y editar archivos, y copiarlos hacia dentro y hacia fuera con `F5`. Necesita la orden `rclone`; sin ella, su entrada aparece en gris.

## Abrir un remoto

`Utilidades > Conexión > Remoto rclone...` (o *Remoto rclone* bajo *Conexión* en el cuadro de `Alt+F1`/`Alt+F2`) abre un gestor de conexiones como el de los demás protocolos (la página *Conexiones* de la Ayuda). Debajo de sus conexiones guardadas lista todos los remotos que `rclone config` ha configurado, con su tipo; elija uno y pulse *Conectar*. `Ctrl+R` vuelve a leer la lista.

- *Remoto* es el nombre del remoto, exactamente como lo llamó `rclone config`.
- *Directorio* es donde empieza el panel; vacío es la raíz del remoto.
- *Configurar...* ejecuta `rclone config` en una ventana, para configurar remotos, cambiarlos o eliminarlos.

Una configuración de rclone guardada cifrada pide su contraseña una vez, y esta puede guardarse en el llavero del escritorio.

Desde la línea de órdenes: `nav rclone://REMOTE/dir`.

## Qué funciona

Listar, ver, editar, copiar hacia dentro y hacia fuera, crear directorios, renombrar y borrar funcionan como en el disco, en la medida en que el servicio lo permita: en un remoto que no puede renombrar un directorio, este se copia y se borra el original.
