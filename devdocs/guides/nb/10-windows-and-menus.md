<!-- source: 805c5d2b0d41 -->
# Vinduer og menyer

Vinduer ligger overlappende på et [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), hvert av dem
et [`Window`](../../reference/navml/widgets/window/window.md#window) som brukeren kan dra, endre størrelse på, zoome og
lukke. Menyer er trær av usynlige widgeter for menyvalg som en
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) eller en
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) viser.

## Et vindu i markering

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

- **Rektangelet er tilstand.** Å dra, endre størrelse og zoome tilordner `x`, `y`, `width` og `height`, så gi dem
  startverdier med `=`, aldri en binding.
- `first_focus` navngir kontrollen tastaturet går til hver gang vinduet blir aktivt.
- `zoomable`, `resizable`, `closable` og `tileable` (alle på som standard) slår av deler av rammen.
- `zoomed = True` åpner vinduet slik at det fyller skrivebordet.

## Å åpne, løfte fram og lukke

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

| Kall | Gjør |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | legger det øverst, nummererer det, gir det tastaturet |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | løfter det fram og gir tastaturet tilbake til kontrollen som hadde det |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | plasserer det, innenfor skrivebordet og ikke mindre enn minstestørrelsen |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | fyller skrivebordet, eller går tilbake |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: piltastene flytter, Shift+piltastene endrer størrelse, Enter beholder, Esc angrer |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Vindu > Side ved side*, *Overlappende*, *Lukk alle* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | lukker slik brukeren ba om: spør først hvis vinduet må |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | lukker nå, uten spørsmål |

`Desktop.open_windows` er en reaktiv tuppel av vinduene, som erstattes når ett åpnes eller lukkes; bind til den for å
vise alle. *Vindu > Liste* (Alt+0) er kommandoen `WindowManager`, som skrivebordet kjører; den lister hvert vindu ved
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), som et vindu kan overstyre.

Skrivebordets egne taster: Ctrl+F5 størrelse/flytt, Alt+Z zoom, F9/Shift+F9 neste/forrige, Ctrl+F4 lukk, Alt+0
listen.

## Å spørre før lukking

Et vindu som har noe å miste, sier fra i
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), som er synkron, og spør i
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), som kan vise en dialogboks.
Lukkeikonet, Ctrl+F4, *Lukk alle* og avslutning går alle gjennom dem.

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

## Menylinjen i markering

Menyer skrives som et tre. `SubMenu` åpner en boks, `MenuItem` ber om en kommando, `MenuLine` er en skillelinje. Den
innebygde formen holder hvert menyvalg på én linje:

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

- Et menyvalg med en kommando som ingenting kan kjøre akkurat nå, er grået ut; et valg uten `command` er alltid grået
  ut.
- `key` vises bare så lenge ingen tastetabell binder kommandoen; en bundet tast leses av bindingen.
- `tooltip` vises over den åpne menyen; `help_topic` er det F1 viser mens menyvalget er uthevet.
- En ✓ ved et menyvalg er kommandoens `checks()` (en `checked:`-linje i en `commands:`-blokk); `ticked: True` setter
  haken uansett.
- Gi hver undermeny en `id`: det er slik Python finner den (`main_menu.window`).

## Et vindus egen meny

En `SubMenu` som er barn av et vindu, blir med i menylinjen mens det vinduet er aktivt, plassert med `after`/`before`
(en engelsk tekst fra menylinjen). `local_menu` gjør den samme menyen til vinduets meny for høyreklikk og Shift+F10:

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

Menylinjen viser slike menyer når dens
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) er vinduet; Navigator binder den
til skrivebordets aktive vindu.

## Menyer fra Python

`MenuBar` og `SubMenu` deler metodene til
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Et ankerpunkt (`before=`,
`after=`, `remove_entry`) er et menyvalg, dets engelske tekst uten tilder, eller en kommando.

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

## Popup-menyer

En [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) viser én `SubMenu` hvor som
helst og svarer med `MenuItem`-et som ble valgt, eller `None`. Som en dialogboks startes den med `spawn` og ventes på
der.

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

## Kontekstmenyer

Et høyreklikk, Meny-tasten eller Shift+F10 åpner en widgets kontekstmeny. Et vindu får en fra `local_menu`. Enhver
annen widget blander inn
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) og har et
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)-barn, som aldri blir med i
menylinjen:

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

Den valgte kommandoen kjøres fra verten, ikke fra det som hadde tastaturet. Overstyr
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) for å
bygge en meny som avhenger av hva som er under pekeren.

## Kommandopaletten

Alt+Shift+P åpner Navigators kommandopalett: hvert `MenuItem` med en kommando, aktivert eller grået ut, sett fra der
tastaturet var, pluss hver kommando med tittel som en tastetabell binder der. En ny kommando trenger ikke noe ekstra for
å dukke opp: et menyvalg eller en tastebinding med en `title` er nok.
