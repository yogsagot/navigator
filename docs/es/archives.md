# Archivos comprimidos

Navigator muestra un archivo comprimido como un directorio: `Enter` sobre un archivo zip o tar entra en él, y los
archivos que contiene pueden verse y copiarse fuera como cualquier otro. Esta página trata de cómo abrir, crear y
desempaquetar archivos comprimidos.

## Abrir un archivo comprimido

![Un archivo zip abierto en un panel en la vista detallada: sus directorios y archivos con su tamaño, tamaño comprimido, proporción y fecha, y el tamaño comprimido y la proporción del archivo bajo el cursor](shots/open-archive.svg)

`Enter` o `Ctrl+PgDn` sobre un archivo comprimido entra en él; `..` en su nivel superior vuelve a salir. `Enter`
reconoce un archivo comprimido por su nombre: `.zip`, `.tar.gz`, `.7z`, `.deb` y similares. *Archivo > Comprimidos
> Abrir comprimido*, o `Ctrl+PgDn`, abre el archivo bajo el cursor como archivo comprimido sea cual sea su nombre,
que es la forma de mirar dentro de una biblioteca estática (`.a`) o de una AppImage, que `Enter` ejecutaría. Con
*ENTER abre comprimidos* desactivada en la página [Paneles](settings.md#paneles) de los ajustes, solo lo hace
`Ctrl+PgDn`.

Dentro, `F5` copia archivos hacia fuera. Donde el formato puede modificarse, `F8` borra archivos y también se
pueden copiar archivos dentro. La vista detallada muestra el tamaño comprimido de cada archivo y cuánto se
comprimió.

| Formato | Lo que necesita | Puede modificarse |
|---|---|---|
| ZIP, TAR, y TAR comprimido con gzip, bzip2 o xz | Nada | Sí |
| Un solo archivo comprimido con gzip, bzip2, xz o lzma | Nada | Solo ese archivo |
| TAR o un solo archivo comprimido con zstd | El programa `zstd`, antes de Python 3.14 | Sí; un solo archivo, solo ese archivo |
| 7Z | 7-Zip (`7z`, `7zz` o `7za`) | Sí |
| RAR | `unrar`, o `7z` o `7zz` de 7-Zip | Solo con `rar` de RARLAB |
| Paquetes Debian y RPM, CPIO, bibliotecas estáticas (`.a`) | Nada | No |
| Imágenes SquashFS y AppImages | `unsquashfs`, de squashfs-tools | No |

Cuando falta un programa, `Enter` dice cuál instalar en lugar de ejecutar el archivo. Un archivo comprimido con
contraseña la pide.

## Comprobar un archivo comprimido

*Archivo > Comprimidos > Comprobar comprimido*, dentro de un archivo comprimido, lee por completo los archivos
seleccionados y comprueba cada uno, o el archivo comprimido entero cuando el cursor está en `..` y no hay nada
marcado. Se nombra el archivo que no supera la comprobación. *Solo comprobar* en el cuadro
[Extraer](#extraer-archivos) hace lo mismo desde fuera.

## Crear un archivo comprimido

`Shift+F1`, o *Archivo > Comprimidos > Crear comprimido*, empaqueta la selección en un nuevo archivo comprimido.

![El cuadro Crear archivo comprimido: el nombre del archivo comprimido, su tipo, la compresión y tres opciones](shots/create-archive.svg)

- *Archivar en* es el nombre del archivo comprimido. La línea se abre con el directorio del otro panel; un nombre
  sin directorio crea el archivo comprimido en el actual. *Árbol* elige el directorio en un árbol. Si el archivo
  comprimido ya existe, se le pregunta si desea añadir a él o reemplazarlo.
- *Tipo de archivo* elige el formato. La terminación del nombre sigue al tipo, y escribir una terminación elige el
  tipo. Un tipo que necesita un programa que no tiene instalado aparece en gris, y la línea sobre los botones dice
  cuál.
- *Compresión* cambia tiempo por tamaño, de *Ninguna* a *Ultra*. Los niveles que un formato no tiene aparecen en
  gris; un TAR simple no tiene ninguno.
- *Contraseña* cifra el archivo comprimido. Está disponible para ZIP y 7Z cuando 7-Zip está instalado, y para RAR.
  Se le pide que la escriba una segunda vez.

Opciones:

- *Guardar rutas* conserva dentro del archivo comprimido los directorios de cada archivo, no solo su nombre.
- *Mover archivos* borra los archivos una vez que están en el archivo comprimido.
- *Seguir enlaces* empaqueta aquello a lo que apunta un enlace, no el enlace mismo.

## Extraer archivos

![El cuadro Extraer archivos: dónde extraer, Extraer con rutas activada, Solo comprobar, y los botones Aceptar, Cancelar, Árbol y Ayuda](shots/extract.svg)

`Shift+F2` sobre un archivo comprimido, o *Archivo > Comprimidos > Extraer comprimido*, lo desempaqueta en el
directorio que indique. Dentro de un archivo comprimido, *Extraer en* desempaqueta la selección.

- *Extraer con rutas* crea los directorios del archivo comprimido. Sin ella, cada archivo va directamente al
  directorio de destino.
- *Solo comprobar* comprueba si el archivo comprimido tiene errores y no escribe nada.

*Árbol* elige el directorio de destino en un árbol.
