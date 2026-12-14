<!-- source: 89d12b181222 -->
# Widgetshowroom

Elke widget die navkit en navml delen, met een eigen pagina: hoe hij eruitziet, hoe u hem declareert in `.nml`, hoe u
hem in Python bouwt, en zijn eigenschappen, events en toetsen. De afbeeldingen worden door `tools/widget_shots.py`
getekend uit het eigen Python-voorbeeld van elke pagina, in het standaardthema van Navigator.

Lees eerst [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md) en
[Widgets vanuit Python](../11-widgets-from-python.md) voor hoe deze samenhangen.

## Tekst en knoppen

- [StaticText](static-text.md) -- tekst die nooit de focus krijgt, al dan niet afgebroken
- [Label](label.md) -- een opschrift waarvan de gemarkeerde letter de focus naar een ander besturingselement brengt
- [Button](button.md) -- een drukknop: een opdracht, of een klik om af te handelen
- [ButtonRow](button-row.md) -- de eigen knoppen van een dialoogvenster, gecentreerd in een rij

## Invoer

- [InputLine](input-line.md) -- één regel bewerkbare tekst
- [Field](field.md) -- een opschrift, een invoerregel en een geschiedenisknop op een rij
- [MaskedLine](masked-line.md) -- een regel die alleen aanneemt wat zijn masker toestaat
- [MaskedField](masked-field.md) -- een gemaskeerde regel met zijn opschrift
- [HexLine](hex-line.md) -- bytes, hexadecimaal getypt

## Keuzes

- [CheckBoxes](check-boxes.md) -- meerdere aan/uit-schakelaars, één waarde van bits
- [RadioButtons](radio-buttons.md) -- één keuze uit meerdere
- [ChoiceLine](choice-line.md) -- één keuze uit meerdere, getoond op één regel
- [ChoiceField](choice-field.md) -- een keuzeregel met zijn opschrift
- [DropDown](drop-down.md) -- een lijst die onder een regel openklapt
- [ColorSelector](color-selector.md) -- een voor- en achtergrondkleur, gekozen uit de zestien

## Lijsten en bomen

- [ListViewer](list-viewer.md) -- een scrollende lijst met een cursor
- [TreeView](tree-view.md) -- een boom die zijn takken opent en sluit
- [HistoryList](history-list.md) -- de eerder getypte regels, en de `History` erachter
- [FileList](file-list.md) -- de bestanden van een map, voor een bestandsdialoogvenster
- [FileDialog](file-dialog.md) -- een bestand openen of opslaan

## Datums en tijden

- [DateField](date-field.md) -- een datum, in delen getypt, met een kalenderknop
- [DateButton](date-button.md) -- een knop die een kalender openklapt, en de `Calendar` daarin
- [TimeField](time-field.md) -- een tijd, in delen getypt, met een kiezerknop
- [TimeButton](time-button.md) -- een knop die een tijdkiezer openklapt

## Dialoogvensters en groeperen

- [Modal](modal.md) -- een omkaderd venster dat het toetsenbord vasthoudt tot het sluit
- [Dialog](dialog.md) -- een modaal venster met een rij knoppen en een antwoord
- [GroupBox](group-box.md) -- een kader met een opschrift rond samenhangende besturingselementen
- [ScrollBar](scroll-bar.md) -- een balk met pijlen en een schuifblokje
- [TabView](tab-view.md) -- pagina's achter tabbladen, en de `TabPage` die er één is
- [TabStrip](tab-strip.md) -- een rij tabbladen op zichzelf

## Lay-outs

- [HorizontalLayout](horizontal-layout.md) -- kinderen naast elkaar
- [VerticalLayout](vertical-layout.md) -- kinderen onder elkaar
- [GridLayout](grid-layout.md) -- kinderen in rijen en kolommen
- [DockLayout](dock-layout.md) -- kinderen tegen de randen gedokt, één die de rest vult
- [StackLayout](stack-layout.md) -- kinderen op elkaar gestapeld, één getoond
- [Spacer](spacer.md) -- lege ruimte die een lay-out uitrekt

## Vensters

- [Desktop](desktop.md) -- de laag waarop vensters leven
- [Window](window.md) -- een omkaderd venster dat verplaatst, van grootte verandert en zoomt
- [WindowList](window-list.md) -- de open vensters als lijst
- [WindowStrip](window-strip.md) -- de open vensters als rij tabbladen
- [WindowManagerDialog](window-manager-dialog.md) -- het dialoogvenster dat vensters opsomt, wisselt en sluit

## Menu's

- [MenuBar](menu-bar.md) -- de rij menu's, met `SubMenu`, `MenuItem` en `MenuLine`
- [MenuBox](menu-box.md) -- het vak dat een menu openklapt
- [PopupMenu](popup-menu.md) -- een menu dat overal getoond kan worden en het gekozen item als antwoord geeft
- [ContextMenu](context-menu.md) -- het menu van de rechtsklik

## Terugkoppeling en tijd

- [ProgressBar](progress-bar.md) -- hoeveel van een taak gedaan is
- [Spinner](spinner.md) -- werk dat bezig is, van onbekende duur
- [Toast](toast.md) -- een kort bericht dat vanzelf verdwijnt
- [Timer](timer.md) -- af en toe een tik, gedeclareerd in opmaak
- [OptionStrip](option-strip.md) -- schakelaars langs de rand van een kader

## Zelf bouwen

- [Control](control.md) -- de basis van elk besturingselement dat het toetsenbord van een dialoogvenster bereikt
- [Cluster](cluster.md) -- de basis van selectievakjes en keuzerondjes
- [Widget](widget.md) -- de basis van navkit voor alles op het scherm
- [Tooltip](tooltip.md) -- de hint die boven een widget verschijnt
