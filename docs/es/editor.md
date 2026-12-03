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

## Vista previa dividida

*Editor > Opciones > Vista previa dividida* (`Ctrl+Shift+P`, o `‖` en el marco inferior) muestra un archivo Markdown o HTML representado a la derecha de su texto,
tal como lo muestra la [vista de marcado](viewer.md#lo-que-muestra-de-forma-especial) de `F3`, y lo mantiene al día con lo que se escribe. El lado representado sigue al texto:
su parte superior es la parte en la que está la primera línea del texto visible en pantalla. Arrastre la línea entre los dos para ensanchar cualquiera de los lados; un
doble clic los vuelve a dividir por igual. El elemento aparece en gris para otros archivos. Un archivo se vuelve a abrir con la división tal como
se dejó.

![El editor con un archivo Markdown: el texto a la izquierda, las mismas notas representadas a la derecha](shots/editor-preview.svg)

## Servidores de lenguaje

Un servidor de lenguaje es un programa que entiende un lenguaje -- Python, C, Rust, Go, TypeScript y otros -- y
dice qué está mal en un texto mientras se escribe. Con *Editor > Opciones > Servidor de lenguaje* activado, el
editor abre el texto en el servidor correspondiente a su tipo de archivo, le envía lo que se escribe y subraya lo
que el servidor notifica. Con *Números de línea* activado, una marca junto al número señala la línea: un error, una
advertencia o una nota.

El servidor también conoce los nombres del texto: dónde se define cada uno, dónde se usa y qué es.

| Tecla | Qué hace |
|---|---|
| `Alt+Down` | Ir al siguiente problema, volviendo al primero al final; su mensaje se muestra de paso |
| `Alt+Up` | Ir al anterior |
| `F12` | Ir a donde se define el nombre que está en el cursor, abriendo su archivo si es otro -- en un proyecto, en una pestaña de la ventana del proyecto; si hay varios lugares, se ofrecen en un cuadro |
| `Shift+F12` | Todos los lugares donde se usa el nombre que está en el cursor, en un cuadro; elija uno para ir a él |
| `Ctrl+Alt+Left` | Volver a donde se estaba antes del último `F12` o referencia; de nuevo para el anterior |
| `Ctrl+Shift+I` | Lo que dice el servidor sobre el nombre que está en el cursor -- su tipo, su documentación -- junto a él, hasta la siguiente tecla |
| `Ctrl+Space` | Los nombres que pueden ir en el cursor, en un cuadro debajo; al escribir se acota la lista, `Enter` pone el elegido en lugar del nombre empezado. Si solo hay uno, se inserta enseguida |
| `Ctrl+Shift+Space` | La llamada en la que está el cursor: sus parámetros, con el que se está escribiendo destacado |
| `Ctrl+Alt+L` | Disponer el texto como lo hace el servidor: sangrías, espacios, saltos de línea. Con un bloque marcado, solo sus líneas, si el servidor puede |
| `Shift+F6` | Renombrar el nombre que está en el cursor: pide el nombre nuevo y lo cambia en todos los lugares donde se usa |
| `Alt+Enter` | Lo que el servidor ofrece hacer aquí -- corregir el problema que está bajo el cursor, ordenar las importaciones -- en un cuadro; elija una opción para hacerla |

Lo que estos comandos cambian se cambia en el editor, nunca directamente en el disco: un archivo al que llega el
cambio y que no está abierto se abre en una ventana propia, con el texto cambiado y sin guardar, para que pueda
revisarlo y guardarlo -- o deshacerlo allí, un paso por cada archivo. Una finalización que necesita una importación
la trae también, en el mismo paso de deshacer.

Parte de ello llega solo mientras se escribe: tras un `.` se abre el cuadro de nombres, y tras un `(` los
parámetros de la llamada se muestran junto al cursor y le siguen de uno al siguiente a medida que se escriben las
comas -- qué caracteres hacen esto lo decide el servidor.

Todos ellos están en *Editor > Servidor de lenguaje* y, con un clic derecho en el texto, en *Herramientas del
servidor de lenguaje*, junto con *Problemas* (`Ctrl+Alt+P`), que enumera todos los problemas en un cuadro para
elegir uno. Dejar el ratón sobre una palabra subrayada también muestra su mensaje. `Ctrl+Shift+I` y
`Ctrl+Shift+Space` solo llegan a Navigator en un terminal que habla el protocolo de teclado de kitty; en los demás,
use el menú.

La opción está desactivada en un editor nuevo; *Servidor de lenguaje* en *Opciones > Configuración > Editor/Visor*
la activa para todos. Qué servidor se ejecuta para cada archivo lo dice `lsp.ini`, junto a `navigator.ini`, que abre
*Opciones > Archivo de servidores de lenguaje*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada sección es una [máscara de archivos](panels.md#máscaras-de-archivos); la primera que coincide con el archivo elige el
  servidor.
- `command` es la línea de comandos del servidor. Vacío, o `none`, significa que no hay servidor para esos archivos.
- `language` es el nombre del lenguaje tal como lo conocen los servidores.
- `roots` nombra los archivos o carpetas que señalan la carpeta superior de un proyecto, buscados desde la carpeta
  del archivo hacia arriba. Un servidor se inicia una vez por proyecto, lo comparten todos sus archivos y se detiene
  un minuto después de cerrarse su último archivo.

El archivo enumera los servidores habituales: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` y `jdtls`. No forman parte de Navigator:
instale los que quiera. Si uno no está instalado, se avisa una vez, cuando un archivo lo pide por primera vez. Solo
los archivos del disco se abren en un servidor; un archivo en una unidad remota o en un archivo comprimido se edita
como antes.

## Proyectos

![Un proyecto: el árbol de su carpeta a la izquierda, dos archivos en pestañas y el texto del segundo](shots/project.svg)

*Archivo > Proyectos > Abrir* elige una carpeta en un [árbol](trees.md#cambiar-de-directorio) y la abre como proyecto: una
ventana del editor con los archivos de la carpeta en un árbol a la izquierda y una pestaña por cada archivo abierto
encima del texto. La carpeta puede estar en el disco o en cualquier lugar al que llegue un panel, como un servidor
SFTP, un archivo comprimido o un contenedor; un archivo de otra unidad se trae y se devuelve al guardarlo, como hace
`F4` allí.

| Tecla o ratón | Qué hace |
|---|---|
| `Enter` o un doble clic en un archivo del árbol | Abrirlo en una pestaña, o traer su pestaña al frente |
| `Enter` en un directorio, `+`, `-` | Abrir o cerrar la rama |
| `Alt+F1` | Pasar del árbol al texto y viceversa |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | La pestaña siguiente, la anterior |
| Un clic en una pestaña | Mostrar su archivo |
| Un clic en la `×` de una pestaña | Cerrarla; pregunta antes si el texto se ha modificado |
| Arrastrar una pestaña | Moverla a lo largo de la tira |
| Un clic derecho en una pestaña | *Cerrar*, *Cerrar todo*, *Cerrar las demás* |
| Arrastrar la línea entre el árbol y el texto | Ensanchar o estrechar el árbol; un doble clic lo devuelve a su sitio |
| `Ctrl+R`, `Ctrl+H` en el árbol | Volver a leer el árbol; mostrar u ocultar los archivos que empiezan por punto |

Cada pestaña conserva su propio cursor, bloque, marcadores y deshacer, y `F2`, la búsqueda y el menú *Editor*
actúan sobre la pestaña mostrada. `Ctrl+F2` guarda todas las pestañas modificadas. Al cerrar la ventana se pregunta
por cada archivo modificado, uno tras otro.

*Archivo > Proyectos > Lista* enumera los proyectos abiertos antes, los más recientes primero, igual que la lista de
archivos editados anteriormente (`Space` fija uno, `Delete` lo olvida). Un proyecto se vuelve a abrir tal como se
dejó: sus pestañas, la que se mostraba, la posición en cada archivo, el ancho del árbol y sus ramas abiertas. Los
cinco últimos proyectos abiertos también aparecen al final del propio menú *Proyectos*, numerados del `1` al `5`.
