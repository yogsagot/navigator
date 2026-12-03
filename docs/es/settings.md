# Ajustes

*Opciones > Ajustes* reúne todos los ajustes en quince páginas. `Ctrl+PgUp` y `Ctrl+PgDn` cambian de página; los
elementos de *Opciones > Configuración* y *Opciones > Gestor de archivos* abren el cuadro en su propia página. Al
dejar el ratón sobre una opción se muestra lo que hace.

*Aceptar* aplica los cambios de inmediato y los escribe en `navigator.ini`. *Cancelar* los descarta.

![El cuadro Ajustes en su página Confirmaciones, con las pestañas de las páginas en la parte superior](shots/settings.svg)

## Sistema

![El cuadro Ajustes en su página Sistema: las opciones, el directorio temporal, qué hacer ante un fallo inesperado, el informe de bloqueo y el acceso root](shots/settings-system.svg)

- *Editor interno* y *Visor interno*: `F4` y `F3` usan el editor y el visor propios de Navigator. Desactivados,
  ejecutan el programa indicado en `$EDITOR` y `$PAGER`.
- *Portapapeles del sistema*: copiar al portapapeles del escritorio y pegar desde él. Desactivado, Navigator
  mantiene un portapapeles propio.
- *Mostrar ocultos*: un panel nuevo muestra los archivos ocultos. `Ctrl+H` lo cambia en un panel.
- *Sync tras copiar*: cada archivo copiado se escribe hasta el disco antes de darse por terminado.
- *Terminal interno*: `Ctrl+O` muestra la consola dentro de Navigator. Desactivado, cede todo el terminal al
  shell.
- *Ventanas de comando ampliadas* y *Ventanas de comando modales*: cómo se abre un comando que se ejecuta en una
  ventana propia.
- *Directorio temporal*: dónde van los archivos temporales. Vacío significa `$TMPDIR`.
- *Fallos inesperados*: un error inesperado o bien muestra un mensaje con sus detalles, o bien cierra Navigator y
  los imprime.
- *Informar de bloqueo tras*: cuántos segundos puede Navigator dejar de responder antes de que el motivo se escriba
  en `errors.log`.
- *Acceso root*: cómo puede repetirse como root un paso al que se le negó el permiso: mediante `sudo`, mediante
  `pkexec`, o nunca.
- *Mantener root abierto*: cuántos minutos sigue abierto el acceso root tras su último uso. Consulte
  [Trabajar como root](as-root.md).

## Inicio

![El cuadro Ajustes en su página Inicio: las opciones de inicio y de cierre](shots/settings-startup.svg)

- *Ejecutar menú de usuario*: el menú de usuario (`F2`) se abre cuando Navigator arranca.
- *Borrar historial*: las entradas del historial que no están fijadas se eliminan en cada arranque.
- *Salir tras una hora inactivo*: Navigator se cierra tras una hora sin ninguna tecla ni clic.
- *Guardar escritorio*: las ventanas se guardan al salir y se restauran en el siguiente arranque.
- *Conservar directorio*: el panel activo conserva su directorio después de un comando, y en un escritorio
  restaurado.

## Interfaz

![El cuadro Ajustes en su página Interfaz: las opciones de la pantalla, el tamaño del historial y el retardo de la ayuda emergente, y el idioma, los colores, los glifos, las marcas, la dirección, las pestañas y la franja de ventanas](shots/settings-interface.svg)

- *Reloj*, *Ocultar barra de menú*, *Ocultar línea de estado*: el reloj en la barra de menús, la propia barra de
  menús hasta `F10`, y la barra de teclas en la última línea.
- *ESC: pantalla de usuario*: `Esc` en una línea de comandos vacía muestra la consola hasta la siguiente tecla.
- *Ocultar línea de comandos* y *Autoocultar línea de comandos*: ocultar la línea de comandos siempre, o mientras
  esté vacía.
- *Cursor de bloque*: un cursor de bloque en la línea de comandos.
- *Guardar posición de editor* y *Guardar posición de visor*: un archivo se vuelve a abrir en la ventana, y en el
  lugar, en que se dejó.
- *Historial de edición*, *Historial de visualización*, *Historial de directorios*: mantener las listas que
  muestran `Alt+PgUp`, `Alt+PgDn` y `Alt+Backspace`.
- *Long. historial*: cuántas entradas guarda cada lista de historial.
- *Retardo ayuda (ms)*: cuánto tiempo debe reposar el ratón antes de que aparezca una ayuda emergente; 0 para
  ninguna.
