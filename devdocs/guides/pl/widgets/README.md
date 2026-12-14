<!-- source: 89d12b181222 -->
# Galeria widżetów

Każdy widżet wspólny dla navkit i navml, po jednej stronie: jak wygląda, jak go zadeklarować w `.nml`, jak go
zbudować w Pythonie oraz jego właściwości, zdarzenia i klawisze. Obrazy rysuje `tools/widget_shots.py` z przykładu
w Pythonie na każdej stronie, w domyślnym motywie Navigatora.

Najpierw warto przeczytać [Okna dialogowe i kontrolki](../09-dialogs-and-controls.md) oraz
[Widżety z poziomu Pythona](../11-widgets-from-python.md), żeby zobaczyć, jak to wszystko do siebie pasuje.

## Tekst i przyciski

- [StaticText](static-text.md) -- tekst, który nigdy nie dostaje fokusu, zawijany lub nie
- [Label](label.md) -- podpis, którego wyróżniona litera przenosi fokus na inną kontrolkę
- [Button](button.md) -- przycisk: polecenie albo kliknięcie do obsłużenia
- [ButtonRow](button-row.md) -- własne przyciski okna dialogowego, wyśrodkowane w rzędzie

## Wprowadzanie

- [InputLine](input-line.md) -- jeden wiersz edytowalnego tekstu
- [Field](field.md) -- podpis, wiersz wprowadzania i przycisk historii w jednym rzędzie
- [MaskedLine](masked-line.md) -- wiersz przyjmujący tylko to, na co pozwala jego maska
- [MaskedField](masked-field.md) -- wiersz z maską wraz z podpisem
- [HexLine](hex-line.md) -- bajty wpisywane szesnastkowo

## Wybór

- [CheckBoxes](check-boxes.md) -- kilka przełączników wł./wył., jedna wartość z bitów
- [RadioButtons](radio-buttons.md) -- jeden wybór z kilku
- [ChoiceLine](choice-line.md) -- jeden wybór z kilku, pokazany w jednym wierszu
- [ChoiceField](choice-field.md) -- wiersz wyboru wraz z podpisem
- [DropDown](drop-down.md) -- lista rozwijana pod wierszem
- [ColorSelector](color-selector.md) -- kolor tekstu i tła wybrane spośród szesnastu

## Listy i drzewa

- [ListViewer](list-viewer.md) -- przewijana lista z kursorem
- [TreeView](tree-view.md) -- drzewo, które otwiera i zamyka swoje gałęzie
- [HistoryList](history-list.md) -- wcześniej wpisane wiersze i stojąca za nimi `History`
- [FileList](file-list.md) -- pliki katalogu, dla okna dialogowego plików
- [FileDialog](file-dialog.md) -- otwieranie lub zapisywanie pliku

## Daty i godziny

- [DateField](date-field.md) -- data wpisywana częściami, z przyciskiem kalendarza
- [DateButton](date-button.md) -- przycisk rozwijający kalendarz oraz `Calendar` w nim
- [TimeField](time-field.md) -- godzina wpisywana częściami, z przyciskiem selektora
- [TimeButton](time-button.md) -- przycisk rozwijający selektor godziny

## Okna dialogowe i grupowanie

- [Modal](modal.md) -- okno w ramce, które przejmuje klawiaturę, dopóki się nie zamknie
- [Dialog](dialog.md) -- okno modalne z rzędem przycisków i odpowiedzią
- [GroupBox](group-box.md) -- ramka z podpisem wokół powiązanych kontrolek
- [ScrollBar](scroll-bar.md) -- pasek ze strzałkami i suwakiem
- [TabView](tab-view.md) -- strony za kartami oraz `TabPage`, czyli jedna z nich
- [TabStrip](tab-strip.md) -- sam rząd kart

## Układy

- [HorizontalLayout](horizontal-layout.md) -- dzieci obok siebie
- [VerticalLayout](vertical-layout.md) -- dzieci jedno pod drugim
- [GridLayout](grid-layout.md) -- dzieci w wierszach i kolumnach
- [DockLayout](dock-layout.md) -- dzieci zadokowane do krawędzi, jedno wypełnia resztę
- [StackLayout](stack-layout.md) -- dzieci jedno na drugim, widoczne jedno
- [Spacer](spacer.md) -- puste miejsce, które układ rozciąga

## Okna

- [Desktop](desktop.md) -- warstwa, na której żyją okna
- [Window](window.md) -- okno w ramce, które się przesuwa, zmienia rozmiar i powiększa
- [WindowList](window-list.md) -- otwarte okna jako lista
- [WindowStrip](window-strip.md) -- otwarte okna jako rząd kart
- [WindowManagerDialog](window-manager-dialog.md) -- okno dialogowe, które wylicza, przełącza i zamyka okna

## Menu

- [MenuBar](menu-bar.md) -- rząd menu, z `SubMenu`, `MenuItem` i `MenuLine`
- [MenuBox](menu-box.md) -- okienko, które rozwija menu
- [PopupMenu](popup-menu.md) -- menu pokazywane w dowolnym miejscu, odpowiadające wybraną pozycją
- [ContextMenu](context-menu.md) -- menu pod prawym przyciskiem myszy

## Informacja zwrotna i czas

- [ProgressBar](progress-bar.md) -- ile zadania jest już wykonane
- [Spinner](spinner.md) -- trwająca praca o nieznanej długości
- [Toast](toast.md) -- krótki komunikat, który znika sam
- [Timer](timer.md) -- tyknięcie co jakiś czas, zadeklarowane w znacznikach
- [OptionStrip](option-strip.md) -- przełączniki wzdłuż krawędzi ramki

## Własne widżety

- [Control](control.md) -- baza każdej kontrolki, do której dociera klawiatura okna dialogowego
- [Cluster](cluster.md) -- baza pól wyboru i przycisków opcji
- [Widget](widget.md) -- baza w navkit wszystkiego, co jest na ekranie
- [Tooltip](tooltip.md) -- podpowiedź pokazywana nad widżetem
