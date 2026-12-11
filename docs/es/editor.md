# El editor

`F4` abre en el editor el archivo que está bajo el cursor. Todos los comandos están también en el menú *Editor*,
que aparece en la barra de menús mientras hay un editor abierto.

![El editor con un archivo de Python: el texto en color, y la línea, la columna, el fin de línea y la codificación en el marco inferior](shots/editor.svg)

## Teclas

| Tecla | Qué hace |
|---|---|
| `F2` | Guardar |
| `Shift+F2` | Guardar con otro nombre |
| `Ctrl+F4` | Cerrar el editor; pregunta antes si el texto se ha modificado |
| `Alt+Backspace` | Deshacer |
| `Alt+Shift+Backspace` | Rehacer |
| `Ctrl+Y` | Borrar la línea |
| `Ctrl+Backspace` | Borrar la palabra a la izquierda |
| `Ctrl+N` | Insertar una línea |
| `F7`, `Ctrl+F7` | [Buscar y reemplazar](#buscar-y-reemplazar) |
| `Alt+G` | [Ir a una línea](#ir-a-una-línea) |
| `Alt+PgUp` | Lista de los archivos editados anteriormente |

## Abrir un archivo

| Tecla o elemento | Qué abre |
|---|---|
| `F4` | El archivo que está bajo el cursor |
| `Alt+F4`, `Ctrl+K`, *Archivo > Editar > Editor alternativo* | El archivo que está bajo el cursor en el otro editor: véase más abajo |
| `Shift+F4`, *Archivo > Editar > Editar archivo nuevo* | Un archivo cuyo nombre se indica en un [cuadro de archivo](dialogs.md#elegir-un-archivo). Un nombre que aún no existe se crea al guardar |
| *Archivo > Editar > Abrir* | Un archivo que se elige en un cuadro de archivo, sin necesidad del gestor de archivos. Un nombre que aún no existe se crea al guardar |
| `Alt+PgUp` | Un archivo de la lista de archivos editados anteriormente |

`F4` usa el editor de Navigator, y *Editor alternativo* otro programa: el que `editors.ini` indica para el archivo
([asociaciones de archivos](user-menu.md#asociaciones-de-archivos)) o, si no hay ninguno, una lista de los editores de
terminal instalados, como `vim` o `nano`; el que elija se ejecuta en una ventana propia. Con *Editor interno*
desmarcado en la página [Sistema](settings.md#sistema) de los ajustes, las dos teclas se intercambian: `F4` ejecuta
el programa de `editors.ini` o, si no hay ninguno, `$EDITOR`, y *Editor alternativo* usa el editor de Navigator.
`Ctrl+K` existe porque muchos gestores de ventanas cierran el terminal con `Alt+F4`.

`F4` sobre un directorio abre sus [atributos de archivo](file-operations.md#atributos-de-archivo).

Un archivo que se editó antes se abre donde se dejó.

## Bloques y el portapapeles

Mantenga pulsada `Shift` mientras mueve el cursor, o arrastre con el ratón, para marcar un bloque.

| Tecla | Qué hace |
|---|---|
| `Ctrl+Ins`, `Ctrl+C` | Copiar el bloque |
| `Shift+Del`, `Ctrl+X` | Cortar el bloque |
| `Shift+Ins`, `Ctrl+V` | Pegar |
| `Ctrl+Del` | Borrar el bloque |
| `Alt+Shift+I`, `Alt+Shift+O` | Aumentar y reducir la sangría del bloque |
| `Alt+Shift+U`, `Alt+Shift+L` | Pasar el bloque a mayúsculas, a minúsculas |
| `Alt+T` | Ordenar las líneas del bloque |
| `Alt+H` | Ocultar o mostrar el bloque |

[Copiar y pegar](clipboard.md) explica cuáles de las teclas de copiar y pegar funcionan en cada terminal.

El submenú *Opciones* cambia el comportamiento de esta ventana, como la sangría automática, los números de línea y
el resaltado de sintaxis. Con qué empieza un editor nuevo se establece en la página
[Editor/Visor](settings.md#editorvisor) de los ajustes.

## Buscar y reemplazar

`F7` busca texto y `Ctrl+F7` lo reemplaza. `Shift+F7` repite la última búsqueda, reemplazo incluido.

El cuadro se abre con una suposición de lo que se busca: el texto marcado si está en una sola línea o, si no, la
palabra que está bajo el cursor.

![El cuadro Reemplazar del editor: el texto a buscar, el texto nuevo, las opciones, la dirección, el ámbito y el origen](shots/editor-replace.svg)

- *Texto a buscar* es el texto que se busca. `Down` en la línea abre el historial de búsquedas anteriores.
- *Texto nuevo*, al reemplazar, es lo que se pone en su lugar.

### Opciones

- *Distinguir mayúsculas* diferencia las letras mayúsculas de las minúsculas.
- *Solo palabras completas* omite una coincidencia que forma parte de una palabra más larga.
- *Preguntar al reemplazar* pregunta antes de cada reemplazo: *Sí*, *No*, *Todo* para este y todos los siguientes,
  o *Cancelar*.

### Dónde buscar

- *Dirección*: *Hacia delante*, hacia el final del texto, o *Hacia atrás*, hacia su principio.
- *Ámbito*: *Global* busca en todo el texto, *Texto seleccionado* solo en el bloque marcado.
- *Origen*: *Todo el ámbito* empieza al principio del ámbito, *Desde el cursor* en el cursor.

### Reemplazar

*Aceptar* reemplaza la primera coincidencia. *Cambiar todo* las reemplaza todas e indica cuántas se reemplazaron.
Cada reemplazo se puede deshacer por separado.

### La barra de búsqueda

`Ctrl+F` y `Ctrl+R` abren una barra dentro de la ventana del editor en lugar de un cuadro. Busca a medida que se
escribe, resalta todas las coincidencias en pantalla y puede buscar por expresión regular.

## Ir a una línea

![El cuadro Ir a línea con 120, el último número escrito, en su línea](shots/go-to-line.svg)

`Alt+G` pide un número de línea y pone el cursor en esa línea. Las líneas se cuentan desde 1. El cuadro se abre con
el último número que se escribió.

## Márgenes

![El cuadro Márgenes: el margen izquierdo 0, el margen derecho 72 y la sangría de párrafo 4](shots/margins.svg)

*Editor > Párrafo > Márgenes* establece los tres números entre los que trabaja el formato de párrafos. Se aplican
solo a esta ventana del editor; los valores iniciales vienen de la configuración del editor.

- *Margen izq.* es la columna en la que empieza cada línea.
- *Margen derecho* es la última columna a la que puede llegar una línea.
- *Párrafo* es la columna en la que empieza la primera línea de un párrafo.

Para dar formato a un párrafo, márquelo como bloque y pulse `Alt+J` para justificarlo, `Alt+L` para alinearlo con
el margen izquierdo, `Alt+R` con el derecho, o `Alt+C` para centrarlo. Todo el bloque se trata como un solo
párrafo.

## Resaltado de sintaxis

El editor y el visor colorean el texto de un programa, una página web, un archivo de configuración y muchos otros
según lo que es cada parte. El coloreado que recibe un archivo se decide por su nombre, en `highlight.ini`, y para
un script sin una terminación conocida, por su primera línea, como `#!/bin/sh`: *Opciones > Archivo de resaltado*
abre ese archivo en el editor.

```ini
[*.conf]
lexer = ini

[*.txt]
lexer = none
autowrap = on
right_margin = 72
```

- Cada sección es una [máscara de archivos](panels.md#máscaras-de-archivos). La primera sección que coincide con el archivo y
  nombra un `lexer` elige el lenguaje; un archivo que ninguna sección recoge se deja a Pygments para que lo adivine.
- `lexer` nombra el lenguaje tal como lo nombra Pygments (`python3 -m pygments -L lexers` los enumera). `none` no
  colorea nada; `auto` deja que Pygments lo adivine por el nombre y el contenido.
- Una sección también puede establecer las opciones del editor para esos archivos, con los nombres que tienen en la
  sección `[editor]` de `navigator.ini`: `auto_indent`, `insert_tabs`, `line_numbers`, `soft_wrap`, `autowrap`,
  `right_margin`, `line_ending` y otras. Cada una se toma de la primera sección coincidente que la establece. Los
  comentarios del propio archivo las enumeran todas. Un archivo editado antes conserva las opciones con que se dejó.

Para una sola ventana, *Editor > Tipo de archivo* (`Ctrl+Shift+H`) elige otro lenguaje, y *Editor > Opciones >
Resaltado de sintaxis* desactiva y activa el coloreado. Los colores son los del tema.
