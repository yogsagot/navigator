<!-- source: 805c5d2b0d41 -->
# Vinduer og menuer

Vinduer ligger på et [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), overlappende, hvert et
[`Window`](../../reference/navml/widgets/window/window.md#window), som brugeren kan trække, ændre størrelse på, zoome og
lukke. Menuer er træer af usynlige punkt-widgets, som en
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) eller en
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) viser.

## Et vindue i markup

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

- **Rektanglet er tilstand.** At trække, ændre størrelse og zoome tildeler `x`, `y`, `width` og `height`, så giv dem
  startværdier med `=`, aldrig en binding.
- `first_focus` angiver det kontrolelement, tastaturet går til, hver gang vinduet bliver aktivt.
- `zoomable`, `resizable`, `closable` og `tileable` (alle slået til som standard) slår rammens dele fra.
- `zoomed = True` åbner det, så det fylder skrivebordet.

## Åbne, hæve og lukke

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

| Kald | Gør |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | lægger det øverst, nummererer det, giver det tastaturet |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | hæver det og giver tastaturet tilbage til det kontrolelement, der havde det |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | placerer det, holdt på skrivebordet og over sin mindste størrelse |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | fylder skrivebordet eller går tilbage |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: pile flytter, Shift+pile ændrer størrelse, Enter beholder, Esc fortryder |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Vinduer > Side om side*, *Overlappende*, *Luk alle* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | lukker, som brugeren bad om: spørger først, hvis vinduet skal |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | lukker nu, uden spørgsmål |

`Desktop.open_windows` er en reaktiv tuple af vinduerne, som erstattes, når et åbnes eller lukkes; bind til den for at
vise dem alle. *Vinduer > Liste* (Alt+0) er kommandoen `WindowManager`, som skrivebordet kører; den viser hvert vindue
ved dets [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), som et vindue kan
overskrive.

Skrivebordets egne taster: Ctrl+F5 størrelse/flyt, Alt+Z zoom, F9/Shift+F9 næste/forrige, Ctrl+F4 luk, Alt+0
listen.

## At spørge før lukning

Et vindue med noget at miste siger det i
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), som er synkron, og spørger i
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), som kan vise en dialogboks.
Lukkeikonet, Ctrl+F4, *Luk alle* og afslutning går alle gennem dem.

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

## Menulinjen i markup

Menuer skrives som et træ. `SubMenu` åbner en boks, `MenuItem` beder om en kommando, `MenuLine` er en skillelinje.
Den indlejrede form holder hvert punkt på én linje:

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

- Et punkt, hvis kommando intet kan køre lige nu, er gråt; et punkt uden `command` er altid gråt.
- `key` vises kun, så længe ingen tastetabel binder kommandoen; en bundet tast læses af bindingen.
- `tooltip` vises over den åbne menu; `help_topic` er det, F1 viser, mens punktet er fremhævet.
- Et ✓ ved et punkt er kommandoens `checks()` (en `checked:`-linje i en `commands:`-blok); `ticked: True` sætter
  fluebenet uanset hvad.
- Giv hver undermenu et `id`: det er sådan, Python finder den (`main_menu.window`).

## Et vindues egen menu

Et `SubMenu`-barn af et vindue kommer med på menulinjen, mens vinduet er aktivt, placeret med `after`/`before` (en
engelsk tekst fra menulinjen). `local_menu` gør den samme menu til vinduets højreklik- og Shift+F10-menu:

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

Menulinjen viser sådanne menuer, når dens [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
er vinduet; Navigator binder den til skrivebordets aktive vindue.

## Menuer fra Python

`MenuBar` og `SubMenu` deler metoderne fra
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Et ankerpunkt
(`before=`, `after=`, `remove_entry`) er et punkt, dets engelske tekst uden tilder eller en kommando.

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

## Popupmenuer

En [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) viser ét `SubMenu` hvor som
helst og svarer med det valgte `MenuItem` eller `None`. Ligesom en dialogboks startes den med `spawn` og afventes der.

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

## Kontekstmenuer

Et højreklik, Menu-tasten eller Shift+F10 åbner en widgets kontekstmenu. Et vindue får en fra `local_menu`. Enhver
anden widget mikser
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ind og har et
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)-barn, som aldrig kommer
med på menulinjen:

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

Den valgte kommando køres fra værten, ikke fra det, der havde tastaturet. Overskriv
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) for at
bygge en menu, der afhænger af, hvad der er under musemarkøren.

## Kommandopaletten

Alt+Shift+P åbner Navigators kommandopalet: hvert aktivt eller gråt `MenuItem` med en kommando, set fra der, hvor
tastaturet var, plus hver kommando med titel, som en tastetabel binder dér. En ny kommando behøver intet ekstra for at
komme med: et menupunkt eller en tastebinding med en `title` er nok.
