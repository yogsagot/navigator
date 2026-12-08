<!-- source: 805c5d2b0d41 -->
# Pace û menu

Pace li ser [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) dijîn, li ser hev, her yek
[`Window`](../../reference/navml/widgets/window/window.md#window)-ek ku bikarhêner dikare bikişîne, mezinahiya wê
biguherîne, mezin bike û bigire. Menu darên widgetên tomaran ên nexuya ne, ku
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) an
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) nîşan dide.

## Paceyek bi nîşankirinê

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

- **Çarçoveya çargoşe rewş (state) e.** Kişandin, guhertina mezinahiyê û mezinkirin `x`, `y`, `width` û `height`
  dinivîsin, ji ber vê nirxên wan ên destpêkê bi `=` bide, qet bi girêdanê (binding) nede.
- `first_focus` navê wê kontrolê dide ku klavye her car diçe ser, dema ku pace çalak dibe.
- `zoomable`, `resizable`, `closable` û `tileable` (hemû bi xwe vekirî) beşên çarçoveya paceyê digirin.
- `zoomed = True` paceyê wekî tevahiya sermaseyê dagirtî vedike.

## Vekirin, anîna pêş û girtin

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

| Bang | Çi dike |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | li jor zêde dike, hejmarekê didiyê, klavyeyê didiyê |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | tîne pêş û klavyeyê dîsa dide wê kontrolê ku berê klavye li ba wê bû |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | bi cih dike, li ser sermaseyê û ji mezinahiya wê ya herî kêm mezintir dihêle |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | sermaseyê dagire, an vegere |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | `Ctrl+F5`: tîr dihejînin, `Shift`+tîr mezinahiyê diguherînin, `Enter` dihêle, `Esc` vedigerîne |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Pace > Kêlek bi kêlek*, *Pêlik*, *Hemûyan bigire* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | wekî ku bikarhêner xwestiye digire: heke divê pace bipirse, pêşî dipirse |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | niha digire, bê pirs |

`Desktop.open_windows` tuple-eke reaktîf a paceyan e, ku dema yek vedibe an tê girtin tê guhertin; ji bo nîşandana
hemûyan xwe pê ve girê bide. *Pace > Lîste* (`Alt+0`) fermana `WindowManager` e, ku sermase wê dixebitîne; ew her
paceyê bi [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) lîste dike, ku pace dikare
wê ji nû ve binivîse (override).

Bişkojkên sermaseyê bi xwe: `Ctrl+F5` mezinahî/cih, `Alt+Z` mezinkirin, `F9`/`Shift+F9` ya pêş/ya paş, `Ctrl+F4`
girtin, `Alt+0` lîste.

## Pirsîna berî girtinê

Paceyeke ku tiştek wê heye ku winda bibe, vê di
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) de dibêje, ku hevdem (synchronous) e,
û di [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) de dipirse, ku dikare
diyalogekê nîşan bide. Îkona girtinê, `Ctrl+F4`, *Hemûyan bigire* û derketin hemû di wan re derbas dibin.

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

## Rêza menuyê bi nîşankirinê

Menu wekî darekê tên nivîsandin. `SubMenu` qutiyekê vedike, `MenuItem` fermanekê dixwaze, `MenuLine` xêzeke
veqetandinê ye. Forma rêzê her tomarê di rêzekê de dihêle:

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

- Tomareke ku niha tiştek nikare fermana wê bixebitîne gewr e; tomareke bê `command` her dem gewr e.
- `key` tenê dema ku ti tabloya bişkojkan fermanê girê nede tê nîşandan; bişkojkeke girêdayî ji girêdanê tê xwendin.
- `tooltip` li ser menuya vekirî xuya dike; `help_topic` ew e ku `F1` nîşan dide dema ku tomar ronî ye.
- ✓ li kêleka tomarekê `checks()`-a fermanê ye (rêzeke `checked:` di bloka `commands:` de); `ticked: True` wê çi
  dibe bila bibe nîşan dike.
- Her binmenuyekê `id`-yek bide: Python bi wê wê dibîne (`main_menu.window`).

## Menuya paceyê bi xwe

`SubMenu`-yeke ku zaroka paceyekê ye, heta ku ew pace çalak be, dikeve rêza menuyê, li gor `after`/`before` (sernavekî
rêza menuyê bi îngilîzî) bi cih dibe. `local_menu` heman menuyê dike menuya wê ya bi tikandina rastê û `Shift+F10`:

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

Rêza menuyê van menuyan nîşan dide dema ku
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-a wê ew pace be; Navigator wê bi
paceya çalak a sermaseyê ve girê dide.

## Menu ji Python-ê

`MenuBar` û `SubMenu` metodên
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) parve dikin. Lenger
(`before=`, `after=`, `remove_entry`) tomarek e, sernavê wê yê îngilîzî bê tilde, an fermanek.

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

## Menuyên derketî (popup)

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) `SubMenu`-yekê li her derê nîşan
dide û `MenuItem`-a hilbijartî, an `None`, vedigerîne. Wekî diyalogê, bi `spawn` tê destpêkirin û li wir tê
payîn (`await`).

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

## Menuyên naverokê (context)

Tikandina rastê, bişkojka *Menu* an `Shift+F10` menuya naverokê ya widgetekê vedike. Pace wê ji `local_menu`
digire. Her widgeteke din [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
tevlî xwe dike (mixin) û zarokekî
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) digire, ku qet nakeve rêza
menuyê:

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

Fermana hilbijartî ji mêvandarê (host) dixebite, ne ji wê ku klavye li ba wê bû.
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) ji nû ve
binivîse (override) da ku menuyeke li gor tiştê di bin nîşanderê mişkê de ava bikî.

## Paleta fermanan

`Alt+Shift+P` *Paleta fermanan* a Navigator vedike: her `MenuItem`-a bi ferman, çalak an gewr, ji cihê ku klavye lê
bû, û her fermana bi sernav ku tabloyeke bişkojkan li wir girê dide. Fermaneke nû ji bo ku xuya bibe tiştekî zêde
naxwaze: tomareke menuyê an girêdaneke bişkojkê bi `title` bes e.
