<!-- source: a4f4642c6a46 -->
# Język `.nml`

Dokument `.nml` deklaruje jedną klasę widżetu: jej właściwości, jej dzieci i sposób ich rozmieszczenia oraz
jednowierszowe reakcje na zdarzenia. Budowanie zamienia go na Pythona (zob. [Komponenty](08-components.md)). Składnia
opiera się na wcięciach, jak w Kivy; model pochodzi z QML: drzewo widżetów, których wartości właściwości są
wyrażeniami pozostającymi aktualnymi.

## Cały dokument

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

Od góry do dołu: importy Pythona, komentarz dokumentacyjny `#:`, blok korzenia nazywający klasę i jej bazę, jedna
zadeklarowana właściwość, trzy wiersze ustawiające właściwości deklarowane przez bazę, a potem troje dzieci, każde we
własnym bloku.

## Reguły leksykalne

- Bloki tworzy się wcięciami, spacjami. Tabulator jest błędem.
- Wiersz kończący się na `:`, po którym nic nie ma, otwiera blok.
- Wiersz logiczny ciągnie się dalej tylko wtedy, gdy jest otwarty nawias, jak w Pythonie.
- `#` zaczyna komentarz tylko wtedy, gdy następuje po nim spacja, koniec wiersza lub `:`, więc `#1e1e2e` w bloku
  `style:` jest kolorem.
- Wiersze `#:` bezpośrednio nad deklaracją, wierszem właściwości lub dzieckiem są ich dokumentacją. Generator kopiuje
  je do Pythona, który pisze.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Importy i blok korzenia

Dokument nazywa swoje typy zwykłymi wierszami Pythona `from ... import ...`, kopiowanymi dosłownie do
wygenerowanego modułu. `import *` i `from __future__` są odrzucane.

Nagłówek bloku korzenia nazywa klasę. `Name(Base):` dziedziczy po zaimportowanej klasie; samo `Name:` dziedziczy po
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Blok korzenia nie przyjmuje `id`: w każdym wyrażeniu jest to `root`.
- Należy pisać samo `Banner:`, nigdy `Banner(Widget):`; nazwana baza musi być zaimportowana.
- Typ dziecka musi dać się skonstruować bez argumentów: blok dziecka kompiluje się do `Type(parent=self)`.

## Dzieci i id

Nagłówek wielką literą wewnątrz bloku to widżet-dziecko. `id` czyni go atrybutem korzenia, dostępnym z każdego
wyrażenia w dokumencie i z połowy w Pythonie.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Id jest unikalne w dokumencie i nie może przesłaniać właściwości korzenia (`name` to `Widget.name`, więc jest
  odrzucane).
- W Pythonie dziecko to `prompt.query`.

## Wiersze właściwości

`name: expression` ustawia właściwość. Wyrażenie, które czyta cokolwiek reaktywnego, staje się **wiązaniem**: jest
obliczane ponownie za każdym razem, gdy zmieni się to, co przeczytało.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Nazwy w wyrażeniu są rozwiązywane w tej kolejności:

| Nazwa | Znaczenie |
|---|---|
| `self` | widżet, na którym jest wiersz |
| `parent` | rodzic tego widżetu |
| `root` | komponent, który deklaruje dokument |
| właściwość samego widżetu (`width`, `text`) | ta właściwość |
| `id` | to dziecko korzenia |
| wszystko inne | nazwa globalna: wbudowana lub zaimportowana |

Gołą nazwę rozumie się najpierw jako właściwość samego widżetu: pod `Label` `text` to podpis etykiety, nawet jeśli
istnieje `id: text`. Aby sięgnąć do dziecka, należy napisać `root.text`.

Wiersz, który nie czyta niczego reaktywnego, jest zwykłym przypisaniem (`width: 11`). Wiersz czytający zaimportowany
moduł lub obiekt (`SETTINGS.interface.clock`) jest wiązany, bo to może się zmienić.

## Ustawiane raz: `name = expression`

`=` zamiast `:` oblicza wyrażenie raz, podczas budowania widżetu, i przypisuje wynik. Służy do właściwości, którą
widżet sam później zmienia (ścieżka panelu, prostokąt okna), czego wiązanie by zabraniało.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Przypisanie wartości ponad żywym wiązaniem zgłasza wyjątek, więc niczego, co nawiguje po właściwości, nie wolno
wiązać.

## Deklaracje

Pięć wierszy dyrektyw deklaruje elementy klasy korzenia. Wszystkie są wierszami bloku korzenia.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Wartości `property` są wyrażeniami; typ jest wnioskowany z wartości domyślnej.
- Wartości `style_property` są wartościami arkusza stylów, a nie Pythonem: `auto | none`, `0`, `true`.
- Cele `alias` mają postać `id.attribute`, na jeden poziom w głąb. Wiązanie przypisane przez alias jest obliczane
  względem widżetu, który definiuje alias.
