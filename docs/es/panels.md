# Paneles

El gestor de archivos muestra dos paneles uno al lado del otro, cada uno con los archivos de un directorio. Uno de
ellos está activo: tiene la barra del cursor, los comandos trabajan con sus archivos y suelen ofrecer el directorio
del otro panel como lugar donde dejar el resultado.

![Un panel: primero los directorios, después los archivos con sus tamaños, y tres líneas sobre el archivo bajo el cursor](shots/panel.svg)

## Desplazarse

| Tecla | Qué hace |
|---|---|
| `Tab` | Pasa al otro panel |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Mueven el cursor |
| `Enter` | Entra en un directorio o un archivo comprimido, ejecuta un programa o abre un archivo |
| `Backspace`, `Ctrl+PgUp` | Va al directorio padre |
| `Ctrl+\` | Va al directorio raíz |
| `Ctrl+R` | Vuelve a leer el directorio |
| `Alt+Backspace` | Muestra los directorios en los que ha estado |
| `Alt+=` | Muestra el mismo directorio en el otro panel |
| `Ctrl+U` | Intercambia los dos paneles |

Al escribir letras, estas van a la línea de comandos que hay bajo los paneles; consulte
[la línea de comandos](console.md).

Un panel vuelve a leer su directorio por sí solo cuando algo cambia en él.

## Vistas

`Ctrl+Y` recorre tres vistas de un panel:

![Un panel en la vista detallada: el nombre, el tamaño, los atributos y la fecha de cada archivo en columnas](shots/panel-detailed.svg)

- *Simple*: nombres y tamaños.
- *Detallado*: nombres con tamaño, atributos, propietario y fecha en columnas. `Alt+K` elige las columnas.
- *Lista*: solo los nombres, en varias columnas.

En las vistas simple y detallada, `Left` y `Right` desplazan los nombres largos. En la vista detallada, un clic en
el título de una columna ordena por esa columna, y un segundo clic invierte el orden.

`Ctrl+H` muestra u oculta los archivos ocultos, y `Alt+I` muestra u oculta las líneas bajo el listado.

## Ordenación

`Alt+B` elige el orden de un panel: por nombre, extensión, tamaño, hora, atributos, propietario o tipo, en un
sentido o en el otro, o sin ordenar. Los directorios se listan antes que los archivos.

## Marcar archivos

Los comandos trabajan con los archivos marcados o, si no hay ninguno marcado, con el archivo bajo el cursor.

| Tecla | Qué hace |
|---|---|
| `Ins`, o `Space` con la línea de comandos vacía | Marca o desmarca el archivo y baja una línea |
| `Gray +` | Marca los archivos que coinciden con una máscara |
| `Gray -` | Desmarca los archivos que coinciden con una máscara |
| `Gray *` | Invierte las marcas |
| `Ctrl+A` | Marca todo |

Con el ratón, el botón central marca un archivo, y arrastrar con él marca todos los archivos por los que pasa.
`Shift` o `Ctrl` con un clic izquierdo marcan desde el cursor hasta el archivo pulsado.

Las líneas bajo el listado indican cuántos archivos están marcados y su tamaño total.

## Búsqueda rápida

`Ctrl+S` inicia una búsqueda por nombre: escriba las primeras letras y el cursor irá al primer nombre que empiece
por ellas. `Ctrl+S` de nuevo va al siguiente. `Esc` termina la búsqueda; cualquier otra tecla la termina y hace lo
que haría normalmente, de modo que `Enter` entra directamente en el directorio encontrado.

## Copiar mediante el portapapeles

`Ctrl+C` copia la selección y `Ctrl+X` la corta; `Ctrl+V` en otro directorio pega allí los archivos, con las mismas
preguntas que [Copiar y mover](file-operations.md#copiar-y-mover). `Esc` olvida los archivos. Estas teclas actúan
sobre el panel mientras la línea de comandos está vacía.

## El otro lado

El lado que no está activo puede mostrar otra cosa en lugar del panel:

| Tecla | Qué muestra |
|---|---|
| `Ctrl+T` | Un árbol de directorios |
| `Ctrl+Q` | Una vista rápida del archivo bajo el cursor |
| `Ctrl+L` | [Información](#el-panel-de-información) sobre el directorio, el disco y el archivo bajo el cursor |

La misma tecla vuelve a poner el panel. `Ctrl+F1` y `Ctrl+F2` ocultan el lado izquierdo y el derecho, `Ctrl+P`
oculta el lado que no está activo, y `Alt+Left` y `Alt+Right` mueven el divisor entre los lados.

`Alt+F12` pasa a las columnas de Miller: una fila de columnas estrechas, una por cada directorio del camino, con
una vista previa de lo que hay bajo el cursor.

![Columnas de Miller: el directorio src, dentro de él el directorio navkit con widget.py bajo el cursor, y el comienzo del texto de widget.py](shots/miller.svg)

## El panel de información

`Ctrl+L` muestra información sobre el panel activo en lugar del otro panel, y `Ctrl+L` de nuevo vuelve a poner el
panel. La información sigue al panel activo mientras se mueve:

![El panel de información: el directorio y sus totales, el archivo bajo el cursor con su tipo, tamaño, horas, atributos, propietario y enlaces, el tamaño del disco, su espacio libre y su etiqueta, y la memoria](shots/info-panel.svg)

- el nombre del directorio, cuántos archivos contiene y su tamaño;
- el archivo bajo el cursor: su tipo, tamaño, horas, atributos, propietario, número de enlaces e inodo. Una imagen,
  un sonido, un vídeo, un PDF y un programa reciben más: su tamaño en píxeles, duración, flujos, páginas o las
  bibliotecas que necesita un programa. Lo que se muestra de un sonido o un vídeo requiere `ffprobe` de FFmpeg;
- el sistema de archivos en el que está el directorio: su tamaño, el espacio libre y su dispositivo o etiqueta. En
  un servidor, el servidor y cómo se establece la conexión; en un archivo comprimido, el archivo comprimido;
- la memoria del ordenador, la que los programas aún pueden usar y la que ocupa el propio Navigator;
- el archivo de información del directorio, `DirInfo` o `File_ID.DIZ`, cuando lo hay.

Cuando hay más de lo que cabe, `Tab` lleva el teclado a él para desplazarlo con las flechas, `PgUp` y `PgDn`;
la rueda del ratón también lo desplaza. La página [Panel info](settings.md#panel-info) de los ajustes elige qué
líneas se muestran.

## Más de un gestor de archivos

`Ctrl+F3` abre otra ventana del gestor de archivos. Consulte [Ventanas](windows.md) para pasar de una ventana a
otra.

## Máscaras de archivos

Varios cuadros admiten una máscara de archivos. Una máscara es uno o varios patrones separados por `;`, donde `*`
representa cualquier texto y `?` un carácter cualquiera. Un patrón que empieza por `-` excluye lo que coincide con
él, y decide el último patrón que coincide con un nombre: `*;-*.bak` son todos los archivos excepto las copias de
seguridad.

## Opciones del panel

`Alt+S`, o *Panel > Configurar panel*, establece cómo lista sus archivos el panel activo. Las mismas opciones para
cada panel nuevo están en la página *Paneles nuevos* de los [ajustes](settings.md#paneles-nuevos).

- *Ordenar por* elige el orden: por nombre, extensión, tamaño, hora, atributos, propietario o tipo, o sin ordenar.
  *Orden inverso* le da la vuelta.
- *Tamaño de directorios* calcula el tamaño de cada directorio y lo muestra.
- *Archivo actual*, *Archivos marcados*, *Totales* y *Espacio libre* eligen las líneas que se muestran bajo el
  listado.
- *Resaltar archivos* colorea los archivos según su tipo.
- *Ejecutables primero* y *Comprimidos primero* listan esos archivos antes que los demás.
- *Máscara* limita el panel a los archivos que coinciden con una [máscara](#máscaras-de-archivos).

## Filtro

`Alt+Del`, o *Panel > Selección > Filtro avanzado*, elige qué archivos muestra el panel según sus extensiones. El
cuadro lista `*` y una máscara por cada extensión encontrada en el directorio.

![El cuadro Filtro: una máscara por cada extensión del directorio, dos de ellas marcadas](shots/filter.svg)

- `Space` o `Ins` marca una máscara y pasa a la siguiente. `+` las marca todas, `-` ninguna, y `*` invierte las
  marcas.
- *Mostrar* hace que el panel muestre las máscaras marcadas o, si no hay ninguna marcada, la que está bajo el
  cursor.
- *Ocultar* hace que el panel las deje fuera.
- *Cerrar* cierra el cuadro. El cuadro sigue abierto después de *Mostrar* y *Ocultar*, para que pueda seguir
  eligiendo.

Elegir `*` vuelve a mostrarlo todo.

## Buscar archivo

`Alt+F7`, o *Archivo > Buscar*, busca archivos por su nombre y por su contenido.

![El cuadro Buscar archivo: una máscara de archivos, el texto a buscar, las opciones y el alcance](shots/find-file.svg)

- *Máscara* indica qué nombres buscar. Una palabra simple sin `*` y sin punto encuentra todos los nombres que
  empiezan por ella.
- *Texto a buscar* limita la búsqueda a los archivos que contienen el texto. Déjelo vacío para buscar solo por
  nombre.

### Opciones

- *Búsqueda avanzada* aplica además los límites establecidos con el botón *Avanzada*.
- *Distinguir mayúsculas* diferencia las letras mayúsculas de las minúsculas en el texto.
- *Búsqueda recursiva* busca también en los subdirectorios.
- *Palabras completas* omite el texto que forma parte de una palabra más larga.
- *Expresión regular* interpreta el texto como una expresión regular, que puede abarcar varias líneas.

### Alcance

- *Disco entero* busca en todo el disco en el que está el panel.
- *Directorio actual* busca en el directorio del panel.
- *Todas las unidades* busca en todos los discos.

### Los resultados

Los archivos encontrados se listan en el panel, con el título *Buscar:* y la máscara. Allí puede verlos, editarlos,
copiarlos y eliminarlos como cualquier otro archivo; la línea bajo el panel indica en qué directorio está cada uno.
`Enter` sobre `..` vuelve al directorio desde el que buscó.

### Búsqueda avanzada

El botón *Avanzada* establece límites que se aplican mientras *Búsqueda avanzada* está marcada:

- *Fecha posterior a* y *Fecha anterior a* limitan los archivos según cuándo se modificaron. Las fechas se escriben
  año-mes-día, por ejemplo `2026-01-31`.
- *Tamaño mayor que* y *Tamaño menor que* los limitan por tamaño.
- *Tipo* los limita a ejecutables, enlaces simbólicos, archivos ocultos, archivos de solo lectura o enlaces rotos.

*Borrar todo* quita todos los límites.

### Reemplazar en archivos

`Alt+Shift+F7` abre el mismo cuadro con una línea más, *Reemplazar por*. Encuentra los archivos de la misma manera y
reemplaza el texto en cada uno de ellos.

## Crear un archivo de lista

`Alt+L`, o *Panel > Crear archivo de lista*, escribe los nombres de los archivos marcados en un archivo de texto.

![El cuadro Crear archivo de lista: el nombre de la lista, una acción para cada archivo y dos opciones](shots/make-list.svg)

- *Nombre* es el archivo que se escribe. Si ya existe, se le pregunta si desea reemplazarlo o añadir al final.
- *Acción*, si se rellena, convierte la lista en un script: una línea por archivo, con el nombre del archivo
  insertado en el texto que usted indique. Varias líneas por archivo se separan con `;`.
- *Guardar rutas en la lista* escribe la ruta completa de cada archivo, no solo su nombre.
- *Decidir las rutas automáticamente* escribe una ruta solo para los archivos que no están en el mismo directorio
  que el archivo de lista.

En una acción, estos símbolos representan partes del nombre de cada archivo:

| Usted escribe | Se convierte en |
|---|---|
| `!` | El nombre sin su extensión |
| `.!` | La extensión, con su punto |
| `!\` | El directorio del archivo, terminado en `/` |
| `!/` | El directorio del archivo, sin la `/` final |
| `!!` | Un `!` |

A una acción que no contiene ninguno de ellos se le añade el nombre del archivo al final: `cp` se convierte en
`cp nombre`.

## Marcar grupo

`Gray +` marca los archivos del panel que coinciden con una [máscara de archivos](#máscaras-de-archivos), y `Gray -` los
desmarca. También son *Marcar grupo* y *Desmarcar grupo* en el menú *Panel*.

![El cuadro Marcar, con una máscara de archivos y la opción Excepto máscara](shots/select-group.svg)

*Excepto máscara* invierte la máscara: se marcan o desmarcan los archivos que no coinciden con ella.

## Configurar columnas

`Alt+K`, o *Panel > Configurar columnas*, elige lo que muestra la vista detallada junto a cada nombre: *Tamaño*,
*Atributos*, *Enlaces*, *Propietario* y *Fecha*.

![El cuadro Configurar columnas, con Tamaño y Fecha marcados](shots/columns-setup.svg)

- *Aceptar* muestra las columnas marcadas.
- *Breve* muestra solo los nombres.
- *Completo* muestra todas las columnas excepto *Enlaces*.

Las columnas con las que empieza un panel nuevo están en la página [Columnas](settings.md#columnas) de los ajustes.

## Buscar duplicados

*Panel > Buscar duplicados* busca bajo el directorio del panel archivos con el mismo contenido y los lista en el
panel, como hace una búsqueda.

![El cuadro Buscar duplicados: una máscara de archivos para imágenes, un tamaño mínimo y Buscar en subdirectorios marcado](shots/find-duplicates.svg)

- *Máscara* elige qué archivos se comparan.
- *Tamaño mínimo* deja fuera los archivos más pequeños.
- *Buscar en subdirectorios* busca también en los directorios inferiores.

Los grupos que desperdician más espacio aparecen primero, y los archivos de un grupo permanecen juntos sea cual sea
el orden del panel. No se marca nada: marque las copias que no quiera y elimínelas con `F8`. Los enlaces simbólicos
se omiten, y dos nombres enlazados de forma dura de un mismo archivo no cuentan como duplicados.

## Comando al panel

`Alt+Y`, o *Panel > Comando al panel*, ejecuta un comando del shell en el directorio del panel y muestra como
listado del panel los archivos que imprime, un nombre de archivo por línea. Sirve para comandos que responden a la
pregunta «¿qué archivos?»:

![El cuadro Comando al panel con git ls-files --modified escrito](shots/panelize.svg)

```sh
git ls-files -m
grep -l TODO *.py
```

Una línea de comandos que empieza por `|` hace lo mismo sin el cuadro.

## Historial de directorios

`Alt+BkSp`, o *Panel > Historial de directorios*, lista los directorios en los que han estado los paneles, el
último primero. *Ir a* abre en el panel activo el que está bajo el cursor, y *Eliminar entrada* lo quita de la
lista.

![El cuadro Historial de directorios: siete directorios, el último visitado primero, y los botones Ir a, Eliminar entrada y Cancelar](shots/directory-history.svg)

## Recordar un directorio

*Panel > Recordar para este directorio* guarda el orden, la vista y la máscara de archivos que muestra ahora el
panel, y los usa siempre que un panel esté en ese directorio. *También subdirectorios* muestra del mismo modo todos
los directorios inferiores, salvo los que tengan sus propios ajustes recordados.

*Lista de directorios recordados* muestra los directorios recordados. `Enter` va a uno de ellos, y `Del` lo olvida.
