<!-- source: 89d12b181222 -->
# Widget showroom

Alle widgetene navkit og navml deler, én side hver: hvordan den ser ut, hvordan du deklarerer den i `.nml`, hvordan du
bygger den i Python, og egenskapene, hendelsene og tastene dens. Bildene tegnes av `tools/widget_shots.py` fra hver
sides eget Python-eksempel, i Navigators standardtema.

Les [Dialogbokser og kontroller](../09-dialogs-and-controls.md) og [Widgeter fra Python](../11-widgets-from-python.md)
først for å se hvordan de henger sammen.

## Tekst og knapper

- [StaticText](static-text.md) -- tekst som aldri får fokus, med eller uten linjebryting
- [Label](label.md) -- en tekst der den markerte bokstaven gir fokus til en annen kontroll
- [Button](button.md) -- en trykknapp: en kommando, eller et klikk å behandle
- [ButtonRow](button-row.md) -- dialogboksens egne knapper, sentrert på en rad

## Inndata

- [InputLine](input-line.md) -- én linje med redigerbar tekst
- [Field](field.md) -- en tekst, en inndatalinje og en historikknapp på en rad
- [MaskedLine](masked-line.md) -- en linje som bare tar imot det masken tillater
- [MaskedField](masked-field.md) -- en maskert linje med teksten sin
- [HexLine](hex-line.md) -- byte skrevet heksadesimalt

## Valg

- [CheckBoxes](check-boxes.md) -- flere av/på-brytere, én verdi av biter
- [RadioButtons](radio-buttons.md) -- ett valg blant flere
- [ChoiceLine](choice-line.md) -- ett valg blant flere, vist på én linje
- [ChoiceField](choice-field.md) -- en valglinje med teksten sin
- [DropDown](drop-down.md) -- en liste som foldes ut under en linje
- [ColorSelector](color-selector.md) -- en forgrunns- og bakgrunnsfarge valgt blant de seksten

## Lister og trær

- [ListViewer](list-viewer.md) -- en rullende liste med en markør
- [TreeView](tree-view.md) -- et tre som åpner og lukker grenene sine
- [HistoryList](history-list.md) -- linjene som er skrevet før, og `History` bak dem
- [FileList](file-list.md) -- filene i en katalog, for en fildialogboks
- [FileDialog](file-dialog.md) -- åpne eller lagre en fil

## Datoer og klokkeslett

- [DateField](date-field.md) -- en dato skrevet inn i deler, med en kalenderknapp
- [DateButton](date-button.md) -- en knapp som folder ut en kalender, og `Calendar` i den
- [TimeField](time-field.md) -- et klokkeslett skrevet inn i deler, med en velgerknapp
- [TimeButton](time-button.md) -- en knapp som folder ut en klokkeslettvelger

## Dialogbokser og gruppering

- [Modal](modal.md) -- en boks med ramme som tar tastaturet til den lukkes
- [Dialog](dialog.md) -- en modal med en rad knapper og et svar
- [GroupBox](group-box.md) -- en ramme med en tekst rundt kontroller som hører sammen
- [ScrollBar](scroll-bar.md) -- et felt med piler og en glidebryter
- [TabView](tab-view.md) -- sider bak faner, og `TabPage` som er én av dem
- [TabStrip](tab-strip.md) -- en rad faner for seg selv

## Oppsett

- [HorizontalLayout](horizontal-layout.md) -- barn side ved side
- [VerticalLayout](vertical-layout.md) -- barn under hverandre
- [GridLayout](grid-layout.md) -- barn i rader og kolonner
- [DockLayout](dock-layout.md) -- barn festet til kantene, ett som fyller resten
- [StackLayout](stack-layout.md) -- barn oppå hverandre, ett vist
- [Spacer](spacer.md) -- tomrom som et oppsett strekker

## Vinduer

- [Desktop](desktop.md) -- laget vinduene lever på
- [Window](window.md) -- et vindu med ramme som flyttes, endrer størrelse og zoomes
- [WindowList](window-list.md) -- de åpne vinduene som en liste
- [WindowStrip](window-strip.md) -- de åpne vinduene som en rad faner
- [WindowManagerDialog](window-manager-dialog.md) -- dialogboksen som lister opp, bytter mellom og lukker vinduer

## Menyer

- [MenuBar](menu-bar.md) -- raden av menyer, med `SubMenu`, `MenuItem` og `MenuLine`
- [MenuBox](menu-box.md) -- boksen en meny trekker ned
- [PopupMenu](popup-menu.md) -- en meny vist hvor som helst som svarer med valget som ble gjort
- [ContextMenu](context-menu.md) -- høyreklikkmenyen

## Tilbakemelding og tid

- [ProgressBar](progress-bar.md) -- hvor mye av en jobb som er gjort
- [Spinner](spinner.md) -- arbeid som pågår, av ukjent lengde
- [Toast](toast.md) -- en kort melding som forsvinner av seg selv
- [Timer](timer.md) -- et tikk med jevne mellomrom, deklarert i markering
- [OptionStrip](option-strip.md) -- brytere langs kanten av en ramme

## Bygge din egen

- [Control](control.md) -- grunnlaget for hver kontroll tastaturet i en dialogboks når
- [Cluster](cluster.md) -- grunnlaget for avmerkingsbokser og alternativknapper
- [Widget](widget.md) -- navkits grunnlag for alt på skjermen
- [Tooltip](tooltip.md) -- hintet som vises over en widget
