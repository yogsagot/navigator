<!-- source: 89d12b181222 -->
# Aparador de ginys

Cada giny que comparteixen navkit i navml, un per pàgina: quin aspecte té, com es declara en `.nml`, com es construeix
en Python, i les seves propietats, esdeveniments i tecles. Les imatges les pinta `tools/widget_shots.py` a partir de
l'exemple en Python de cada pàgina, amb el tema per defecte de Navigator.

Llegiu primer [Quadres de diàleg i controls](../09-dialogs-and-controls.md) i [Ginys des de Python](../11-widgets-from-python.md)
per veure com encaixen.

## Text i botons

- [StaticText](static-text.md) -- text que mai no rep el focus, ajustat o no
- [Label](label.md) -- un rètol la lletra marcada del qual dona el focus a un altre control
- [Button](button.md) -- un botó: una ordre, o un clic per gestionar
- [ButtonRow](button-row.md) -- els botons propis d'un diàleg, centrats en una fila

## Entrada

- [InputLine](input-line.md) -- una línia de text editable
- [Field](field.md) -- un rètol, una línia d'entrada i un botó d'historial en una fila
- [MaskedLine](masked-line.md) -- una línia que només accepta el que permet la seva màscara
- [MaskedField](masked-field.md) -- una línia amb màscara amb el seu rètol
- [HexLine](hex-line.md) -- bytes escrits en hexadecimal

## Opcions

- [CheckBoxes](check-boxes.md) -- diversos interruptors activat/desactivat, un sol valor de bits
- [RadioButtons](radio-buttons.md) -- una opció entre diverses
- [ChoiceLine](choice-line.md) -- una opció entre diverses, mostrada en una línia
- [ChoiceField](choice-field.md) -- una línia d'opcions amb el seu rètol
- [DropDown](drop-down.md) -- una llista que es desplega sota una línia
- [ColorSelector](color-selector.md) -- un color de primer pla i un de fons triats entre els setze

## Llistes i arbres

- [ListViewer](list-viewer.md) -- una llista amb desplaçament i un cursor
- [TreeView](tree-view.md) -- un arbre que obre i tanca les seves branques
- [HistoryList](history-list.md) -- les línies escrites abans, i la `History` que hi ha al darrere
- [FileList](file-list.md) -- els fitxers d'un directori, per a un diàleg de fitxers
- [FileDialog](file-dialog.md) -- obrir o desar un fitxer

## Dates i hores

- [DateField](date-field.md) -- una data escrita per parts, amb un botó de calendari
- [DateButton](date-button.md) -- un botó que desplega un calendari, i el `Calendar` que conté
- [TimeField](time-field.md) -- una hora escrita per parts, amb un botó de selector
- [TimeButton](time-button.md) -- un botó que desplega un selector d'hora

## Quadres de diàleg i agrupació

- [Modal](modal.md) -- una caixa amb marc que es queda el teclat fins que es tanca
- [Dialog](dialog.md) -- un modal amb una fila de botons i una resposta
- [GroupBox](group-box.md) -- un marc amb un rètol al voltant de controls relacionats
- [ScrollBar](scroll-bar.md) -- una barra amb fletxes i un cursor de la barra
- [TabView](tab-view.md) -- pàgines darrere de pestanyes, i la `TabPage` que n'és una
- [TabStrip](tab-strip.md) -- una fila de pestanyes tota sola

## Disposicions

- [HorizontalLayout](horizontal-layout.md) -- fills un al costat de l'altre
- [VerticalLayout](vertical-layout.md) -- fills un sota l'altre
- [GridLayout](grid-layout.md) -- fills en files i columnes
- [DockLayout](dock-layout.md) -- fills acoblats a les vores, un omplint la resta
- [StackLayout](stack-layout.md) -- fills un damunt de l'altre, un de visible
- [Spacer](spacer.md) -- espai buit que una disposició estira

## Finestres

- [Desktop](desktop.md) -- la capa on viuen les finestres
- [Window](window.md) -- una finestra amb marc que es mou, canvia de mida i s'amplia
- [WindowList](window-list.md) -- les finestres obertes com a llista
- [WindowStrip](window-strip.md) -- les finestres obertes com a fila de pestanyes
- [WindowManagerDialog](window-manager-dialog.md) -- el diàleg que llista, canvia i tanca finestres

## Menús

- [MenuBar](menu-bar.md) -- la fila de menús, amb `SubMenu`, `MenuItem` i `MenuLine`
- [MenuBox](menu-box.md) -- el quadre que desplega un menú
- [PopupMenu](popup-menu.md) -- un menú mostrat a qualsevol lloc que respon l'entrada triada
- [ContextMenu](context-menu.md) -- el menú del clic amb el botó dret

## Informació a l'usuari i temps

- [ProgressBar](progress-bar.md) -- quina part d'una feina s'ha fet
- [Spinner](spinner.md) -- feina en curs, de durada desconeguda
- [Toast](toast.md) -- un missatge breu que desapareix tot sol
- [Timer](timer.md) -- un tic cada cert temps, declarat en marcatge
- [OptionStrip](option-strip.md) -- interruptors al llarg de la vora d'un marc

## Construir-ne un de propi

- [Control](control.md) -- la base de tots els controls als quals arriba el teclat d'un diàleg
- [Cluster](cluster.md) -- la base de les caselles de selecció i els botons d'opció
- [Widget](widget.md) -- la base de navkit de tot el que hi ha a la pantalla
- [Tooltip](tooltip.md) -- la indicació que es mostra sobre un giny
