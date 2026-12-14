<!-- source: 89d12b181222 -->
# Přehlídka widgetů

Každý widget, který navkit a navml sdílejí, na jedné stránce: jak vypadá, jak ho deklarovat v `.nml`, jak ho sestavit
v Pythonu a jaké má vlastnosti, události a klávesy. Obrázky vykresluje `tools/widget_shots.py` z vlastního příkladu
v Pythonu na každé stránce, ve výchozím motivu Navigatoru.

Jak to do sebe zapadá, si nejprve přečtěte v příručkách [Dialogová okna a ovládací prvky](../09-dialogs-and-controls.md)
a [Widgety z Pythonu](../11-widgets-from-python.md).

## Text a tlačítka

- [StaticText](static-text.md) -- text, který nikdy nedostane fokus, zalomený nebo ne
- [Label](label.md) -- popisek, jehož označené písmeno přesune fokus na jiný ovládací prvek
- [Button](button.md) -- tlačítko: příkaz, nebo kliknutí k obsloužení
- [ButtonRow](button-row.md) -- vlastní tlačítka dialogového okna, vystředěná v řadě

## Vstup

- [InputLine](input-line.md) -- jeden řádek upravitelného textu
- [Field](field.md) -- popisek, vstupní řádek a tlačítko historie v řadě
- [MaskedLine](masked-line.md) -- řádek, který přijme jen to, co dovolí jeho maska
- [MaskedField](masked-field.md) -- maskovaný řádek s popiskem
- [HexLine](hex-line.md) -- bajty psané šestnáctkově

## Volby

- [CheckBoxes](check-boxes.md) -- několik přepínačů zapnuto/vypnuto, jedna hodnota z bitů
- [RadioButtons](radio-buttons.md) -- jedna volba z několika
- [ChoiceLine](choice-line.md) -- jedna volba z několika, zobrazená na jednom řádku
- [ChoiceField](choice-field.md) -- řádek s volbou a jeho popisek
- [DropDown](drop-down.md) -- seznam, který se rozbalí pod řádkem
- [ColorSelector](color-selector.md) -- barva popředí a pozadí vybraná ze šestnácti

## Seznamy a stromy

- [ListViewer](list-viewer.md) -- posouvaný seznam s kurzorem
- [TreeView](tree-view.md) -- strom, který otevírá a zavírá své větve
- [HistoryList](history-list.md) -- dříve napsané řádky a `History` za nimi
- [FileList](file-list.md) -- soubory adresáře, pro dialogové okno souborů
- [FileDialog](file-dialog.md) -- otevření nebo uložení souboru

## Data a časy

- [DateField](date-field.md) -- datum psané po částech, s tlačítkem kalendáře
- [DateButton](date-button.md) -- tlačítko, které rozbalí kalendář, a `Calendar` v něm
- [TimeField](time-field.md) -- čas psaný po částech, s tlačítkem výběru času
- [TimeButton](time-button.md) -- tlačítko, které rozbalí výběr času

## Dialogová okna a seskupování

- [Modal](modal.md) -- okno v rámečku, které drží klávesnici, dokud se nezavře
- [Dialog](dialog.md) -- modální okno s řadou tlačítek a s odpovědí
- [GroupBox](group-box.md) -- rámeček s popiskem kolem souvisejících ovládacích prvků
- [ScrollBar](scroll-bar.md) -- pruh se šipkami a jezdcem
- [TabView](tab-view.md) -- stránky za kartami a `TabPage`, která je jednou z nich
- [TabStrip](tab-strip.md) -- samostatná řada karet

## Rozvržení

- [HorizontalLayout](horizontal-layout.md) -- potomci vedle sebe
- [VerticalLayout](vertical-layout.md) -- potomci pod sebou
- [GridLayout](grid-layout.md) -- potomci v řádcích a sloupcích
- [DockLayout](dock-layout.md) -- potomci ukotvení k okrajům, jeden vyplňuje zbytek
- [StackLayout](stack-layout.md) -- potomci na sobě, jeden zobrazený
- [Spacer](spacer.md) -- prázdné místo, které rozvržení roztáhne

## Okna

- [Desktop](desktop.md) -- vrstva, na které žijí okna
- [Window](window.md) -- okno v rámečku, které se přesouvá, mění velikost a zvětšuje
- [WindowList](window-list.md) -- otevřená okna jako seznam
- [WindowStrip](window-strip.md) -- otevřená okna jako řada karet
- [WindowManagerDialog](window-manager-dialog.md) -- dialogové okno, které okna vypisuje, přepíná a zavírá

## Nabídky

- [MenuBar](menu-bar.md) -- řada nabídek, se `SubMenu`, `MenuItem` a `MenuLine`
- [MenuBox](menu-box.md) -- okénko, které nabídka rozbalí
- [PopupMenu](popup-menu.md) -- nabídka zobrazená kdekoli, která odpoví zvolenou položkou
- [ContextMenu](context-menu.md) -- nabídka na kliknutí pravým tlačítkem

## Zpětná vazba a čas

- [ProgressBar](progress-bar.md) -- kolik z úlohy je hotovo
- [Spinner](spinner.md) -- probíhající práce neznámé délky
- [Toast](toast.md) -- krátká zpráva, která sama zmizí
- [Timer](timer.md) -- tik jednou za čas, deklarovaný ve značkování
- [OptionStrip](option-strip.md) -- přepínače podél okraje rámečku

## Vlastní widget

- [Control](control.md) -- základ každého ovládacího prvku, na který dosáhne klávesnice dialogového okna
- [Cluster](cluster.md) -- základ zaškrtávacích polí a přepínačů
- [Widget](widget.md) -- základ všeho na obrazovce v navkit
- [Tooltip](tooltip.md) -- tip zobrazený nad widgetem
