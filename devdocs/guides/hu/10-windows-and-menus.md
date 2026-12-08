<!-- source: 805c5d2b0d41 -->
# Ablakok és menük

Az ablakok egy [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) asztalon élnek, egymást átfedve;
mindegyik egy [`Window`](../../reference/navml/widgets/window/window.md#window), amelyet a felhasználó húzhat,
átméretezhet, nagyíthat és bezárhat. A menük láthatatlan menüpont-widgetekből álló fák, amelyeket egy
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) vagy egy
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) jelenít meg.

## Ablak jelölésben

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

- **A téglalap állapot.** A húzás, az átméretezés és a nagyítás értéket ad az `x`, `y`, `width` és `height`
  tulajdonságnak, ezért ezek kezdőértékét `=` jellel adja meg, sosem kötéssel.
- A `first_focus` azt a vezérlőelemet nevezi meg, amelyhez a billentyűzet kerül, valahányszor az ablak aktívvá válik.
- A `zoomable`, `resizable`, `closable` és `tileable` (alapértelmezésben mind be van kapcsolva) kikapcsolja a keret
  egyes részeit.
- A `zoomed = True` az asztalt kitöltve nyitja meg az ablakot.

## Megnyitás, előtérbe hozás és bezárás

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

| Hívás | Mit tesz |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | felülre teszi, sorszámot ad neki, odaadja neki a billentyűzetet |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | előtérbe hozza, és visszaadja neki azt a vezérlőelemet, amelynél a billentyűzet volt |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | elhelyezi, az asztalon belül és a minimális mérete fölött tartva |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | kitölti az asztalt, vagy visszaáll |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: a nyilak mozgatnak, a Shift+nyilak méreteznek, az Enter megtartja, az Esc visszavonja |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Ablak > Mozaik*, *Lépcsőzetes*, *Mindet bezár* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | úgy zárja be, ahogy a felhasználó kérte: előbb rákérdez, ha az ablaknak ezt kell tennie |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | azonnal bezárja, kérdés nélkül |

A `Desktop.open_windows` az ablakok reaktív tuple-je, amelyet minden ablak megnyitásakor vagy bezárásakor lecserél;
kösse hozzá, ha mindet meg akarja jeleníteni. Az *Ablak > Lista* (Alt+0) a `WindowManager` parancs, amelyet az asztal
futtat; minden ablakot a [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) szerint sorol
fel, amelyet egy ablak felülírhat.

Az asztal saját billentyűi: Ctrl+F5 méretezés/mozgatás, Alt+Z nagyítás, F9/Shift+F9 következő/előző, Ctrl+F4 bezárás,
Alt+0 a lista.

## Kérdés bezárás előtt

Az az ablak, amelynek van mit elveszítenie, ezt a
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) metódusban jelzi, amely szinkron, és az
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) metódusban kérdez rá, amely
párbeszédablakot is megjeleníthet. A bezáró ikon, a Ctrl+F4, a *Mindet bezár* és a kilépés mind ezeken megy át.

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

## A menüsor jelölésben

A menüket faként írjuk le. A `SubMenu` dobozt nyit, a `MenuItem` parancsot kér, a `MenuLine` elválasztó. A soron
belüli alak minden menüpontot egy sorban tart:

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

- Az a menüpont, amelynek parancsát éppen semmi sem tudja futtatni, szürke; a `command` nélküli menüpont mindig szürke.
- A `key` csak addig látszik, amíg egyetlen billentyűtábla sem köti a parancsot; a kötött billentyűt a
  hozzárendelésből olvassa ki.
- A `tooltip` a nyitott menü fölött jelenik meg; a `help_topic` az, amit az F1 mutat, amíg a menüpont ki van emelve.
- A menüpont melletti ✓ a parancs `checks()` metódusa (egy `checked:` sor egy `commands:` blokkban); a `ticked: True`
  ettől függetlenül bepipálja.
- Minden almenünek adjon `id` azonosítót: ezen keresztül találja meg a Python (`main_menu.window`).

## Az ablak saját menüje

Egy ablak `SubMenu` gyermeke addig csatlakozik a menüsorhoz, amíg az ablak aktív; helyét az `after`/`before` adja meg
(a menüsor egy angol felirata). A `local_menu` ugyanezt a menüt teszi meg az ablak jobb kattintásos és Shift+F10-es
menüjének:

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

A menüsor akkor mutatja az ilyen menüket, ha a
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) tulajdonsága az adott ablak; a
Navigator ezt az asztal aktív ablakához köti.

## Menük Pythonból

A `MenuBar` és a `SubMenu` a
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) metódusain osztozik. Egy
horgony (`before=`, `after=`, `remove_entry`) lehet menüpont, annak angol felirata tilde jelek nélkül, vagy egy parancs.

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

## Előugró menük

A [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) egy `SubMenu` menüt jelenít meg
bárhol, és a választott `MenuItem` elemmel vagy `None` értékkel válaszol. A párbeszédablakhoz hasonlóan `spawn`
segítségével indítjuk, és ott várjuk be.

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

## Helyi menük

A jobb kattintás, a Menü billentyű vagy a Shift+F10 megnyitja egy widget helyi menüjét. Az ablak a `local_menu`
tulajdonságból kap ilyet. Bármely más widget mixinként beveszi a
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) osztályt, és egy
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) gyermeket tart, amely sosem
csatlakozik a menüsorhoz:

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

A választott parancs a gazdától fut, nem attól, amelynél a billentyűzet volt. Írja felül a
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)
metódust, ha olyan menüt akar építeni, amely attól függ, mi van a mutató alatt.

## A parancspaletta

Az Alt+Shift+P megnyitja a Navigator parancspalettáját: minden engedélyezett vagy szürke, paranccsal rendelkező
`MenuItem` elemet onnan nézve, ahol a billentyűzet volt, továbbá minden címmel rendelkező parancsot, amelyet ott egy
billentyűtábla köt. Egy új parancsnak semmi többre nincs szüksége a megjelenéshez: elég egy `title` tulajdonsággal
rendelkező menüpont vagy billentyű-hozzárendelés.
