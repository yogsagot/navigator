<!-- source: 89d12b181222 -->
# Escaparate de widgets

Todos los widgets que comparten navkit y navml, una página cada uno: qué aspecto tiene, cómo se declara en `.nml`, cómo
se construye en Python, y sus propiedades, eventos y teclas. Las imágenes las pinta `tools/widget_shots.py` a partir
del propio ejemplo en Python de cada página, con el tema predeterminado de Navigator.

Lea primero [Cuadros de diálogo y controles](../09-dialogs-and-controls.md) y
[Widgets desde Python](../11-widgets-from-python.md) para ver cómo encaja todo esto.

## Texto y botones

- [StaticText](static-text.md) -- texto que nunca recibe el foco, ajustado o no
- [Label](label.md) -- un título cuya letra marcada lleva el foco a otro control
- [Button](button.md) -- un botón: un comando, o un clic que manejar
- [ButtonRow](button-row.md) -- los botones propios de un diálogo, centrados en una fila

## Entrada

- [InputLine](input-line.md) -- una línea de texto editable
- [Field](field.md) -- un título, una línea de entrada y un botón de historial en una fila
- [MaskedLine](masked-line.md) -- una línea que solo admite lo que permite su máscara
- [MaskedField](masked-field.md) -- una línea con máscara con su título
- [HexLine](hex-line.md) -- bytes escritos en hexadecimal

## Opciones

- [CheckBoxes](check-boxes.md) -- varios interruptores de activado/desactivado, un valor de bits
- [RadioButtons](radio-buttons.md) -- una opción entre varias
- [ChoiceLine](choice-line.md) -- una opción entre varias, mostrada en una línea
- [ChoiceField](choice-field.md) -- una línea de opciones con su título
- [DropDown](drop-down.md) -- una lista que se despliega bajo una línea
- [ColorSelector](color-selector.md) -- un color de primer plano y otro de fondo elegidos entre los dieciséis

## Listas y árboles

- [ListViewer](list-viewer.md) -- una lista desplazable con un cursor
- [TreeView](tree-view.md) -- un árbol que abre y cierra sus ramas
- [HistoryList](history-list.md) -- las líneas escritas antes, y el `History` que hay detrás
- [FileList](file-list.md) -- los archivos de un directorio, para un diálogo de archivos
- [FileDialog](file-dialog.md) -- abrir o guardar un archivo

## Fechas y horas

- [DateField](date-field.md) -- una fecha escrita por partes, con un botón de calendario
- [DateButton](date-button.md) -- un botón que despliega un calendario, y el `Calendar` que contiene
- [TimeField](time-field.md) -- una hora escrita por partes, con un botón selector
- [TimeButton](time-button.md) -- un botón que despliega un selector de hora

## Diálogos y agrupación

- [Modal](modal.md) -- un cuadro con marco que se queda con el teclado hasta que se cierra
- [Dialog](dialog.md) -- un modal con una fila de botones y una respuesta
- [GroupBox](group-box.md) -- un marco con título alrededor de controles relacionados
- [ScrollBar](scroll-bar.md) -- una barra con flechas y un cuadro de desplazamiento
- [TabView](tab-view.md) -- páginas tras pestañas, y el `TabPage` que es cada una
- [TabStrip](tab-strip.md) -- una fila de pestañas por sí sola

## Disposiciones

- [HorizontalLayout](horizontal-layout.md) -- hijos uno al lado del otro
- [VerticalLayout](vertical-layout.md) -- hijos uno debajo de otro
- [GridLayout](grid-layout.md) -- hijos en filas y columnas
- [DockLayout](dock-layout.md) -- hijos acoplados a los bordes, uno ocupando el resto
- [StackLayout](stack-layout.md) -- hijos unos encima de otros, uno visible
- [Spacer](spacer.md) -- espacio vacío que una disposición estira

## Ventanas

- [Desktop](desktop.md) -- la capa en la que viven las ventanas
- [Window](window.md) -- una ventana con marco que se mueve, cambia de tamaño y se maximiza
- [WindowList](window-list.md) -- las ventanas abiertas como una lista
- [WindowStrip](window-strip.md) -- las ventanas abiertas como una fila de pestañas
- [WindowManagerDialog](window-manager-dialog.md) -- el diálogo que lista, cambia y cierra ventanas

## Menús

- [MenuBar](menu-bar.md) -- la fila de menús, con `SubMenu`, `MenuItem` y `MenuLine`
- [MenuBox](menu-box.md) -- el cuadro que despliega un menú
- [PopupMenu](popup-menu.md) -- un menú mostrado en cualquier lugar que responde con el elemento elegido
- [ContextMenu](context-menu.md) -- el menú del clic derecho

## Información y tiempo

- [ProgressBar](progress-bar.md) -- cuánto de un trabajo está hecho
- [Spinner](spinner.md) -- trabajo en curso, de duración desconocida
- [Toast](toast.md) -- un mensaje breve que desaparece solo
- [Timer](timer.md) -- un tic cada cierto tiempo, declarado en el marcado
- [OptionStrip](option-strip.md) -- interruptores a lo largo del borde de un marco

## Construir los suyos

- [Control](control.md) -- la base de todo control al que llega el teclado de un diálogo
- [Cluster](cluster.md) -- la base de las casillas y los botones de opción
- [Widget](widget.md) -- la base de navkit de todo lo que hay en la pantalla
- [Tooltip](tooltip.md) -- el tooltip que se muestra sobre un widget
