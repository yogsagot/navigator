<!-- source: 89d12b181222 -->
# Izložba widgeta

Svaki widget koji navkit i navml dijele, svaki na svojoj stranici: kako izgleda, kako ga deklarirati u `.nml`, kako ga izgraditi u Pythonu te njegova svojstva, događaji i tipke. Slike iscrtava `tools/widget_shots.py` iz vlastitog Python primjera svake stranice, u Navigatorovoj zadanoj temi.

Najprije pročitajte [Dijaloški okviri i kontrole](../09-dialogs-and-controls.md) i [Widgeti iz Pythona](../11-widgets-from-python.md) kako biste vidjeli kako se sve to slaže.

## Tekst i gumbi

- [StaticText](static-text.md) -- tekst koji nikad ne dobiva fokus, prelomljen ili ne
- [Label](label.md) -- natpis čije označeno slovo daje fokus drugoj kontroli
- [Button](button.md) -- gumb za pritisak: naredba ili klik koji se obrađuje
- [ButtonRow](button-row.md) -- vlastiti gumbi dijaloškog okvira, centrirani u retku

## Unos

- [InputLine](input-line.md) -- jedan redak teksta koji se može uređivati
- [Field](field.md) -- natpis, redak za unos i gumb povijesti u jednom retku
- [MaskedLine](masked-line.md) -- redak koji prima samo ono što njegova maska dopušta
- [MaskedField](masked-field.md) -- maskirani redak sa svojim natpisom
- [HexLine](hex-line.md) -- bajtovi upisani heksadecimalno

## Izbori

- [CheckBoxes](check-boxes.md) -- nekoliko prekidača uključeno/isključeno, jedna vrijednost od bitova
- [RadioButtons](radio-buttons.md) -- jedan izbor od nekoliko
- [ChoiceLine](choice-line.md) -- jedan izbor od nekoliko, prikazan u jednom retku
- [ChoiceField](choice-field.md) -- redak izbora sa svojim natpisom
- [DropDown](drop-down.md) -- popis koji se otvara ispod retka
- [ColorSelector](color-selector.md) -- boja teksta i pozadine odabrane od šesnaest

## Popisi i stabla

- [ListViewer](list-viewer.md) -- popis koji se pomiče, s pokazivačem
- [TreeView](tree-view.md) -- stablo koje otvara i zatvara svoje grane
- [HistoryList](history-list.md) -- prethodno upisani retci i `History` iza njih
- [FileList](file-list.md) -- datoteke jedne mape, za dijaloški okvir datoteka
- [FileDialog](file-dialog.md) -- otvaranje ili spremanje datoteke

## Datumi i vremena

- [DateField](date-field.md) -- datum upisan po dijelovima, s gumbom kalendara
- [DateButton](date-button.md) -- gumb koji otvara kalendar i `Calendar` u njemu
- [TimeField](time-field.md) -- vrijeme upisano po dijelovima, s gumbom birača
- [TimeButton](time-button.md) -- gumb koji otvara birač vremena

## Dijaloški okviri i grupiranje

- [Modal](modal.md) -- uokvireni okvir koji drži tipkovnicu dok se ne zatvori
- [Dialog](dialog.md) -- modalni okvir s retkom gumba i odgovorom
- [GroupBox](group-box.md) -- okvir s natpisom oko povezanih kontrola
- [ScrollBar](scroll-bar.md) -- traka sa strelicama i klizačem
- [TabView](tab-view.md) -- stranice iza kartica i `TabPage` koji je jedna od njih
- [TabStrip](tab-strip.md) -- samostalan red kartica

## Rasporedi

- [HorizontalLayout](horizontal-layout.md) -- djeca jedno pokraj drugoga
- [VerticalLayout](vertical-layout.md) -- djeca jedno ispod drugoga
- [GridLayout](grid-layout.md) -- djeca u retcima i stupcima
- [DockLayout](dock-layout.md) -- djeca pričvršćena uz rubove, jedno ispunjava ostatak
- [StackLayout](stack-layout.md) -- djeca jedno na drugome, prikazano jedno
- [Spacer](spacer.md) -- prazan prostor koji raspored rasteže

## Prozori

- [Desktop](desktop.md) -- sloj na kojem prozori žive
- [Window](window.md) -- uokvireni prozor koji se pomiče, mijenja veličinu i uvećava
- [WindowList](window-list.md) -- otvoreni prozori kao popis
- [WindowStrip](window-strip.md) -- otvoreni prozori kao red kartica
- [WindowManagerDialog](window-manager-dialog.md) -- dijaloški okvir koji prikazuje, mijenja i zatvara prozore

## Izbornici

- [MenuBar](menu-bar.md) -- red izbornika, sa `SubMenu`, `MenuItem` i `MenuLine`
- [MenuBox](menu-box.md) -- okvir koji izbornik otvara
- [PopupMenu](popup-menu.md) -- izbornik prikazan bilo gdje koji odgovara odabranom stavkom
- [ContextMenu](context-menu.md) -- izbornik desnog klika

## Povratne informacije i vrijeme

- [ProgressBar](progress-bar.md) -- koliko je posla gotovo
- [Spinner](spinner.md) -- posao u tijeku, nepoznatog trajanja
- [Toast](toast.md) -- kratka poruka koja nestaje sama od sebe
- [Timer](timer.md) -- otkucaj s vremena na vrijeme, deklariran u označavanju
- [OptionStrip](option-strip.md) -- prekidači duž ruba okvira

## Vlastiti widget

- [Control](control.md) -- osnova svake kontrole do koje dopire tipkovnica dijaloškog okvira
- [Cluster](cluster.md) -- osnova potvrdnih okvira i izbornih gumba
- [Widget](widget.md) -- navkitova osnova svega na zaslonu
- [Tooltip](tooltip.md) -- savjet prikazan iznad widgeta