- *Idioma*: el idioma de los textos y los mensajes.
- *Colores*: cuántos colores enviar al terminal.
- *Glifos*: qué caracteres se supone que tiene la fuente del terminal: ASCII simple, Unicode, o los iconos de una
  Nerd Font.
- *Atenuar tras diálogos*: lo que hay detrás de un cuadro de diálogo se pinta atenuado.
- *Marcas*: cómo se dibujan las casillas y los botones de opción.
- *Dirección texto*: de izquierda a derecha, de derecha a izquierda, o según se lee el idioma.
- *Pest. ajustes*: dónde muestra este cuadro sus pestañas.
- *Franja ventanas*: si las ventanas abiertas se listan en la barra de menús, por número o con sus títulos.

## Confirmaciones

Cada casilla hace que Navigator pregunte antes de la acción: eliminar un archivo, eliminar varios, eliminar un
directorio que no está vacío, eliminar archivos de solo lectura, crear un directorio que una copia nombra, arrastrar
y soltar, salir, guardar en el editor, borrar un marcador, y cerrar una ventana de comando cuyo comando sigue en
ejecución.

## Protectores

![El cuadro Ajustes en su página Protectores: los protectores de pantalla seleccionados y disponibles, y el tiempo antes de que se active uno](shots/settings-savers.svg)

Un protector de pantalla ocupa la pantalla tras un tiempo sin ninguna tecla ni clic.

- Los protectores *Seleccionados* se turnan. *Añadir* trae uno de los *Disponibles*, y *Quitar* lo saca.
- *Hora* es cuánto tiempo esperar, o *Nunca*.
- *El ratón activa el protector*: llevar el puntero a la esquina superior derecha activa un protector de
  inmediato; mientras está en la esquina inferior derecha no se activa ninguno.

## País

![El cuadro Ajustes en su página País: el formato de fecha, la hora, el primer día de la semana, el calendario y un ejemplo](shots/settings-country.svg)

- *Formato fecha*: el orden en que se escriben las fechas, o *Personalizado* con el formato escrito en la línea
  *Formato propio*.
- *Hora*: un reloj de 12 horas o de 24 horas.
- *Semana empieza*: el primer día de la semana en los calendarios.
- *Sistema de calendario* y *Vista del calendario*: qué calendario muestra la ventana Calendario, y si aparece
  junto al gregoriano.

*Ejemplo* muestra una fecha y una hora escritas según lo elegido.

## Editor/Visor

![El cuadro Ajustes en su página Editor/Visor: las opciones del editor, las del visor, los márgenes, el tamaño de tabulación, el fin de línea y la codificación de reserva](shots/settings-editor-viewer.svg)

Con qué empieza una ventana nueva de editor o de visor. La mayoría de las opciones del editor pueden cambiarse para
una sola ventana desde su menú *Opciones*.

Opciones del editor:

- *Copias de seguridad*: al guardar con `F2` se conserva el archivo anterior como `NAME.bak`.
- *Retroceso quita sangría*: `Backspace` en los espacios iniciales vuelve a la sangría de una línea superior.
- *Autocorchetes*: al escribir `(`, `{` o `[` se escribe también su pareja.
- *Autosangría*: `Enter` sangra la línea nueva como la de arriba.
- *Autoajuste* y *Justificar al ajustar*: una línea escrita más allá del margen derecho se ajusta, y la línea que
  queda detrás se ensancha hasta el margen.
- *Bloques verticales*: los bloques se marcan como columnas.
- *Relleno óptimo*: los espacios que llegan a una tabulación se escriben como un tabulador.
- *Resaltar línea* y *Resaltar columna*: la línea y la columna del cursor se resaltan.
- *Bloques persistentes*: el bloque sigue marcado cuando se mueve el cursor. *Sobrescribir bloques*, con esa
  opción desactivada: escribir y pegar sustituyen el bloque.
