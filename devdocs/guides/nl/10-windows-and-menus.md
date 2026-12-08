<!-- source: 805c5d2b0d41 -->
# Vensters en menu's

Vensters leven op een [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), overlappend, elk een
[`Window`](../../reference/navml/widgets/window/window.md#window) dat de gebruiker kan verslepen, van grootte
veranderen, zoomen en sluiten. Menu's zijn bomen van onzichtbare item-widgets die een
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) of een
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) toont.

## Een venster in opmaak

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

- **De rechthoek is toestand.** Slepen, van grootte veranderen en zoomen wijzen `x`, `y`, `width` en `height` toe,
  dus geef ze beginwaarden met `=`, nooit een binding.
- `first_focus` noemt het besturingselement waar het toetsenbord heen gaat telkens wanneer het venster actief wordt.
- `zoomable`, `resizable`, `closable` en `tileable` (standaard allemaal aan) schakelen de delen van het vensterkader
  uit.
- `zoomed = True` opent het venster zo dat het het bureaublad vult.

## Openen, naar voren halen en sluiten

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

| Aanroep | Doet |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | bovenaan toevoegen, nummeren, het toetsenbord geven |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | naar voren halen en het besturingselement dat het toetsenbord had het toetsenbord teruggeven |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | plaatsen, binnen het bureaublad en boven de minimale grootte gehouden |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | het bureaublad vullen, of terug |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: pijlen verplaatsen, Shift+pijlen veranderen de grootte, Enter behoudt, Esc maakt ongedaan |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Venster > Naast elkaar, Trapsgewijs, Alles sluiten |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | sluiten zoals de gebruiker vroeg: vraagt eerst als het venster dat moet |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | nu sluiten, zonder vragen |

`Desktop.open_windows` is een reactieve tuple van de vensters, vervangen wanneer er een opent of sluit; bind eraan om
ze allemaal te tonen. Venster > Lijst (Alt+0) is de opdracht `WindowManager`, die het bureaublad uitvoert; ze toont
elk venster met
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), die een venster mag overschrijven.

De eigen toetsen van het bureaublad: Ctrl+F5 grootte/verplaatsen, Alt+Z zoom, F9/Shift+F9 volgende/vorige, Ctrl+F4
sluiten, Alt+0 de lijst.

## Vragen vóór het sluiten

Een venster dat iets te verliezen heeft, zegt dat in
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), dat synchroon is, en vraagt het in
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), dat een dialoogvenster mag
tonen. Het sluitpictogram, Ctrl+F4, Alles sluiten en afsluiten gaan er allemaal doorheen.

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

## De menubalk in opmaak

Menu's worden als boom geschreven. `SubMenu` opent een venster, `MenuItem` vraagt om een opdracht, `MenuLine` is een
scheidingslijn. De inline vorm houdt elk item op één regel:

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

- Een item waarvan de opdracht op dit moment door niets kan worden uitgevoerd, is grijs; een item zonder `command` is
  altijd grijs.
- `key` wordt alleen getoond zolang geen toetsentabel de opdracht bindt; een gebonden toets wordt van de binding
  afgelezen.
- `tooltip` verschijnt boven het open menu; `help_topic` is wat F1 toont zolang het item gemarkeerd is.
- Een ✓ naast een item is de `checks()` van de opdracht (een regel `checked:` in een blok `commands:`);
  `ticked: True` vinkt het hoe dan ook aan.
- Geef elk submenu een `id`: zo vindt Python het (`main_menu.window`).

## Het eigen menu van een venster

Een `SubMenu`-kind van een venster komt in de balk zolang dat venster actief is, geplaatst met `after`/`before` (een
Engels opschrift van de balk). `local_menu` maakt van hetzelfde menu het menu voor de rechtermuisknop en Shift+F10:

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

De balk toont zulke menu's wanneer zijn
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) het venster is; Navigator bindt
die aan het actieve venster van het bureaublad.

## Menu's vanuit Python

`MenuBar` en `SubMenu` delen de methoden van
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Een anker (`before=`,
`after=`, `remove_entry`) is een item, het Engelse opschrift ervan zonder tildes, of een opdracht.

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

## Pop-upmenu's

Een [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) toont één `SubMenu` op een
willekeurige plek en antwoordt met het gekozen `MenuItem`, of `None`. Net als een dialoogvenster wordt het met `spawn`
gestart en daar afgewacht.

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

## Contextmenu's

Een rechtsklik, de Menu-toets of Shift+F10 opent het contextmenu van een widget. Een venster krijgt er een via
`local_menu`. Elke andere widget mengt
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) in en heeft een
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) als kind, dat nooit in de
balk komt:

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

De gekozen opdracht wordt uitgevoerd vanuit de host, niet vanuit wat het toetsenbord had. Overschrijf
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) om
een menu te bouwen dat afhangt van wat er onder de aanwijzer staat.

## Het opdrachtpalet

Alt+Shift+P opent het opdrachtpalet van Navigator: elk ingeschakeld of grijs `MenuItem` met een opdracht, vanaf waar
het toetsenbord was, plus elke opdracht met een titel die een toetsentabel daar bindt. Een nieuwe opdracht heeft niets
extra's nodig om te verschijnen: een menu-item of een toetsenbinding met een `title` is genoeg.
