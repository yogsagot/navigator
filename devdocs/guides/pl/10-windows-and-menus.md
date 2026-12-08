<!-- source: 805c5d2b0d41 -->
# Okna i menu

Okna żyją na [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), nachodząc na siebie; każde to
[`Window`](../../reference/navml/widgets/window/window.md#window), które użytkownik może przeciągać, zmieniać jego rozmiar,
powiększać i zamykać. Menu to drzewa niewidocznych widżetów pozycji, które pokazuje
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) albo
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Okno w znacznikach

```nml
from navml.commands import CloseWindow
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: A list of bookmarks, in a window of its own.
BookmarkWindow(Window):
    title: "Bookmarks"
    help_topic: "bookmarks.md"
    x = 10
    y = 3
    width = 40
    height = 15
    min_width: 24
    first_focus: list

    keys:
        escape: CloseWindow

    ListViewer:
        id: list
        framed: False
        anchors:
            fill: 1
```

- **Prostokąt to stan.** Przeciąganie, zmiana rozmiaru i powiększenie przypisują `x`, `y`, `width` i `height`, więc
  nadaj im wartości początkowe przez `=`, nigdy wiązaniem.
- `first_focus` wskazuje kontrolkę, do której trafia klawiatura za każdym razem, gdy okno staje się aktywne.
- `zoomable`, `resizable`, `closable` i `tileable` (wszystkie domyślnie włączone) wyłączają poszczególne części ramki.
- `zoomed = True` otwiera okno wypełniające pulpit.

## Otwieranie, wysuwanie na wierzch i zamykanie

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))

desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring notes forward with its keyboard
desktop.windows()              # bottom to top
desktop.window_numbered(1)     # notes: Win+1 / Alt+Shift+F1
notes.close()                  # off the desktop; the next one is activated
```

| Wywołanie | Działanie |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | dodaje na wierzch, nadaje numer, daje mu klawiaturę |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | wysuwa je na wierzch i oddaje klawiaturę kontrolce, która ją miała |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | umieszcza je, w obrębie pulpitu i nie mniejsze niż rozmiar minimalny |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | wypełnia pulpit albo wraca |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: strzałki przesuwają, Shift+strzałki zmieniają rozmiar, Enter zatwierdza, Esc cofa |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Okno > Sąsiadująco, Kaskada, Zamknij wszystkie |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | zamyka tak, jak poprosił użytkownik: najpierw pyta, jeśli okno musi |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | zamyka od razu, bez pytań |

`Desktop.open_windows` to reaktywna krotka okien, zastępowana, gdy któreś się otwiera lub zamyka; powiąż się z nią,
aby pokazać je wszystkie. Okno > Lista (Alt+0) to polecenie `WindowManager`, które wykonuje pulpit; wymienia ono każde
okno według [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), które okno może nadpisać.

Własne klawisze pulpitu: Ctrl+F5 rozmiar/przesunięcie, Alt+Z powiększenie, F9/Shift+F9 następne/poprzednie, Ctrl+F4
zamknięcie, Alt+0 lista.

## Pytanie przed zamknięciem

Okno, które ma coś do stracenia, mówi o tym w
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), która jest synchroniczna, a pyta w
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), która może pokazać okno
dialogowe. Ikona zamknięcia, Ctrl+F4, Zamknij wszystkie i wyjście z programu przechodzą przez nie.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import Desktop, Dialog, Window
from navigator.testing import FakeTerminal, Until, run_app


class Notes(Window):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        self.changed = True

    def must_ask(self) -> bool:
        return self.changed

    async def ask_to_close(self) -> bool:
        answer = await Dialog(
            title=self.title, prompt="Discard the changes?", buttons="yes-no"
        ).execute(self.application)
        return answer is True


root = Widget()
desktop = Desktop(parent=root)
desktop.fill_parent()
app = Application(root, terminal=FakeTerminal(80, 24))

notes = desktop.open(Notes(title="One", x=2, y=1, width=30, height=10))
other = desktop.open(Window(title="Two", x=10, y=4, width=30, height=10))
assert [w.number for w in desktop.windows()] == [1, 2]

desktop.tile()                       # one above the other
assert (notes.y, other.y) == (0, 12)

desktop.activate(notes)
run_app(app, [
    KeyEvent(key="f4", ctrl=True),   # Ctrl+F4: close the active window
    Until(lambda app: isinstance(app.modal, Dialog)),
    KeyEvent(key="enter"),           # Yes
    Until(lambda app: notes not in desktop.windows()),
])
assert desktop.active_window is other and other.number == 1
```