- *Bloquear archivo*: el editor mantiene sobre su archivo un bloqueo que otros programas pueden ver.
- *Tab inserta tabuladores*: `Tab` inserta un carácter de tabulación, no espacios.
- *Números de línea*: las líneas se numeran a lo largo del margen izquierdo.
- *Servidor de lenguaje*: un editor nuevo abre su texto en el [servidor de lenguaje](editor.md#servidores-de-lenguaje)
  que `lsp.ini` indica para él. Desactivado de forma predeterminada, ya que inicia un programa.
- *Franja de opciones*: el marco inferior muestra las opciones de la ventana, y un clic cambia una.

Opciones del visor: *Modo hex* abre los archivos en hexadecimal, *Ajustar líneas* ajusta las líneas largas, y
*Franja de opciones* es como la del editor.

- *Margen izq.*, *Margen derecho*, *Párrafo*: los márgenes para el
  [formato de párrafos](editor.md#márgenes).
- *Tamaño de tabulación*: el ancho de un tabulador.
- *Fin de línea (editor)*: el final de línea que recibe un archivo nuevo.
- *Codificación de reserva*: cómo lee el editor un archivo que no está en UTF-8.

## Tipos de visor

![El cuadro Ajustes en su página Tipos de visor: cada clase de archivo que F3 muestra de forma especial, con una casilla para activarla y sus máscaras de archivo](shots/settings-viewer-types.svg)

Qué archivos muestra `F3` como algo distinto de su texto: Markdown, reStructuredText y HTML como una página, PDF
como su texto, imágenes como imágenes, CSV y TSV como una tabla, y archivos estructurados (JSON, YAML, TOML, XML)
como un árbol. Cada uno tiene una casilla para activarlo y una línea de
[máscaras de archivo](panels.md#máscaras-de-archivos) que indica a qué archivos se aplica. *Bases SQLite* es la máscara de
los archivos que se abren como base de datos.

## Paneles

![El cuadro Ajustes en su página Paneles: el comportamiento de los paneles y sus opciones de presentación, el botón derecho, y recordar los ajustes de directorio](shots/settings-file-manager.svg)

Conducta:

- *Cambio de directorio auto*: el panel sigue al cursor en el árbol que tiene al lado.
- *Arrastrar-y-soltar de columnas*: los archivos pueden arrastrarse fuera de un panel con el ratón.
- *Pitido tras copiar*: suena el timbre del terminal cuando termina una copia.
- *ENTER abre comprimidos*: `Enter` sobre un archivo comprimido entra en él como en un directorio.
- *ENTER monta imágenes de disco*: `Enter` sobre un archivo `.iso` o `.img` lo monta y lo abre.
- *ESPACIO marca*, *SUPR elimina archivo(s)*, *Retroceso - directorio superior*: estas teclas actúan sobre el
  panel mientras la línea de comandos está vacía.
- *Usar teclas ←/→*: las flechas, `Home` y `End` editan una línea de comandos que tiene texto. Desactivado, lo
  hacen con `Shift`.
- *Actualizar paneles automát.*: un panel vuelve a leer su directorio cuando cambia en el disco.
- *F8 mueve a la papelera*: `F8` mueve los archivos a la Papelera en lugar de eliminarlos.
- *Otros archivos al escritorio*: `Enter` sobre un archivo sin programa asignado lo abre en la aplicación del
  escritorio.
- *Volver a la última posición*: al volver a un directorio, el cursor queda donde se dejó.
- *Ancho de columna Miller*: el ancho de una columna en la vista Miller.

Presentación:

- *Títulos de columna*: una fila de encabezado sobre las columnas.
- *Divisor de info*: una línea sobre los totales bajo el listado.
- *Carácter de marca* y *Signo marca*: un archivo marcado se señala con un signo, y cuál.
- *Línea de destino del enlace*: una línea bajo el panel muestra adónde apunta un enlace simbólico.
- *Indicadores de opción*: el marco inferior muestra las opciones del panel, y un clic cambia una.
- *Estado de Git*: en un árbol de trabajo de git, el estado de cada archivo, y la rama en el título.

*Botón derecho* elige qué hace el botón derecho del ratón en un panel: abrir el menú contextual o marcar archivos.
*Recordar ajustes de directorio* elige qué directorios conservan su propio orden, vista, columnas y máscara de
archivos.

## Panel info

![El cuadro Ajustes en su página Panel info: las líneas que muestra el panel de información, todas marcadas](shots/settings-drive-info.svg)

Qué líneas muestra el panel de información (`Ctrl+L`): el nombre del directorio, sus totales, el archivo bajo el
cursor, los detalles multimedia, el tamaño, el espacio libre y la etiqueta del volumen, la memoria de la máquina, y
el archivo de información del directorio.

## Paneles nuevos

![El cuadro Ajustes en su página Paneles nuevos: el orden, las líneas bajo el listado, el panel izquierdo y el modo de panel](shots/settings-panel-defaults.svg)

Cómo empiezan los paneles de un gestor de archivos nuevo.

- *Ordenar por* y *Orden inverso*: el orden en que se listan los archivos.
- *Tamaño de directorios*: se calcula y se muestra el tamaño de cada directorio.
- *Archivo actual*, *Archivos marcados*, *Totales*, *Espacio libre*: las líneas bajo el listado.
- *Resaltar archivos*: los archivos se colorean según su tipo.
- *Ejecutables primero* y *Comprimidos primero*: esos archivos se listan antes que los demás.
- *Panel izquierdo del nuevo gestor*: un panel de archivos, el panel de información, un árbol, o nada.
- *Modo panel*: la vista simple, detallada o de lista.

## Columnas

![El cuadro Ajustes en su página Columnas: las columnas para el disco, para una búsqueda de archivos y para un archivo comprimido](shots/settings-column-defaults.svg)

Qué columnas muestra un panel en su vista detallada, por separado para tres clases de listado. `Alt+K` las cambia
para un solo panel; consulte [Configurar columnas](panels.md#configurar-columnas).

- *Disco*: un directorio en el disco o en un servidor. Las columnas son *Tamaño*, *Atributos*, *Enlaces* (cuántos
  nombres tiene el archivo), *Propietario* y *Fecha*.
- *Búsqueda*: el listado con el que [Buscar archivo](panels.md#buscar-archivo) llena un panel. Las mismas columnas.
- *Comprimidos*: dentro de un archivo comprimido. *Tamaño original*, *Tamaño comprimido*, *Proporción* (cuánto se
  comprimió), *Atributos*, *Propietario* y *Fecha*.

## Resaltado

![El cuadro Ajustes en su página Resaltado: las máscaras de archivo de los cinco grupos que colorean los paneles](shots/settings-highlight-groups.svg)

Las [máscaras de archivo](panels.md#máscaras-de-archivos) de los cinco grupos que colorean los paneles: *Imágenes*, *Audio y
vídeo*, *Documentos*, *Código fuente* y *Temporales*. Un archivo que coincide con la máscara de un grupo se lista
en el color de ese grupo mientras *Resaltar archivos* esté marcado para el panel. Los colores en sí son los del
tema, y se cambian en *Opciones > Colores* ([Colores](customizing.md#colores)).

Estos grupos colorean los nombres en los paneles; qué colores recibe el texto dentro de un archivo en el visor y
en el editor se establece en `highlight.ini` ([Resaltado de sintaxis](editor.md#resaltado-de-sintaxis)).

## Comunicaciones

![El cuadro Ajustes en su página Comunicaciones: los tiempos de las conexiones, los archivos descargados, la integración con el escritorio, las opciones de ssh y las notificaciones](shots/settings-remote.svg)

- *Mantener activa cada*: cada cuánto se envía un mensaje para mantener abierta una conexión con un servidor.
- *Espera de conexión*: cuánto tiempo esperar a que responda un servidor.
- *Cerrar inactiva tras*: cuánto tiempo sigue abierta una conexión sin usar.
- *Buscar cambios cada*: cada cuánto se comprueba si ha cambiado el directorio de un servidor.
- *Un archivo descargado y modificado se devuelve*: si un archivo así, que un programa ha modificado, se vuelve a
  subir: tras preguntar, siempre, o nunca.
- *Integración con el escritorio*: qué servicios del escritorio se usan para los volúmenes, las conexiones y la
  apertura de archivos.
- *Opciones ssh*: palabras que se añaden al comando `ssh` de cada shell remoto.
- *Notificar cuando una operación larga termine desatendida*: cómo se avisa al escritorio de que ha terminado una
  operación larga mientras el terminal estaba en segundo plano.

## Herramientas

![El cuadro Ajustes en su página Herramientas: los archivos de identidad de age, y cada cuánto leen la lista de procesos, los servicios y el monitor del sistema](shots/settings-tools.svg)

- *Archivos de identidad age*: los archivos de clave con los que descifra `age`.
- *Procesos: leer cada*, *Servicios: leer cada*, *Monitor: leer cada*: cada cuánto se actualizan esas ventanas.
- *Gestor de servicios*: con qué gestor de servicios habla la ventana Servicios.
- *Líneas del journal en F3*: qué parte del registro de un servicio muestra `F3` al abrirlo.
