<!-- source: 89d12b181222 -->
# Razstava gradnikov

Vsak gradnik, ki si ga delita navkit in navml, ima svojo stran: kako je videti, kako ga deklarirate v `.nml`, kako
ga sestavite v Pythonu ter njegove lastnosti, dogodki in tipke. Slike izriše `tools/widget_shots.py` iz primera v
Pythonu na vsaki strani, v Navigatorjevi privzeti temi.

Kako se ti deli ujemajo med seboj, najprej preberite v vodnikih [Pogovorna okna in kontrolniki](../09-dialogs-and-controls.md)
in [Gradniki iz Pythona](../11-widgets-from-python.md).

## Besedilo in gumbi

- [StaticText](static-text.md) -- besedilo, ki nikoli ne dobi fokusa, prelomljeno ali ne
- [Label](label.md) -- napis, katerega označena črka da fokus drugemu kontrolniku
- [Button](button.md) -- gumb: ukaz ali klik, ki ga obravnavate sami
- [ButtonRow](button-row.md) -- lastni gumbi pogovornega okna, v vrsti na sredini

## Vnos

- [InputLine](input-line.md) -- ena vrstica besedila, ki ga je mogoče urejati
- [Field](field.md) -- napis, vnosna vrstica in gumb zgodovine v eni vrsti
- [MaskedLine](masked-line.md) -- vrstica, ki sprejme le, kar dovoli njena maska
- [MaskedField](masked-field.md) -- vrstica z masko in njen napis
- [HexLine](hex-line.md) -- bajti, vneseni šestnajstiško

## Izbire

- [CheckBoxes](check-boxes.md) -- več stikal vklop/izklop, ena vrednost iz bitov
- [RadioButtons](radio-buttons.md) -- ena izbira izmed več
- [ChoiceLine](choice-line.md) -- ena izbira izmed več, prikazana v eni vrstici
- [ChoiceField](choice-field.md) -- vrstica z izbiro in njen napis
- [DropDown](drop-down.md) -- seznam, ki se spusti pod vrstico
- [ColorSelector](color-selector.md) -- barva ospredja in ozadja, izbrani izmed šestnajstih

## Seznami in drevesa

- [ListViewer](list-viewer.md) -- seznam, ki se pomika, s kazalcem
- [TreeView](tree-view.md) -- drevo, ki odpira in zapira svoje veje
- [HistoryList](history-list.md) -- prej vnesene vrstice in `History` za njimi
- [FileList](file-list.md) -- datoteke mape, za pogovorno okno datotek
- [FileDialog](file-dialog.md) -- odpiranje ali shranjevanje datoteke

## Datumi in časi

- [DateField](date-field.md) -- datum, vnesen po delih, z gumbom koledarja
- [DateButton](date-button.md) -- gumb, ki spusti koledar, in `Calendar` v njem
- [TimeField](time-field.md) -- čas, vnesen po delih, z gumbom izbirnika
- [TimeButton](time-button.md) -- gumb, ki spusti izbirnik časa

## Pogovorna okna in združevanje

- [Modal](modal.md) -- okno z okvirjem, ki zaseže tipkovnico, dokler se ne zapre
- [Dialog](dialog.md) -- modalno okno z vrsto gumbov in odgovorom
- [GroupBox](group-box.md) -- okvir z napisom okrog sorodnih kontrolnikov
- [ScrollBar](scroll-bar.md) -- trak s puščicama in drsnikom
- [TabView](tab-view.md) -- strani za zavihki in `TabPage`, ki je ena izmed njih
- [TabStrip](tab-strip.md) -- samostojna vrsta zavihkov

## Postavitve

- [HorizontalLayout](horizontal-layout.md) -- otroci drug ob drugem
- [VerticalLayout](vertical-layout.md) -- otroci drug pod drugim
- [GridLayout](grid-layout.md) -- otroci v vrsticah in stolpcih
- [DockLayout](dock-layout.md) -- otroci, pripeti k robovom, eden zapolni preostanek
- [StackLayout](stack-layout.md) -- otroci drug na drugem, prikazan je eden
- [Spacer](spacer.md) -- prazen prostor, ki ga postavitev raztegne

## Okna

- [Desktop](desktop.md) -- plast, na kateri živijo okna
- [Window](window.md) -- okno z okvirjem, ki ga lahko premikate, mu spreminjate velikost in ga povečate
- [WindowList](window-list.md) -- odprta okna kot seznam
- [WindowStrip](window-strip.md) -- odprta okna kot vrsta zavihkov
- [WindowManagerDialog](window-manager-dialog.md) -- pogovorno okno, ki okna navede, preklaplja med njimi in jih zapira

## Meniji

- [MenuBar](menu-bar.md) -- vrsta menijev, s `SubMenu`, `MenuItem` in `MenuLine`
- [MenuBox](menu-box.md) -- okvir, ki ga meni spusti
- [PopupMenu](popup-menu.md) -- meni, prikazan kjer koli, ki odgovori z izbrano postavko
- [ContextMenu](context-menu.md) -- meni desnega klika

## Povratne informacije in čas

- [ProgressBar](progress-bar.md) -- koliko opravila je narejenega
- [Spinner](spinner.md) -- delo, ki teče in mu ne poznamo dolžine
- [Toast](toast.md) -- kratko sporočilo, ki samo izgine
- [Timer](timer.md) -- tik vsake toliko časa, deklariran v oznakah
- [OptionStrip](option-strip.md) -- stikala ob robu okvirja

## Lasten gradnik

- [Control](control.md) -- osnova vsakega kontrolnika, ki ga doseže tipkovnica pogovornega okna
- [Cluster](cluster.md) -- osnova potrditvenih polj in izbirnih gumbov
- [Widget](widget.md) -- navkitova osnova vsega na zaslonu
- [Tooltip](tooltip.md) -- namig, prikazan nad gradnikom