- `class` musi nazywać atrybut, który baza już ma, a jego wartość może używać tylko importów.
- `event Submitted` daje klasie wpis w `emits` i nazwę procedury obsługi, `on_submitted`. Zdarzenie wysyłane przez
  połowę w Pythonie deklaruje się w Pythonie, nigdy w obu miejscach.

## Procedury obsługi

`on_<event>: statement` na widżecie to jednowierszowa procedura obsługi. Jej jedynym argumentem jest `event`; zawsze
konsumuje zdarzenie. `await` jest dozwolone.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- Wiersz może obsługiwać tylko zdarzenie, które wysyła klasa widżetu (`Button` wysyła `ClickEvent`, więc
  `on_click`).
- Wszystko dłuższe niż jedna instrukcja jest metodą w połowie w Pythonie, którą wiersz wywołuje.
- Aby uruchomić okno dialogowe z procedury obsługi, należy przekazać je do `spawn`:
  `on_click: root.spawn(root.edit_link())`. Nigdy nie należy czekać (`await`) na okno dialogowe wewnątrz procedury
  obsługi.

Każde dziecko z `id` dostaje też metodę `on_<id>_<event>` dla każdego zdarzenia, które wysyła jego klasa. Wygenerowana
nic nie robi; przesłania się ją w połowie w Pythonie:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

Jawny wiersz `on_click:` na tym dziecku zastępuje ścieżkę `on_browse_click`.

## Forma dziecka w jednym wierszu

Nagłówek dziecka może nieść jego właściwości jako argumenty nazwane. Każdy staje się wierszem właściwości, który
zastępuje, więc wynik jest taki sam jak w formie blokowej. Po nagłówku może nadal następować blok.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

W nagłówku nie wolno używać: `id=`, `on_*=` ani bloków (`style`, `keys`, `anchors`, `when`). Blok korzenia nie ma
formy w jednym wierszu.

## `style:`

Blok `style:` na dowolnym widżecie to zestaw deklaracji arkusza stylów tylko dla tego widżetu. Jest sprawdzany przy
budowaniu; `$variables` są rozwiązywane podczas działania programu. Zob. [Arkusze stylów](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Tylko w korzeniu: tablica klawiszy komponentu, specyfikacja klawisza na polecenie.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` to akord: dwa klawisze po kolei. Zob. [Zdarzenia, polecenia i klawisze](05-events-commands-keys.md).

## `commands:`

Tylko w korzeniu: polecenia, które ten komponent obsługuje, po jednej instrukcji na każde. Wiersze `enabled:` i
`checked:` pod poleceniem mówią, kiedy może się wykonać i czy menu zaznacza je znacznikiem wyboru.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Każdy wiersz kompiluje się do metody, do której jest dostarczane polecenie (`on_zoom_window`, `on_clear`). Procedura
obsługi, która potrzebuje więcej niż jednej instrukcji lub musi odmówić polecenia, zostaje w Pythonie.

## `anchors:`

Gdzie stoi widżet, wyrażone krawędziami. Budowanie zamienia je na wiązania `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Klucz | Znaczenie |
|---|---|
| `left`, `top` | odstęp od krawędzi początkowej rodzica |
| `right`, `bottom` | odstęp od krawędzi końcowej rodzica; samodzielnie widżet zachowuje swój rozmiar |
| `after: id + gap`, `below: id + gap` | tyle za krawędzią końcową rodzeństwa |
| `before: id + gap`, `above: id + gap` | tyle przed krawędzią początkową rodzeństwa |
| początek i koniec na jednej osi | rozciągnięcie między nimi |
| `fill: N` | wszystkie cztery odstępy |
| `center: horizontal`, `vertical`, `both` | wyśrodkowanie w rodzicu |

Zakotwiczonej strony nie można też zapisać jako wiersza właściwości. Dzieci układu rozmieszcza układ i nie przyjmują
one kotwic.

## Bloki `when`

`when CONDITION:` zawiera wiersze właściwości (i co najwyżej jeden blok `anchors:`), które zastępują własne wiersze
widżetu, dopóki warunek jest spełniony. Każdy wiersz, który zastępuje, musi być też zapisany poza nim.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Kilka bloków `when`: wygrywa pierwszy, którego warunek jest spełniony.

## Nazwy zastrzeżone

- `self`, `root`, `parent` i `event` coś znaczą w każdym wyrażeniu; nie może ich przyjąć żadne id, właściwość ani
  import.
- `when` jest słowem kluczowym; żadna właściwość ani id nie może się tak nazywać.
- Wszystko, co generator pisze dla siebie, zaczyna się od `_`, więc każda inna nazwa jest wolna.

## Podpisy są tłumaczone

Literał napisowy podany do `text`, `title`, `label_text`, `items` lub `prompt` jest tłumaczony automatycznie i
nadąża za zmianą języka. Napisy innych właściwości (`key:`, `history_id:`) są nazwami i zostają tak, jak je zapisano.
Zob. [Tłumaczenie i tekst od prawej do lewej](13-i18n.md).
