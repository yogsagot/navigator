<!-- source: 89d12b181222 -->
# Widgetshowroom

Alle de widgets, navkit og navml deler, én side hver: hvordan den ser ud, hvordan den erklæres i `.nml`, hvordan den
bygges i Python, og dens egenskaber, hændelser og taster. Billederne tegnes ud fra hver sides eget Python-eksempel, i
Navigators standardtema, af `tools/widget_shots.py`.

Læs [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md) og [Widgets fra Python](../11-widgets-from-python.md)
først for at se, hvordan de hænger sammen.

## Tekst og knapper

- [StaticText](static-text.md) -- tekst, der aldrig får fokus, ombrudt eller ej
- [Label](label.md) -- en tekst, hvis markerede bogstav giver et andet kontrolelement fokus
- [Button](button.md) -- en trykknap: en kommando eller et klik, der skal håndteres
- [ButtonRow](button-row.md) -- en dialogboks' egne knapper, centreret på en række

## Indtastning

- [InputLine](input-line.md) -- én linje redigerbar tekst
- [Field](field.md) -- en tekst, en inputlinje og en historikknap på en række
- [MaskedLine](masked-line.md) -- en linje, der kun tager imod, hvad dens maske tillader
- [MaskedField](masked-field.md) -- en maskeret linje med sin tekst
- [HexLine](hex-line.md) -- bytes indtastet som hexadecimale tal

## Valg

- [CheckBoxes](check-boxes.md) -- flere til/fra-kontakter, én værdi af bits
- [RadioButtons](radio-buttons.md) -- ét valg blandt flere
- [ChoiceLine](choice-line.md) -- ét valg blandt flere, vist på én linje
- [ChoiceField](choice-field.md) -- en valglinje med sin tekst
- [DropDown](drop-down.md) -- en liste, der foldes ud under en linje
- [ColorSelector](color-selector.md) -- en forgrunds- og baggrundsfarve valgt blandt de seksten

## Lister og træer

- [ListViewer](list-viewer.md) -- en rullende liste med en markør
- [TreeView](tree-view.md) -- et træ, der åbner og lukker sine grene
- [HistoryList](history-list.md) -- de linjer, der er indtastet før, og den `History`, der står bag dem
- [FileList](file-list.md) -- en mappes filer til en fildialog
- [FileDialog](file-dialog.md) -- åbn eller gem en fil

## Datoer og klokkeslæt

- [DateField](date-field.md) -- en dato indtastet i sine dele, med en kalenderknap
- [DateButton](date-button.md) -- en knap, der folder en kalender ud, og den `Calendar`, der er i den
- [TimeField](time-field.md) -- et klokkeslæt indtastet i sine dele, med en vælgerknap
- [TimeButton](time-button.md) -- en knap, der folder en tidsvælger ud

## Dialogbokse og gruppering

- [Modal](modal.md) -- en boks med ramme, der tager tastaturet, indtil den lukkes
- [Dialog](dialog.md) -- en modal med en række knapper og et svar
- [GroupBox](group-box.md) -- en ramme med en tekst om kontrolelementer, der hører sammen
- [ScrollBar](scroll-bar.md) -- en bjælke med pile og en skyder
- [TabView](tab-view.md) -- sider bag faner, og den `TabPage`, der er én af dem
- [TabStrip](tab-strip.md) -- en række faner for sig selv

## Layouts

- [HorizontalLayout](horizontal-layout.md) -- børn side om side
- [VerticalLayout](vertical-layout.md) -- børn under hinanden
- [GridLayout](grid-layout.md) -- børn i rækker og kolonner
- [DockLayout](dock-layout.md) -- børn forankret til kanterne, ét der fylder resten
- [StackLayout](stack-layout.md) -- børn oven på hinanden, ét vist
- [Spacer](spacer.md) -- tomt rum, som et layout strækker

## Vinduer

- [Desktop](desktop.md) -- det lag, vinduerne lever på
- [Window](window.md) -- et vindue med ramme, der kan flyttes, ændre størrelse og zoomes
- [WindowList](window-list.md) -- de åbne vinduer som en liste
- [WindowStrip](window-strip.md) -- de åbne vinduer som en række faner
- [WindowManagerDialog](window-manager-dialog.md) -- dialogboksen, der viser, skifter mellem og lukker vinduer

## Menuer

- [MenuBar](menu-bar.md) -- rækken af menuer, med `SubMenu`, `MenuItem` og `MenuLine`
- [MenuBox](menu-box.md) -- den boks, en menu folder ud
- [PopupMenu](popup-menu.md) -- en menu vist hvor som helst, der svarer med det valgte punkt
- [ContextMenu](context-menu.md) -- højrekliksmenuen

## Tilbagemelding og tid

- [ProgressBar](progress-bar.md) -- hvor meget af et job der er gjort
- [Spinner](spinner.md) -- arbejde i gang, af ukendt længde
- [Toast](toast.md) -- en kort besked, der forsvinder af sig selv
- [Timer](timer.md) -- et tik med jævne mellemrum, erklæret i markup
- [OptionStrip](option-strip.md) -- kontakter langs en rammes kant

## At bygge din egen

- [Control](control.md) -- basen for hvert kontrolelement, en dialogboks' tastatur når
- [Cluster](cluster.md) -- basen for afkrydsningsfelter og radioknapper
- [Widget](widget.md) -- navkits base for alt på skærmen
- [Tooltip](tooltip.md) -- det hint, der vises over en widget
