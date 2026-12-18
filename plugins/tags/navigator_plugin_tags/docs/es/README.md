# Etiquetas

El complemento de etiquetas le permite etiquetar archivos y directorios con palabras propias («trabajo», «facturas», «por leer») y volver a encontrarlos por etiqueta. Las etiquetas son las que usa Dolphin de KDE: se guardan con cada archivo en su atributo extendido `user.xdg.tags`, de modo que una etiqueta puesta en Navigator se ve en Dolphin y viceversa, y viajan con el archivo cuando se copia o se mueve a un disco del mismo tipo.

## Ver las etiquetas

- Un nombre etiquetado lleva un `•` detrás en los paneles.
- El cuadro *Configurar columnas* (`Alt+K`) tiene una columna *Etiquetas* para la vista detallada, desactivada al principio, que muestra las etiquetas de cada archivo.
- `Alt+B` (orden) tiene *por etiquetas*: primero los archivos etiquetados, agrupados por sus etiquetas, y al final los que no tienen ninguna.

## Etiquetar

Marque los archivos (o ponga el cursor sobre uno) y elija `Utilidades > Complementos > Etiquetas > Etiquetar...`, o *Etiquetas...* en el menú contextual del panel (bajo *Complementos*). El cuadro muestra las etiquetas que comparten todos los archivos, separadas por comas. Cámbielas y pulse `Enter`:

- una etiqueta que añada se añade a cada archivo marcado;
- una etiqueta que quite se quita de cada archivo marcado;
- las demás etiquetas de cada archivo no se tocan.

Vaciar la línea quita las etiquetas compartidas. Una etiqueta no puede contener una coma.

Las etiquetas se escriben como se escriben los atributos de archivo (`Alt+E`), así que un complemento que proteja sus archivos puede rechazarlo, y se ofrece *Como root* donde le falten permisos. `Archivo > Deshacer` (`Ctrl+Z`) deja las etiquetas como estaban.

## Buscar por etiqueta

`Utilidades > Complementos > Etiquetas > Buscar por etiqueta...` pide una etiqueta y lista cada archivo y directorio bajo el directorio del panel que la tenga, sin distinguir mayúsculas de minúsculas (`Red` encuentra `red`). La lista es un listado de búsqueda: trabaje con los archivos como en cualquier panel, y `..` le devuelve atrás.

## Dónde funcionan las etiquetas

Solo en archivos del disco de este equipo, y solo donde el sistema de archivos guarda atributos extendidos. Los sistemas de archivos habituales de Linux lo hacen (ext4, Btrfs, XFS, y tmpfs en núcleos recientes); las unidades FAT y exFAT no, y algunos recursos compartidos de red tampoco. Un archivo allí simplemente no tiene etiquetas. Los archivos comprimidos y los paneles remotos tampoco las tienen.
