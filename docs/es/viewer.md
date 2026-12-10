# El visor

`F3` muestra el archivo bajo el cursor sin modificarlo. Se abre al instante, por grande que sea el archivo.

![El visor con un archivo de Python, su texto coloreado y la posición en el archivo en el marco inferior](shots/viewer.svg)

## Teclas

| Tecla | Qué hace |
|---|---|
| `Up`, `Down`, `PgUp`, `PgDn` | Desplazarse |
| `F2` | Ajustar las líneas largas, o dejar de ajustarlas |
| `F4` | Cambiar entre texto, hex y volcado |
| `F5` | Ir a una dirección |
| `F6` | Cambiar el filtro de caracteres |
| `F7` | Buscar; `Shift+F7` busca de nuevo, `Ctrl+F7` hacia atrás |
| `Shift+F3` | Mostrar un archivo Markdown, HTML o similar presentado como página, o como su código fuente |
| `Shift+F4` | Editar el archivo |
| `Shift+F5` | Guardar el archivo con otro nombre |
| `Shift+F6` | Elegir la codificación con la que se lee el texto |
| `Ctrl+T` | Seguir el final de un archivo que va creciendo |
| `Ctrl+G` | Mostrar solo las líneas que coinciden con un texto |
| `Alt+PgDn` | Listar los archivos vistos antes |
| `Esc`, `F3` | Cerrar el visor |

![El mismo archivo en modo hex: el desplazamiento, los bytes y los caracteres que representan](shots/viewer-hex.svg)

Los mismos comandos están en el menú *Ver*, que aparece en la barra de menús mientras hay un visor abierto.

En modo hex puede cambiar bytes: escriba dígitos hexadecimales sobre ellos, o pulse `Tab` y escriba caracteres.
`Shift+F2` escribe los cambios en el archivo.

## Abrir un archivo

