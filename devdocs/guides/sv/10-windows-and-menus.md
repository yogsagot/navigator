<!-- source: 805c5d2b0d41 -->
# Fönster och menyer

Fönster lever på ett [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), överlappande, vart och ett
ett [`Window`](../../reference/navml/widgets/window/window.md#window) som användaren kan dra, ändra storlek på,
maximera och stänga. Menyer är träd av osynliga widgetar för menyalternativen, som en
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) eller en
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) visar.

## Ett fönster i märkspråket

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

- **Rektangeln är tillstånd.** Att dra, ändra storlek och maximera tilldelar `x`, `y`, `width` och `height`, så ge
  dem startvärden med `=`, aldrig en bindning.
- `first_focus` namnger den kontroll som tangentbordet går till varje gång fönstret blir aktivt.
- `zoomable`, `resizable`, `closable` och `tileable` (alla på som standard) stänger av delar av ramen.
- `zoomed = True` öppnar fönstret så att det fyller skrivbordet.

## Att öppna, lyfta fram och stänga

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

| Anrop | Gör |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | lägger det överst, numrerar det, ger det tangentbordet |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | lyfter fram det och ger tangentbordet tillbaka åt den kontroll som hade det |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | placerar det, kvar på skrivbordet och inte mindre än sin minsta storlek |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | fyller skrivbordet, eller går tillbaka |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: pilar flyttar, Shift+pilar ändrar storlek, Enter behåller, Esc ångrar |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Fönster > Sida vid sida, Överlappande, Stäng alla |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | stänger som användaren bad om: frågar först om fönstret måste |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | stänger genast, utan frågor |

`Desktop.open_windows` är en reaktiv tupel av fönstren, som ersätts när ett öppnas eller stängs; bind till den för
att visa dem alla. Fönster > Lista (Alt+0) är kommandot `WindowManager`, som skrivbordet kör; det listar varje fönster
med [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), som ett fönster kan åsidosätta.

Skrivbordets egna tangenter: Ctrl+F5 storlek/flytta, Alt+Z maximera, F9/Shift+F9 nästa/föregående, Ctrl+F4 stäng,
Alt+0 listan.

## Att fråga innan stängning

Ett fönster som har något att förlora säger det i
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), som är synkron, och frågar i
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), som får visa en dialogruta.
Stängningsikonen, Ctrl+F4, Stäng alla och avslutning går alla genom dem.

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

## Menyraden i märkspråket

Menyer skrivs som ett träd. `SubMenu` öppnar en ruta, `MenuItem` begär ett kommando, `MenuLine` är en avgränsare.
Radformen håller varje alternativ på en rad:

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

- Ett alternativ vars kommando ingenting kan köra just nu är nedtonat; ett alternativ utan `command` är alltid
  nedtonat.
- `key` visas bara så länge ingen tangenttabell binder kommandot; en bunden tangent läses av från bindningen.
- `tooltip` visas över den öppna menyn; `help_topic` är det som F1 visar medan alternativet är markerat.
- En ✓ bredvid ett alternativ är kommandots `checks()` (en `checked:`-rad i ett `commands:`-block); `ticked: True`
  bockar för det oavsett.
- Ge varje undermeny ett `id`: det är så Python hittar den (`main_menu.window`).

## Ett fönsters egen meny

En `SubMenu` som är barn till ett fönster ansluter sig till menyraden medan det fönstret är aktivt, placerad med
`after`/`before` (en engelsk rubrik i menyraden). `local_menu` gör samma meny till fönstrets högerklicks- och
Shift+F10-meny:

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

Menyraden visar sådana menyer när dess
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) är fönstret; Navigator binder den
till skrivbordets aktiva fönster.

## Menyer från Python

`MenuBar` och `SubMenu` delar
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)s metoder. Ett ankare
(`before=`, `after=`, `remove_entry`) är ett alternativ, dess engelska rubrik utan tilde, eller ett kommando.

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

## Popupmenyer

En [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) visar en `SubMenu` var som
helst och svarar med det valda `MenuItem`, eller `None`. Liksom en dialogruta startas den med `spawn` och väntas in
där med await.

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

## Snabbmenyer

Ett högerklick, menytangenten eller Shift+F10 öppnar en widgets snabbmeny. Ett fönster får en från `local_menu`.
Varje annan widget blandar in
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) och har ett
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)-barn, som aldrig ansluter
sig till menyraden:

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

Det valda kommandot körs från värden, inte från det som hade tangentbordet. Åsidosätt
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) för att
bygga en meny som beror på vad som finns under pekaren.

## Kommandopaletten

Alt+Shift+P öppnar Navigators kommandopalett: varje aktivt eller nedtonat `MenuItem` med ett kommando, sett från där
tangentbordet var, plus varje kommando med titel som en tangenttabell binder där. Ett nytt kommando behöver inget
extra för att synas: ett menyalternativ eller en tangentbindning med en `title` räcker.
