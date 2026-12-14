<!-- source: 89d12b181222 -->
# Widgetbemutató

Minden widget, amelyen a navkit és a navml osztozik, oldalanként egy: hogyan néz ki, hogyan deklarálható `.nml`
nyelven, hogyan építhető fel Pythonban, valamint a tulajdonságai, eseményei és billentyűi. A képeket a
`tools/widget_shots.py` rajzolja meg az egyes oldalak saját Python-példájából, a Navigator alapértelmezett témájában.

Előbb olvassa el a [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md) és a
[Widgetek Pythonból](../11-widgets-from-python.md) útmutatót, hogy lássa, hogyan illeszkednek ezek egymáshoz.

## Szöveg és gombok

- [StaticText](static-text.md) -- szöveg, amely soha nem kap fókuszt, tördelve vagy anélkül
- [Label](label.md) -- egy felirat, amelynek jelölt betűje egy másik vezérlőelemre viszi a fókuszt
- [Button](button.md) -- nyomógomb: egy parancs, vagy egy kezelendő kattintás
- [ButtonRow](button-row.md) -- a párbeszédablak saját gombjai, egy sorban középre igazítva

## Bevitel

- [InputLine](input-line.md) -- egy sor szerkeszthető szöveg
- [Field](field.md) -- egy felirat, egy beviteli sor és egy előzménygomb egy sorban
- [MaskedLine](masked-line.md) -- egy sor, amely csak azt fogadja el, amit a maszkja megenged
- [MaskedField](masked-field.md) -- egy maszkolt sor a feliratával
- [HexLine](hex-line.md) -- hexadecimálisan begépelt bájtok

## Választások

- [CheckBoxes](check-boxes.md) -- több be/ki kapcsoló, egyetlen bitekből álló érték
- [RadioButtons](radio-buttons.md) -- egy választás több közül
- [ChoiceLine](choice-line.md) -- egy választás több közül, egy sorban megjelenítve
- [ChoiceField](choice-field.md) -- egy választósor a feliratával
- [DropDown](drop-down.md) -- egy lista, amely egy sor alá gördül le
- [ColorSelector](color-selector.md) -- előtér- és háttérszín a tizenhat közül választva

## Listák és fák

- [ListViewer](list-viewer.md) -- görgethető lista kurzorral
- [TreeView](tree-view.md) -- fa, amely kinyitja és becsukja az ágait
- [HistoryList](history-list.md) -- a korábban begépelt sorok, és a mögöttük álló `History`
- [FileList](file-list.md) -- egy könyvtár fájljai, egy fájlpárbeszédablakhoz
- [FileDialog](file-dialog.md) -- fájl megnyitása vagy mentése

## Dátumok és időpontok

- [DateField](date-field.md) -- részenként begépelt dátum, naptárgombbal
- [DateButton](date-button.md) -- gomb, amely legördít egy naptárat, és a benne lévő `Calendar`
- [TimeField](time-field.md) -- részenként begépelt időpont, időválasztó gombbal
- [TimeButton](time-button.md) -- gomb, amely legördít egy időválasztót

## Párbeszédablakok és csoportosítás

- [Modal](modal.md) -- keretes doboz, amely bezárásáig magánál tartja a billentyűzetet
- [Dialog](dialog.md) -- modális doboz gombsorral és válasszal
- [GroupBox](group-box.md) -- feliratos keret az összetartozó vezérlőelemek körül
- [ScrollBar](scroll-bar.md) -- sáv nyilakkal és csúszkával
- [TabView](tab-view.md) -- lapok mögötti oldalak, és a `TabPage`, amely egy ilyen oldal
- [TabStrip](tab-strip.md) -- önálló lapsor

## Elrendezések

- [HorizontalLayout](horizontal-layout.md) -- gyermekek egymás mellett
- [VerticalLayout](vertical-layout.md) -- gyermekek egymás alatt
- [GridLayout](grid-layout.md) -- gyermekek sorokban és oszlopokban
- [DockLayout](dock-layout.md) -- a szélekhez rögzített gyermekek, egyikük kitölti a maradékot
- [StackLayout](stack-layout.md) -- egymásra helyezett gyermekek, egy látszik
- [Spacer](spacer.md) -- üres hely, amelyet egy elrendezés kinyújt

## Ablakok

- [Desktop](desktop.md) -- a réteg, amelyen az ablakok élnek
- [Window](window.md) -- keretes ablak, amely mozog, átméretezhető és nagyítható
- [WindowList](window-list.md) -- a megnyitott ablakok listaként
- [WindowStrip](window-strip.md) -- a megnyitott ablakok lapsorként
- [WindowManagerDialog](window-manager-dialog.md) -- a párbeszédablak, amely listázza, váltja és bezárja az ablakokat

## Menük

- [MenuBar](menu-bar.md) -- a menük sora, a `SubMenu`, `MenuItem` és `MenuLine` elemekkel
- [MenuBox](menu-box.md) -- a doboz, amelyet egy menü lenyit
- [PopupMenu](popup-menu.md) -- bárhol megjeleníthető menü, amely a választott elemmel válaszol
- [ContextMenu](context-menu.md) -- a jobb kattintásra megnyíló menü

## Visszajelzés és idő

- [ProgressBar](progress-bar.md) -- egy feladat mekkora része készült el
- [Spinner](spinner.md) -- folyamatban lévő, ismeretlen hosszúságú munka
- [Toast](toast.md) -- rövid értesítés, amely magától eltűnik
- [Timer](timer.md) -- rendszeres időközönkénti jelzés (tick), jelölőnyelvben deklarálva
- [OptionStrip](option-strip.md) -- kapcsolók egy keret széle mentén

## Saját készítése

- [Control](control.md) -- minden olyan vezérlőelem alapja, amelyet egy párbeszédablak billentyűzete elér
- [Cluster](cluster.md) -- a jelölőnégyzetek és a választógombok alapja
- [Widget](widget.md) -- a navkit alapja mindennek, ami a képernyőn van
- [Tooltip](tooltip.md) -- a widget fölött megjelenő tipp
