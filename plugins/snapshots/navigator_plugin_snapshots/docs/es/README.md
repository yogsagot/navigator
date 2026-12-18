# Instantáneas

El complemento de instantáneas muestra versiones anteriores de un directorio o de un archivo, a partir de las instantáneas que su sistema de archivos ya guarda:

| Tipo | De dónde vienen |
|---|---|
| snapper | Instantáneas Btrfs creadas por snapper (openSUSE, Fedora y otros), con sus fechas y descripciones |
| Timeshift | Las instantáneas de Timeshift, en modo Btrfs y en modo rsync (también en otro disco) |
| ZFS | Las instantáneas de un conjunto de datos (dataset) ZFS |
| `.snapshot` | Las instantáneas que ofrece un NetApp u otro servidor de archivos por NFS o SMB |

No se modifica nada: las instantáneas solo se leen, y recuperar algo es una copia normal.

## Versiones anteriores

`Disco > Complementos > Versiones anteriores...` lista las instantáneas que contienen el directorio del panel activo, de la más reciente a la más antigua, con fecha, tipo, nombre y descripción. Una instantánea tomada antes de que existiera el directorio indica *(no existía entonces)*. Elija una: el panel activo va al directorio tal como estaba en esa instantánea, y el otro panel al directorio tal como está ahora. Para restaurar un archivo, cópielo al otro lado con `F5`.

Cuando el panel ya está dentro de una instantánea, la lista empieza por *Versión actual*, que lo devuelve al directorio tal como está ahora.

## Comparar con instantánea

`Disco > Complementos > Comparar con instantánea...` pide una instantánea de la misma manera, pone los paneles uno al lado del otro y abre la ventana *Sincronizar*: todos los archivos que difieren entre la instantánea y el estado actual, a lo largo de ambos árboles. Su `F5` copia el lado elegido al otro, como en `Comparar directorios`.

## Versiones de un archivo

*Versiones de este archivo*, en el menú contextual de un archivo (bajo *Complementos*), lista la copia de ese archivo en cada instantánea que la tenga, de la más reciente a la más antigua. Sus tamaños y fechas muestran cuáles difieren. `F3` muestra una, `F5` la copia de vuelta y `..` regresa al directorio.

## Cuando no se encuentra nada

- El directorio está en un sistema de archivos sin instantáneas (ext4, XFS sin instantáneas LVM): no hay nada que mostrar.
- Las instantáneas pertenecen a root. En openSUSE, `/.snapshots` solo lo puede leer root, y el complemento lo indica en lugar de no encontrar nada. Ejecute Navigator como root, o permita que su usuario lea las instantáneas, para verlas.
- Las instantáneas ZFS se listan por nombre sin examinar su contenido, así que una instantánea tomada antes de que existiera el directorio solo se descubre al abrirla.
