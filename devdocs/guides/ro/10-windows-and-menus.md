<!-- source: 805c5d2b0d41 -->
# Ferestre și meniuri

Ferestrele trăiesc pe un [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), suprapuse, fiecare
fiind un [`Window`](../../reference/navml/widgets/window/window.md#window) pe care utilizatorul îl poate trage,
redimensiona, mări și închide. Meniurile sunt arbori de widgeturi invizibile pentru elemente, pe care le afișează un
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) sau un
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## O fereastră în marcaj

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

- **Dreptunghiul este stare.** O tragere, o redimensionare și o mărire atribuie `x`, `y`, `width` și `height`, așa că
  dați-le valori inițiale cu `=`, niciodată o legare.
- `first_focus` numește controlul la care merge tastatura ori de câte ori fereastra devine activă.
- `zoomable`, `resizable`, `closable` și `tileable` (toate activate implicit) dezactivează părțile ramei.
- `zoomed = True` o deschide umplând desktopul.

## Deschidere, aducere în față și închidere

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

| Apel | Ce face |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | o adaugă deasupra, o numerotează, îi dă tastatura |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | o aduce în față și îi redă controlul care avea tastatura |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | o așază, păstrată pe desktop și peste dimensiunea ei minimă |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | umple desktopul sau revine |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: săgețile mută, Shift+săgeți dimensionează, Enter păstrează, Esc anulează |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Fereastră > Mozaic, Cascadă, Închide toate |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | închide cum a cerut utilizatorul: întreabă mai întâi, dacă fereastra trebuie să întrebe |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | închide acum, fără întrebări |

`Desktop.open_windows` este un tuplu reactiv al ferestrelor, înlocuit când una se deschide sau se închide; legați-vă
de el ca să le afișați pe toate. *Fereastră > Listă* (Alt+0) este comanda `WindowManager`, pe care o rulează
desktopul; ea listează fiecare fereastră după
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), metodă pe care o fereastră o poate
suprascrie.

Tastele proprii ale desktopului: Ctrl+F5 dimensionare/mutare, Alt+Z mărire, F9/Shift+F9 fereastra
următoare/anterioară, Ctrl+F4 închidere, Alt+0 lista.

## Întrebarea dinaintea închiderii

O fereastră care are ceva de pierdut o spune în
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), care este sincronă, și întreabă în
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), care poate afișa o casetă de
dialog. Pictograma de închidere, Ctrl+F4, *Închide toate* și ieșirea din program trec toate prin ele.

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

## Bara de meniu în marcaj

Meniurile se scriu ca un arbore. `SubMenu` deschide o casetă, `MenuItem` cere o comandă, `MenuLine` este un
separator. Forma inline păstrează fiecare element pe un singur rând:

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

- Un element a cărui comandă nu o poate rula nimic în acest moment este afișat cu gri; un element fără `command` este
  mereu gri.
- `key` se afișează doar cât timp niciun tabel de taste nu leagă comanda; o tastă legată este citită din legare.
- `tooltip` se afișează peste meniul deschis; `help_topic` este ce afișează F1 cât timp elementul este evidențiat.
- Un ✓ lângă un element vine din `checks()` al comenzii (o linie `checked:` într-un bloc `commands:`); `ticked: True`
  îl bifează oricum.
- Dați fiecărui submeniu un `id`: așa îl găsește Python (`main_menu.window`).

## Meniul propriu al unei ferestre

Un copil `SubMenu` al unei ferestre se alătură barei cât timp fereastra este activă, așezat după `after`/`before` (o
etichetă engleză din bară). `local_menu` face din același meniu meniul ei de clic dreapta și de Shift+F10:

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

Bara afișează astfel de meniuri când
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-ul ei este fereastra; Navigator îl
leagă de fereastra activă a desktopului.

## Meniuri din Python

`MenuBar` și `SubMenu` au în comun metodele lui
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). O ancoră (`before=`,
`after=`, `remove_entry`) este un element, eticheta lui engleză fără tilde, sau o comandă.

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

## Meniuri popup

Un [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) afișează un `SubMenu` oriunde
și răspunde cu `MenuItem`-ul ales, sau cu `None`. Ca o casetă de dialog, este pornit cu `spawn` și așteptat acolo.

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

## Meniuri contextuale

Un clic dreapta, tasta Menu sau Shift+F10 deschide meniul contextual al unui widget. O fereastră primește unul din
`local_menu`. Orice alt widget include mixinul
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) și ține un copil
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), care nu se alătură
niciodată barei:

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

Comanda aleasă rulează de la gazdă, nu de la ce avea tastatura. Suprascrieți
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) ca să
construiți un meniu care depinde de ce se află sub indicator.

## Paleta de comenzi

Alt+Shift+P deschide paleta de comenzi a lui Navigator: fiecare `MenuItem` activ sau gri care are o comandă, de acolo
unde era tastatura, plus fiecare comandă cu titlu pe care un tabel de taste o leagă acolo. O comandă nouă nu are
nevoie de nimic în plus ca să apară: un element de meniu sau o atribuire de taste cu un `title` este de ajuns.
