<!-- source: 89d12b181222 -->
# Mostrario de widgets

Todos os widgets que comparten navkit e navml, unha páxina cada un: que aspecto ten, como se declara en `.nml`, como
se constrúe en Python, e as súas propiedades, eventos e teclas. As imaxes píntaas `tools/widget_shots.py` a partir
do propio exemplo en Python de cada páxina, no tema predeterminado de Navigator.

Lea primeiro [Caixas de diálogo e controis](../09-dialogs-and-controls.md) e [Widgets desde
Python](../11-widgets-from-python.md) para ver como encaixan entre si.

## Texto e botóns

- [StaticText](static-text.md) -- texto que nunca recibe o foco, axustado ou non
- [Label](label.md) -- un rótulo cuxa letra marcada pon o foco noutro control
- [Button](button.md) -- un botón de pulsar: unha orde, ou un clic que manexar
- [ButtonRow](button-row.md) -- os botóns propios dunha caixa de diálogo, centrados nunha fila

## Entrada

- [InputLine](input-line.md) -- unha liña de texto editable
- [Field](field.md) -- un rótulo, unha liña de entrada e un botón de historial nunha fila
- [MaskedLine](masked-line.md) -- unha liña que só admite o que permite a súa máscara
- [MaskedField](masked-field.md) -- unha liña con máscara co seu rótulo
- [HexLine](hex-line.md) -- bytes tecleados en hexadecimal

## Opcións

- [CheckBoxes](check-boxes.md) -- varios interruptores de activar/desactivar, un só valor de bits
- [RadioButtons](radio-buttons.md) -- unha opción entre varias
- [ChoiceLine](choice-line.md) -- unha opción entre varias, mostrada nunha liña
- [ChoiceField](choice-field.md) -- unha liña de escolla co seu rótulo
- [DropDown](drop-down.md) -- unha lista que se desprega debaixo dunha liña
- [ColorSelector](color-selector.md) -- unha cor de primeiro plano e outra de fondo escollidas entre as dezaseis

## Listas e árbores

- [ListViewer](list-viewer.md) -- unha lista con desprazamento e cun cursor
- [TreeView](tree-view.md) -- unha árbore que abre e pecha as súas pólas
- [HistoryList](history-list.md) -- as liñas tecleadas antes, e o `History` que hai detrás delas
- [FileList](file-list.md) -- os ficheiros dun directorio, para unha caixa de diálogo de ficheiros
- [FileDialog](file-dialog.md) -- abrir ou gardar un ficheiro

## Datas e horas

- [DateField](date-field.md) -- unha data tecleada por partes, cun botón de calendario
- [DateButton](date-button.md) -- un botón que desprega un calendario, e o `Calendar` que hai nel
- [TimeField](time-field.md) -- unha hora tecleada por partes, cun botón selector
- [TimeButton](time-button.md) -- un botón que desprega un selector de hora

## Caixas de diálogo e agrupación

- [Modal](modal.md) -- unha caixa con marco que toma o teclado ata que se pecha
- [Dialog](dialog.md) -- unha xanela modal cunha fila de botóns e unha resposta
- [GroupBox](group-box.md) -- un marco cun rótulo arredor de controis relacionados
- [ScrollBar](scroll-bar.md) -- unha barra con frechas e un indicador de posición
- [TabView](tab-view.md) -- páxinas detrás de lapelas, e o `TabPage` que é unha delas
- [TabStrip](tab-strip.md) -- unha fila de lapelas soa

## Disposicións

- [HorizontalLayout](horizontal-layout.md) -- os fillos un ao lado doutro
- [VerticalLayout](vertical-layout.md) -- os fillos un debaixo doutro
- [GridLayout](grid-layout.md) -- os fillos en filas e columnas
- [DockLayout](dock-layout.md) -- os fillos acoplados aos bordos, un enchendo o resto
- [StackLayout](stack-layout.md) -- os fillos uns enriba dos outros, un á vista
- [Spacer](spacer.md) -- espazo baleiro que estira unha disposición

## Xanelas

- [Desktop](desktop.md) -- a capa na que viven as xanelas
- [Window](window.md) -- unha xanela con marco que se move, cambia de tamaño e se amplía
- [WindowList](window-list.md) -- as xanelas abertas como unha lista
- [WindowStrip](window-strip.md) -- as xanelas abertas como unha fila de lapelas
- [WindowManagerDialog](window-manager-dialog.md) -- a caixa de diálogo que lista, alterna e pecha as xanelas

## Menús

- [MenuBar](menu-bar.md) -- a fila de menús, con `SubMenu`, `MenuItem` e `MenuLine`
- [MenuBox](menu-box.md) -- a caixa que desprega un menú
- [PopupMenu](popup-menu.md) -- un menú mostrado en calquera parte que responde coa entrada escollida
- [ContextMenu](context-menu.md) -- o menú do clic co botón dereito

## Información ao usuario e tempo

- [ProgressBar](progress-bar.md) -- canto dun traballo está feito
- [Spinner](spinner.md) -- traballo en curso, de duración descoñecida
- [Toast](toast.md) -- unha mensaxe curta que desaparece soa
- [Timer](timer.md) -- un tic cada certo tempo, declarado no marcado
- [OptionStrip](option-strip.md) -- interruptores ao longo do bordo dun marco

## Construír un propio

- [Control](control.md) -- a base de todo control ao que chega o teclado dunha caixa de diálogo
- [Cluster](cluster.md) -- a base das caixas de verificación e dos botóns de opción
- [Widget](widget.md) -- a base de navkit para todo o que hai na pantalla
- [Tooltip](tooltip.md) -- a indicación que se mostra sobre un widget
