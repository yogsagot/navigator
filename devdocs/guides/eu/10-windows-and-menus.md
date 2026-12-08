<!-- source: 805c5d2b0d41 -->
# Leihoak eta menuak

Leihoak [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) batean bizi dira, elkarren gainean, eta bakoitza erabiltzaileak arrastatu, tamainaz aldatu, handitu eta itxi dezakeen [`Window`](../../reference/navml/widgets/window/window.md#window) bat da. Menuak sarrera-widget ikusezinen zuhaitzak dira, [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) batek edo [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) batek erakusten dituenak.

## Leiho bat markaketan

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

- **Laukizuzena egoera da.** Arrastatze batek, tamaina-aldaketa batek eta handitze batek `x`, `y`, `width` eta `height` esleitzen dituzte; beraz, eman hasierako balioak `=` bidez, inoiz ez lotura batekin.
- `first_focus` propietateak leihoa aktibo bihurtzen den bakoitzean teklatua jasotzen duen kontrola izendatzen du.
- `zoomable`, `resizable`, `closable` eta `tileable` propietateek (denak aktibatuta lehenespenez) markoaren zatiak desaktibatzen dituzte.
- `zoomed = True` jarrita, leihoa mahaigain osoa betez irekitzen da.

## Irekitzea, aurrera ekartzea eta ixtea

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

| Deia | Zer egiten duen |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | gainean gehitzen du, zenbakitzen du eta teklatua ematen dio |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | aurrera ekartzen du eta teklatua lehen zuen kontrolari itzultzen dio |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | kokatzen du, mahaigainaren barruan eta bere gutxieneko tamainaren gainetik mantenduta |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | mahaigaina betetzen du, edo lehengo tamainara itzultzen da |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: geziek mugitzen dute, Shift+geziek tamaina aldatzen dute, Enter teklak hor uzten du, Esc teklak desegiten du |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Leihoa > Lauza*, *Kaskada*, *Itxi denak* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | erabiltzaileak eskatu bezala ixten du: lehenik galdetzen du leihoak hala behar badu |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | orain ixten du, galderarik gabe |

`Desktop.open_windows` leihoen tupla erreaktibo bat da, leiho bat ireki edo ixten denean ordezten dena; lotu horri leiho guztiak erakusteko. *Leihoa > Zerrenda* (Alt+0) `WindowManager` komandoa da, mahaigainak exekutatzen duena; leiho bakoitza bere [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) metodoaren bidez zerrendatzen du, eta leiho batek metodo hori gainidatz dezake.

Mahaigainaren beraren teklak: Ctrl+F5 tamaina/mugitu, Alt+Z handitu, F9/Shift+F9 hurrengoa/aurrekoa, Ctrl+F4 itxi, Alt+0 zerrenda.

## Itxi aurretik galdetzea

Galtzeko zerbait duen leiho batek [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) metodoan adierazten du, sinkronoa dena, eta [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) metodoan galdetzen du, elkarrizketa-koadro bat erakuts dezakeena. Ixteko ikonoa, Ctrl+F4, *Itxi denak* eta programatik irtetea haietatik igarotzen dira denak.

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

## Menu-barra markaketan

Menuak zuhaitz gisa idazten dira. `SubMenu` elementuak koadro bat irekitzen du, `MenuItem` elementuak komando bat eskatzen du, eta `MenuLine` bereizlea da. Lerro barruko formak sarrera bakoitza lerro bakarrean mantentzen du:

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

- Une honetan ezerk exekutatu ezin duen komandoa duen elementua grisez ageri da; `command` gabeko elementua beti dago grisez.
- `key` tekla-taula batek komandoa lotzen ez duen bitartean bakarrik erakusten da; lotutako tekla loturatik irakurtzen da.
- `tooltip` irekitako menuaren gainean erakusten da; `help_topic` da F1 teklak erakusten duena sarrera nabarmenduta dagoen bitartean.
- Elementu baten ondoko ✓ marka komandoaren `checks()` da (`commands:` bloke bateko `checked:` lerro bat); `ticked: True` jarrita markatuta ageri da, edozein dela ere.
- Eman azpimenu bakoitzari `id` bat: horrela aurkitzen du Pythonek (`main_menu.window`).

## Leiho baten menu propioa

Leiho baten haur den `SubMenu` bat barrara batzen da leiho hori aktibo dagoen bitartean, `after`/`before` bidez kokatuta (barrako epigrafe ingeles bat). `local_menu` propietateak menu bera bihurtzen du eskuineko klikaren eta Shift+F10 teklaren menu:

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

Barrak menu horiek erakusten ditu bere [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) leihoa denean; Navigatorrek mahaigaineko leiho aktiboari lotzen dio.

## Menuak Pythonetik

`MenuBar` eta `SubMenu` klaseek [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) klasearen metodoak partekatzen dituzte. Aingura bat (`before=`, `after=`, `remove_entry`) sarrera bat da, bere epigrafe ingelesa tilderik gabe, edo komando bat.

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

## Menu gainerakorrak

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) batek `SubMenu` bat erakusten du edonon, eta aukeratutako `MenuItem` elementua erantzuten du, edo `None`. Elkarrizketa-koadro bat bezala, `spawn` bidez abiarazten da, eta han itxaroten zaio (await).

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

## Testuinguru-menuak

Eskuineko klik batek, Menu teklak edo Shift+F10 teklak widget baten testuinguru-menua irekitzen du. Leiho batek `local_menu` propietatetik lortzen du berea. Beste edozein widgetek [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) mixina nahasten du eta [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) haur bat dauka, inoiz barrara batzen ez dena:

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

Aukeratutako komandoa ostalaritik exekutatzen da, ez teklatua zuen elementutik. Gainidatzi [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) erakuslearen azpian dagoenaren araberako menu bat eraikitzeko.

## Komando-paleta

Alt+Shift+P teklak Navigatorren komando-paleta irekitzen du: komandoa duten `MenuItem` guztiak, gaituak zein grisez daudenak, teklatua zegoen lekutik ikusita, gehi tekla-taula batek han lotzen dituen izenburudun komando guztiak. Komando berri batek ez du ezer gehiagorik behar bertan agertzeko: `title` duen menu-elementu bat edo laster-tekla bat nahikoa da.