| Tecla o elemento | Qué hace |
|---|---|
| `F3`, *Archivo > Ver > Tal cual* | Muestra el archivo bajo el cursor de la forma que mejor se presenta su tipo, véase más abajo |
| `Alt+F3`, *Archivo > Ver > Visor alternativo* | Lo muestra en el visor de Navigator, nunca como tabla, como archivo comprimido ni con el programa de `viewers.ini` |
| *Archivo > Ver > Como texto*, *Como hex* | Abre el visor en modo texto o en modo hex |
| *Archivo > Ver > Como base de datos* | Abre un archivo dBase o SQLite como [tabla](#tablas), sea cual sea su nombre |
| *Archivo > Ver > Como hoja de cálculo* | Abre un archivo CSV o TSV como tabla |
| *Archivo > Ver > Abrir* | Muestra un archivo que usted elige en un [cuadro de archivos](dialogs.md#elegir-un-archivo), sin necesidad del gestor de archivos |
| `Alt+PgDn` | Muestra un archivo de la lista de archivos vistos antes |

`F3` abre un archivo dBase, SQLite o CSV como tabla y entra en un archivo comprimido, como hace `Enter`. En otro
caso, cuando `viewers.ini` indica un programa para el archivo, es ese programa el que lo muestra ([asociaciones de
archivos](user-menu.md#asociaciones-de-archivos)); si no, lo hace el visor de Navigator. Con *Visor interno* desmarcado en
la página [Sistema](settings.md#sistema) de los ajustes, `F3` ejecuta el programa de `viewers.ini`, o si no `$PAGER`.

`F3` sobre un directorio calcula el tamaño de todo lo que contiene.

## Lo que muestra de forma especial

Algunos archivos se muestran como algo distinto de su texto. `Shift+F3`, o *Ver > Vista de marcado*, cambia entre
esa presentación y el texto propio del archivo; una marca en el marco inferior, como `{Markdown}`, aparece tachada
mientras ve el texto, y un clic sobre ella también cambia.

![Un archivo Markdown mostrado como página: un encabezado subrayado, un párrafo, una lista con viñetas y una tabla, y {Markdown} en el marco inferior](shots/markup-view.svg)

- **Markdown y HTML** se muestran como una página: encabezados, listas, tablas, citas y bloques
  de código maquetados, y los párrafos ajustados al ancho de la ventana. Su terminal puede abrir un enlace de la
  página. La búsqueda con `F7` busca en el texto del propio archivo y muestra el lugar en la página.
- Con el [complemento](plugins.md) *documents*, **los archivos reStructuredText, EPUB, Word y OpenDocument** también se muestran
  como una página, y **un PDF** como su texto, página a página: las imágenes que contiene se omiten, y `F7` no
  encuentra el texto de un PDF, que va comprimido dentro del archivo.
- **El arte ANSI** (`.ans`) se pinta en sus propios colores, tal como lo dibujaba una pantalla de DOS o una BBS: sus
  bloques y líneas de la página de códigos 437, sus dieciséis colores VGA y sus movimientos del cursor. `Shift+F3`
  muestra en cambio sus códigos de escape.
- **Una imagen** se dibuja como imagen en un terminal capaz de hacerlo, mediante el protocolo gráfico de kitty o
  sixel. La mayoría de los tipos de imagen necesitan el paquete de Python Pillow (`pip install navigator-fm[images]`);
  sin él solo se dibuja un PNG en kitty. En los demás casos se muestran los bytes de la imagen. `--graphics` en la
  [línea de comandos](command-line.md#colores-y-caracteres) indica lo que el terminal sabe hacer cuando preguntárselo
  falla.
- **JSON, YAML, TOML, XML y las listas de propiedades** se abren como texto, y `Shift+F3` los muestra como un [árbol
  de datos](#el-árbol-de-datos).
- **Los archivos dBase, SQLite y CSV** se abren como una [tabla](#tablas) de registros en una ventana propia.

Un archivo de más de 4 MB, o una imagen de más de 64 MB, se muestra como su texto. Los ajustes [Tipos de
visor](settings.md#tipos-de-visor) indican qué tipos se muestran de forma especial y con qué máscaras de archivo.

## Vista rápida

`Ctrl+Q` muestra el archivo bajo el cursor en el lugar del otro panel y sigue al cursor a medida que se mueve. `Tab`
lleva el teclado a la vista, donde funcionan las teclas del visor.

![La vista rápida en el lugar del panel derecho: el texto del archivo LICENSE que está bajo el cursor del panel izquierdo](shots/quick-view.svg)

## Búsqueda

`F7` busca en el archivo. `Shift+F7` busca de nuevo y `Ctrl+F7` busca hacia atrás.

![El cuadro Buscar del visor: el texto, el mismo texto como bytes hexadecimales, las opciones y la dirección](shots/viewer-find.svg)

- *Buscar* es el texto que se busca. *Hex* es la misma búsqueda escrita como bytes en dígitos hexadecimales;
  escriba en la línea que mejor convenga a lo que busca.
- *Distinguir mayúsculas* diferencia las letras mayúsculas de las minúsculas.
- *Palabras completas* omite el texto cuando forma parte de una palabra más larga.
- *Dirección*: *Hacia delante* hacia el final del archivo, o *Hacia atrás* hacia su principio.

La búsqueda en un archivo grande muestra su progreso, y *Detener*, `Esc` o `Enter` la terminan.

## Ir a una dirección

`F5` en modo hex pide una *Dirección*, una posición en el archivo escrita en hexadecimal, y muestra el archivo a
partir de ella.

## Filtrar líneas

`Ctrl+G`, o *Ver > Filtrar líneas*, muestra solo las líneas que contienen un texto.

![El cuadro Filtrar líneas: el texto error y las opciones Expresión regular, Distinguir mayúsculas e Invertir](shots/filter-lines.svg)

- *Expresión regular* toma el texto como una expresión regular.
- *Distinguir mayúsculas* diferencia las letras mayúsculas de las minúsculas.
- *Invertir (líneas que no coinciden)* muestra las líneas que no lo contienen.

## El árbol de datos

`Shift+F3` sobre un archivo JSON, YAML, TOML, XML o de lista de propiedades muestra sus datos como un árbol, y
`Shift+F3` de nuevo vuelve al texto. La fila inferior es la ruta del nodo bajo el cursor.

![El árbol de datos de un archivo JSON: sus claves y valores, las ramas panels y servers abiertas, y .panels, la ruta del nodo bajo el cursor, abajo](shots/data-tree.svg)

| Tecla | Qué hace |
|---|---|
| `F7` | Buscar en las claves y los valores; `Shift+F7` busca de nuevo |
| `Ctrl+S` | Encontrar una clave a medida que se escribe |
| `Ctrl+Ins` | Copiar la ruta del nodo al portapapeles |
| `Ctrl+Shift+C` | Copiar el valor del nodo al portapapeles |
| `Shift+F4` | Editar el archivo |
| `Esc` | Cerrar la ventana |

El menú *Datos* tiene los mismos comandos, y además *Expandir todo*.

## Buscar en una tabla

`F7` en la tabla busca un texto en los registros. `Shift+F7` repite la búsqueda.

- *Texto a buscar* es el texto que se busca.
- *Distinguir mayúsculas* diferencia las letras mayúsculas de las minúsculas.
- *Ámbito*: *En el campo del cursor* busca solo en la columna en la que está el cursor, *En todos los campos* en
  todas las columnas.
- *Dirección*: *Hacia delante* desde el cursor hacia el último registro, *Hacia atrás* hacia el primero, o *Todo el
  ámbito* desde el primer registro en adelante.

## Tablas

Un archivo dBase, SQLite o CSV se abre como una tabla de registros.

![Un archivo CSV como tabla: una fila de cabecera de cinco columnas y ocho registros, y 1/8 en el marco inferior](shots/table-view.svg)

- `F2` muestra la estructura de la tabla: sus campos y sus tipos.
- `F3` sobre un campo memo muestra el texto del memo en un cuadro, donde funcionan las teclas del visor.
- `F6` sobre un archivo SQLite pide una consulta. Solo se ejecuta una consulta de lectura; el archivo nunca se
  modifica.
- `Shift+F6` sobre un archivo CSV o TSV establece cómo se divide en celdas: el *Delimitador* (*Coma*, *Punto y coma*,
  *Tabulador*, *Barra vertical*, u *Otro* con el carácter escrito a su lado), si *La primera fila es cabecera*, y la
  *Codificación*.
