<!-- source: 805c5d2b0d41 -->
# Mga window at menu

Ang mga window ay nasa isang [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), nagpapatong-patong,
at bawat isa ay isang [`Window`](../../reference/navml/widgets/window/window.md#window) na maaaring i-drag, baguhin ang
laki, i-zoom at isara ng user. Ang mga menu ay mga tree ng mga di-nakikitang widget ng item na ipinapakita ng isang
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) o isang
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Window sa markup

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

- **State ang parihaba.** Ina-assign ng drag, resize at zoom ang `x`, `y`, `width` at `height`, kaya bigyan sila ng
  panimulang value gamit ang `=`, hindi kailanman ng binding.
- Pinangangalanan ng `first_focus` ang control na pupuntahan ng keyboard tuwing nagiging aktibo ang window.
- Pinapatay ng `zoomable`, `resizable`, `closable` at `tileable` (lahat ay naka-on bilang default) ang mga bahagi ng
  frame ng window.
- Binubuksan ito ng `zoomed = True` na pinupuno ang desktop.

## Pagbubukas, pagpapaharap at pagsasara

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

| Tawag | Ginagawa |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | idagdag sa ibabaw, lagyan ng numero, ibigay rito ang keyboard |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | iharap ito at ibalik dito ang control na may hawak ng keyboard |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | ilagay ito, pinananatili sa desktop at hindi bababa sa pinakamaliit nitong laki |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | punuin ang desktop, o bumalik |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: inililipat ng mga arrow, binabago ng Shift+arrow ang laki, pinananatili ng Enter, ibinabalik ng Esc |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Window > I-tile, I-cascade, Isara lahat |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | isara gaya ng hiniling ng user: nagtatanong muna kung kailangan ng window |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | isara agad, walang tanong |

Ang `Desktop.open_windows` ay isang reactive tuple ng mga window, na pinapalitan kapag may nagbubukas o nagsasara;
i-bind ito para ipakita silang lahat. Ang Window > Listahan (Alt+0) ay ang utos na `WindowManager`, na pinapatakbo ng
desktop; inililista nito ang bawat window ayon sa
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), na maaaring i-override ng window.

Ang sariling mga key ng desktop: Ctrl+F5 laki/paglipat, Alt+Z zoom, F9/Shift+F9 susunod/nakaraan, Ctrl+F4 pagsasara,
Alt+0 ang listahan.

## Pagtatanong bago magsara

Sinasabi ito ng window na may maaaring mawala sa
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), na synchronous, at nagtatanong sa
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), na maaaring magpakita ng dialog.
Dumaraan sa kanila ang close icon, Ctrl+F4, Isara lahat at ang paglabas sa program.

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

## Ang menu bar sa markup

Isinusulat ang mga menu bilang tree. Nagbubukas ng box ang `SubMenu`, humihiling ng utos ang `MenuItem`, separator ang
`MenuLine`. Pinananatili ng inline na anyo ang bawat item sa iisang linya:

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

- Naka-grey ang item na ang utos ay walang makapagpapatakbo ngayon; laging naka-grey ang item na walang `command`.
- Ipinapakita lamang ang `key` habang walang key table na nagbi-bind sa utos; ang naka-bind na key ay binabasa mula sa
  binding.
- Lumalabas ang `tooltip` sa ibabaw ng nakabukas na menu; ang `help_topic` ang ipinapakita ng F1 habang naka-highlight
  ang item.
- Ang ✓ sa tabi ng item ay ang `checks()` ng utos (isang linyang `checked:` sa isang block na `commands:`); nilalagyan
  ito ng tsek ng `ticked: True` anuman ang mangyari.
- Bigyan ng `id` ang bawat submenu: ito ang paraan ng Python para hanapin ito (`main_menu.window`).

## Sariling menu ng window

Ang `SubMenu` na anak ng isang window ay sumasali sa bar habang aktibo ang window na iyon, inilalagay ayon sa
`after`/`before` (isang caption ng bar sa Ingles). Ginagawa ng `local_menu` ang parehong menu na menu nito sa right
click at Shift+F10:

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

Ipinapakita ng bar ang ganitong mga menu kapag ang
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) nito ay ang window; bina-bind ito
ng Navigator sa aktibong window ng desktop.

## Mga menu mula sa Python

Pinagsasaluhan ng `MenuBar` at `SubMenu` ang mga method ng
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Ang anchor (`before=`,
`after=`, `remove_entry`) ay isang item, ang Ingles na caption nito na walang tilde, o isang utos.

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

## Mga popup menu

Ipinapakita ng [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) ang isang `SubMenu`
saanman at isinasagot ang napiling `MenuItem`, o `None`. Gaya ng dialog, sinisimulan ito gamit ang `spawn` at doon
ina-await.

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

## Mga context menu

Binubuksan ng right click, ng Menu key o ng Shift+F10 ang context menu ng isang widget. Nakakakuha ang window nito mula
sa `local_menu`. Ang anumang ibang widget ay nagmi-mix in ng
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) at may hawak na
anak na [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), na hindi kailanman
sumasali sa bar:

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

Tumatakbo ang napiling utos mula sa host, hindi mula sa anumang may hawak ng keyboard. I-override ang
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) para
bumuo ng menu na nakadepende sa kung ano ang nasa ilalim ng pointer.

## Ang command palette

Binubuksan ng Alt+Shift+P ang command palette ng Navigator: bawat `MenuItem` na may utos, naka-enable man o naka-grey,
mula sa kinaroroonan ng keyboard, at bawat utos na may pamagat na bina-bind doon ng isang key table. Walang
kailangang idagdag para lumabas ang bagong utos: sapat na ang item ng menu o key binding na may `title`.
