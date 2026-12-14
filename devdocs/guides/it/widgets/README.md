<!-- source: 89d12b181222 -->
# Vetrina dei widget

Ogni widget che navkit e navml condividono, una pagina ciascuno: com'è fatto, come dichiararlo in `.nml`, come
costruirlo in Python, e le sue proprietà, i suoi eventi e i suoi tasti. Le immagini sono disegnate dall'esempio Python
di ciascuna pagina, nel tema predefinito di Navigator, da `tools/widget_shots.py`.

Leggi prima [Finestre di dialogo e controlli](../09-dialogs-and-controls.md) e [Widget da Python](../11-widgets-from-python.md)
per capire come questi pezzi si combinano.

## Testo e pulsanti

- [StaticText](static-text.md) -- testo che non riceve mai il focus, a capo automatico o no
- [Label](label.md) -- una didascalia la cui lettera segnata porta il focus su un altro controllo
- [Button](button.md) -- un pulsante: un comando, o un clic da gestire
- [ButtonRow](button-row.md) -- i pulsanti propri di una finestra di dialogo, centrati in una fila

## Input

- [InputLine](input-line.md) -- una riga di testo modificabile
- [Field](field.md) -- una didascalia, una riga di input e un pulsante della cronologia in fila
- [MaskedLine](masked-line.md) -- una riga che accetta solo ciò che la sua maschera permette
- [MaskedField](masked-field.md) -- una riga con maschera con la sua didascalia
- [HexLine](hex-line.md) -- byte digitati in esadecimale

## Scelte

- [CheckBoxes](check-boxes.md) -- diversi interruttori acceso/spento, un unico valore di bit
- [RadioButtons](radio-buttons.md) -- una scelta tra diverse
- [ChoiceLine](choice-line.md) -- una scelta tra diverse, mostrata su una riga
- [ChoiceField](choice-field.md) -- una riga di scelta con la sua didascalia
- [DropDown](drop-down.md) -- un elenco che si apre sotto una riga
- [ColorSelector](color-selector.md) -- un colore di primo piano e uno di sfondo scelti tra i sedici

## Elenchi e alberi

- [ListViewer](list-viewer.md) -- un elenco scorrevole con un cursore
- [TreeView](tree-view.md) -- un albero che apre e chiude i suoi rami
- [HistoryList](history-list.md) -- le righe digitate prima, e il `History` che sta dietro
- [FileList](file-list.md) -- i file di una directory, per una finestra di dialogo dei file
- [FileDialog](file-dialog.md) -- aprire o salvare un file

## Date e orari

- [DateField](date-field.md) -- una data digitata per parti, con un pulsante del calendario
- [DateButton](date-button.md) -- un pulsante che apre un calendario, e il `Calendar` al suo interno
- [TimeField](time-field.md) -- un orario digitato per parti, con un pulsante del selettore
- [TimeButton](time-button.md) -- un pulsante che apre un selettore dell'orario

## Finestre di dialogo e raggruppamento

- [Modal](modal.md) -- un riquadro con cornice che prende la tastiera finché non si chiude
- [Dialog](dialog.md) -- un modale con una fila di pulsanti e una risposta
- [GroupBox](group-box.md) -- una cornice con una didascalia attorno a controlli correlati
- [ScrollBar](scroll-bar.md) -- una barra con frecce e un cursore della barra
- [TabView](tab-view.md) -- pagine dietro le schede, e il `TabPage` che ne è una
- [TabStrip](tab-strip.md) -- una fila di schede a sé stante

## Layout

- [HorizontalLayout](horizontal-layout.md) -- figli uno accanto all'altro
- [VerticalLayout](vertical-layout.md) -- figli uno sotto l'altro
- [GridLayout](grid-layout.md) -- figli in righe e colonne
- [DockLayout](dock-layout.md) -- figli agganciati ai bordi, uno che riempie il resto
- [StackLayout](stack-layout.md) -- figli uno sopra l'altro, uno visibile
- [Spacer](spacer.md) -- spazio vuoto che un layout allarga

## Finestre

- [Desktop](desktop.md) -- lo strato su cui vivono le finestre
- [Window](window.md) -- una finestra con cornice che si sposta, si ridimensiona e si ingrandisce
- [WindowList](window-list.md) -- le finestre aperte come elenco
- [WindowStrip](window-strip.md) -- le finestre aperte come fila di schede
- [WindowManagerDialog](window-manager-dialog.md) -- la finestra di dialogo che elenca, cambia e chiude le finestre

## Menu

- [MenuBar](menu-bar.md) -- la fila dei menu, con `SubMenu`, `MenuItem` e `MenuLine`
- [MenuBox](menu-box.md) -- il riquadro che un menu apre
- [PopupMenu](popup-menu.md) -- un menu mostrato ovunque che risponde con la voce scelta
- [ContextMenu](context-menu.md) -- il menu del clic destro

## Riscontro e tempo

- [ProgressBar](progress-bar.md) -- quanto di un lavoro è fatto
- [Spinner](spinner.md) -- lavoro in corso, di durata sconosciuta
- [Toast](toast.md) -- un breve messaggio che scompare da solo
- [Timer](timer.md) -- un tick a intervalli regolari, dichiarato nel markup
- [OptionStrip](option-strip.md) -- interruttori lungo il bordo di una cornice

## Costruire i propri

- [Control](control.md) -- la base di ogni controllo che la tastiera di una finestra di dialogo raggiunge
- [Cluster](cluster.md) -- la base delle caselle di controllo e dei pulsanti di opzione
- [Widget](widget.md) -- la base di navkit per tutto ciò che sta sullo schermo
- [Tooltip](tooltip.md) -- il tooltip mostrato sopra un widget
