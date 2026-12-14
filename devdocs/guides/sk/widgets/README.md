<!-- source: 89d12b181222 -->
# Prehliadka widgetov

Každý widget, ktorý navkit a navml zdieľajú, každý na jednej stránke: ako vyzerá, ako ho deklarovať v `.nml`, ako ho
zostaviť v Pythone a jeho vlastnosti, udalosti a klávesy. Obrázky vykresľuje `tools/widget_shots.py` z vlastného
príkladu v Pythone na každej stránke, vo východiskovej téme Navigatora.

Ako to všetko do seba zapadá, si najprv prečítajte v príručkách
[Dialógové okná a ovládacie prvky](../09-dialogs-and-controls.md) a [Widgety z Pythonu](../11-widgets-from-python.md).

## Text a tlačidlá

- [StaticText](static-text.md) -- text, ktorý nikdy nezíska fokus, zalomený alebo nie
- [Label](label.md) -- popis, ktorého označené písmeno presunie fokus na iný ovládací prvok
- [Button](button.md) -- tlačidlo: príkaz alebo kliknutie na obsluhu
- [ButtonRow](button-row.md) -- vlastné tlačidlá dialógového okna, vycentrované v rade

## Vstup

- [InputLine](input-line.md) -- jeden riadok upraviteľného textu
- [Field](field.md) -- popis, vstupný riadok a tlačidlo histórie v rade
- [MaskedLine](masked-line.md) -- riadok, ktorý prijme len to, čo dovolí jeho maska
- [MaskedField](masked-field.md) -- riadok s maskou a jeho popis
- [HexLine](hex-line.md) -- bajty zadávané šestnástkovo

## Voľby

- [CheckBoxes](check-boxes.md) -- niekoľko prepínačov zapnuté/vypnuté, jedna hodnota z bitov
- [RadioButtons](radio-buttons.md) -- jedna voľba z niekoľkých
- [ChoiceLine](choice-line.md) -- jedna voľba z niekoľkých, zobrazená na jednom riadku
- [ChoiceField](choice-field.md) -- riadok s voľbou a jeho popis
- [DropDown](drop-down.md) -- zoznam, ktorý sa rozbalí pod riadkom
- [ColorSelector](color-selector.md) -- farba popredia a pozadia vybraná zo šestnástich

## Zoznamy a stromy

- [ListViewer](list-viewer.md) -- posúvateľný zoznam s kurzorom
- [TreeView](tree-view.md) -- strom, ktorý otvára a zatvára svoje vetvy
- [HistoryList](history-list.md) -- riadky zadané predtým a `History` za nimi
- [FileList](file-list.md) -- súbory adresára pre dialógové okno súborov
- [FileDialog](file-dialog.md) -- otvorenie alebo uloženie súboru

## Dátumy a časy

- [DateField](date-field.md) -- dátum zadávaný po častiach, s tlačidlom kalendára
- [DateButton](date-button.md) -- tlačidlo, ktoré rozbalí kalendár, a `Calendar` v ňom
- [TimeField](time-field.md) -- čas zadávaný po častiach, s tlačidlom výberu
- [TimeButton](time-button.md) -- tlačidlo, ktoré rozbalí výber času

## Dialógové okná a zoskupovanie

- [Modal](modal.md) -- orámované okno, ktoré drží klávesnicu, kým sa nezatvorí
- [Dialog](dialog.md) -- modálne okno s radom tlačidiel a odpoveďou
- [GroupBox](group-box.md) -- rámik s popisom okolo súvisiacich ovládacích prvkov
- [ScrollBar](scroll-bar.md) -- posuvník so šípkami a jazdcom
- [TabView](tab-view.md) -- stránky za kartami a `TabPage`, ktorá je jednou z nich
- [TabStrip](tab-strip.md) -- samostatný rad kariet

## Rozloženia

- [HorizontalLayout](horizontal-layout.md) -- potomkovia vedľa seba
- [VerticalLayout](vertical-layout.md) -- potomkovia jeden pod druhým
- [GridLayout](grid-layout.md) -- potomkovia v riadkoch a stĺpcoch
- [DockLayout](dock-layout.md) -- potomkovia ukotvení k okrajom, jeden vypĺňa zvyšok
- [StackLayout](stack-layout.md) -- potomkovia na sebe, zobrazený je jeden
- [Spacer](spacer.md) -- prázdne miesto, ktoré rozloženie roztiahne

## Okná

- [Desktop](desktop.md) -- vrstva, na ktorej okná žijú
- [Window](window.md) -- orámované okno, ktoré sa presúva, mení veľkosť a zväčšuje
- [WindowList](window-list.md) -- otvorené okná ako zoznam
- [WindowStrip](window-strip.md) -- otvorené okná ako rad kariet
- [WindowManagerDialog](window-manager-dialog.md) -- dialógové okno, ktoré okná vypíše, prepína a zatvára

## Ponuky

- [MenuBar](menu-bar.md) -- rad ponúk so `SubMenu`, `MenuItem` a `MenuLine`
- [MenuBox](menu-box.md) -- okno, ktoré ponuka rozbalí
- [PopupMenu](popup-menu.md) -- ponuka zobrazená kdekoľvek, ktorá vráti vybranú položku
- [ContextMenu](context-menu.md) -- ponuka na kliknutie pravým tlačidlom

## Spätná väzba a čas

- [ProgressBar](progress-bar.md) -- koľko z úlohy je hotové
- [Spinner](spinner.md) -- prebiehajúca práca neznámej dĺžky
- [Toast](toast.md) -- krátka správa, ktorá sama zmizne
- [Timer](timer.md) -- tik raz za čas, deklarovaný v značkovaní
- [OptionStrip](option-strip.md) -- prepínače pozdĺž okraja rámu

## Vlastný widget

- [Control](control.md) -- základ každého ovládacieho prvku, ku ktorému sa dostane klávesnica dialógového okna
- [Cluster](cluster.md) -- základ začiarkavacích políčok a prepínačov
- [Widget](widget.md) -- základ všetkého na obrazovke v navkit
- [Tooltip](tooltip.md) -- nápoveda zobrazená nad widgetom
