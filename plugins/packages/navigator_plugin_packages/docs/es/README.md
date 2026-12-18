# Paquetes

El complemento packages le indica de qué paquete instalado procede un archivo y le permite explorar lo que instaló cada paquete. Lee la propia base de datos de paquetes del sistema: la de dpkg en Debian y Ubuntu, la de pacman en Arch, la de rpm en Fedora y openSUSE.

## La columna Paquete

El cuadro *Configurar columnas* (`Alt+K`) tiene una columna *Paquete* para la vista detallada, desactivada al principio: el paquete que instaló cada archivo. Los archivos que no instaló ningún paquete, y los directorios que comparten varios paquetes, no muestran nada. `Alt+B` (orden) tiene *por paquete*.

La primera vez que se muestra la columna, la base de datos de paquetes se lee en segundo plano, lo que tarda unos segundos en un sistema con muchos paquetes; la columna se rellena cuando termina. Solo se vuelve a leer después de instalar o quitar paquetes.

## Paquete de este archivo

*Paquete de este archivo* en el menú contextual de un archivo (bajo *Complementos*) indica qué paquete lo instaló, con su versión, y ofrece listar todos los archivos de ese paquete como un listado de búsqueda, para verlos o copiarlos; `..` vuelve al directorio.

En un sistema donde `/bin` es un enlace a `/usr/bin`, un archivo se encuentra sea cual sea la ruta de las dos que listó su paquete.

## Paquetes instalados

`Utilidades > Conexión > Paquetes instalados...`, o la dirección `pkg:///`, abre un panel con todos los paquetes instalados, cada uno con su tamaño instalado. Dentro de un paquete están los archivos que instaló, en sus directorios, tal como están ahora en el disco: `F3` muestra uno y `F5` lo copia fuera. Allí no se puede cambiar nada.

En ese panel, *Ir al archivo en el disco* en el menú contextual (bajo *Complementos*) lleva el panel al archivo, allí donde realmente está.