## Pasek menu w znacznikach

Menu zapisuje się jako drzewo. `SubMenu` otwiera okno menu, `MenuItem` żąda polecenia, `MenuLine` to separator. Forma
wierszowa trzyma każdą pozycję w jednym wierszu:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, WindowManager, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        SubMenu: text='~M~ore'
            id: window_more
            MenuItem: text='~L~ist...', command=WindowManager, key='Alt-0'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close the active window"
```

- Pozycja, której polecenia nic nie może teraz wykonać, jest wyszarzona; pozycja bez `command` jest wyszarzona zawsze.
- `key` jest pokazywany tylko wtedy, gdy żadna tablica klawiszy nie wiąże polecenia; związany klawisz jest odczytywany
  z wiązania.
- `tooltip` pokazuje się nad otwartym menu; `help_topic` to to, co pokazuje F1, gdy pozycja jest podświetlona.
- ✓ obok pozycji to `checks()` polecenia (wiersz `checked:` w bloku `commands:`); `ticked: True` zaznacza ją
  niezależnie od tego.
- Nadaj każdemu podmenu `id`: tak znajduje je Python (`main_menu.window`).

## Własne menu okna

`SubMenu` będące dzieckiem okna dołącza do paska, gdy to okno jest aktywne, umieszczone według `after`/`before`
(angielski podpis z paska). `local_menu` czyni to samo menu jego menu prawego przycisku i Shift+F10:

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

GameWindow(Window):
    title: "Game"
    local_menu: game_menu

    SubMenu: text='~G~ame', after='File'
        id: game_menu
        tooltip: "This window's commands"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Pasek pokazuje takie menu, gdy jego [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
to dane okno; Navigator wiąże go z aktywnym oknem pulpitu.

## Menu z poziomu Pythona

`MenuBar` i `SubMenu` mają wspólne metody
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Kotwica (`before=`, `after=`,
`remove_entry`) to pozycja, jej angielski podpis bez tyld albo polecenie.

<!-- test -->
```python
from navkit.commands import Command
from navml.widgets import MenuBar


class Greet(Command):
    title = "Greet"


bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_line()
file.add_item("~Q~uit")
file.add_item("~G~reet", Greet, before="Quit")

assert [getattr(e, "text", "---") for e in file.entries()] == ["~O~pen", "---", "~G~reet", "~Q~uit"]
assert bar.item_for(Greet).text == "~G~reet"
assert [e.text for e in bar.path_to(Greet)] == ["~F~ile", "~G~reet"]

file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.move_entry(Greet, after="Open")
file.remove_entry(Greet)
```

## Menu podręczne

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) pokazuje jedno `SubMenu` w
dowolnym miejscu i odpowiada wybranym `MenuItem` albo `None`. Podobnie jak okno dialogowe uruchamia się je przez
`spawn` i tam na nie czeka.

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import PopupMenu, SubMenu
from navigator.testing import FakeTerminal, Until, run_app

sort = SubMenu()
for caption in ("By ~n~ame", "By ~s~ize", "By ~d~ate"):
    sort.add_item(caption)       # no command: a choice, never greyed

chosen = []


async def pick(app: Application) -> None:
    item = await PopupMenu(sort, 5, 2, title="Sort").execute(app)
    chosen.append(item.text if item is not None else None)


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(pick(app)),
    KeyEvent(key="s", char="s"),
    Until(lambda app: chosen),
])
assert chosen == ["By ~s~ize"]
```

## Menu kontekstowe

Kliknięcie prawym przyciskiem, klawisz Menu albo Shift+F10 otwiera menu kontekstowe widżetu. Okno dostaje je z
`local_menu`. Każdy inny widżet domieszkuje
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) i zawiera dziecko
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), które nigdy nie dołącza
do paska:

```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer
from navml.widgets.dialog.commands import ClipboardCopy


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index
```

Wybrane polecenie jest wykonywane z hosta, a nie z tego, co miało klawiaturę. Nadpisz
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), aby
zbudować menu zależne od tego, co jest pod wskaźnikiem.

## Paleta poleceń

Alt+Shift+P otwiera paletę poleceń Navigatora: każdy włączony lub wyszarzony `MenuItem` z poleceniem, widziany z
miejsca, gdzie była klawiatura, oraz każde polecenie z tytułem, które wiąże tam tablica klawiszy. Nowe polecenie nie
potrzebuje niczego więcej, aby się pojawić: wystarczy pozycja menu albo skrót klawiszowy z `title`.
