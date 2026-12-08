<!-- source: 805c5d2b0d41 -->
# Gluggar og valmyndir

Gluggar búa á [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), hver ofan á öðrum, og hver þeirra
er [`Window`](../../reference/navml/widgets/window/window.md#window) sem notandinn getur dregið, breytt stærð á, stækkað
og lokað. Valmyndir eru tré ósýnilegra viðmótshluta, einn fyrir hvert atriði, sem
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) eða
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) sýnir.

## Gluggi í ívafi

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

- **Ferhyrningurinn er ástand.** Dráttur, stærðarbreyting og stækkun úthluta `x`, `y`, `width` og `height`, svo gefðu
  þeim upphafsgildi með `=`, aldrei bindingu.
- `first_focus` nefnir stýringuna sem lyklaborðið fer í í hvert sinn sem glugginn verður virkur.
- `zoomable`, `resizable`, `closable` og `tileable` (öll sjálfgefið á) slökkva á hlutum gluggarammans.
- `zoomed = True` opnar gluggann þannig að hann fylli skjáborðið.

## Að opna, færa fram og loka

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

| Kall | Gerir |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | setur gluggann efst, gefur honum númer og lyklaborðið |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | færir hann fram og gefur aftur lyklaborðið þeirri stýringu sem hafði það |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | staðsetur hann, innan skjáborðsins og ekki minni en lágmarksstærð hans |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | fyllir skjáborðið, eða fer til baka |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: örvar færa, Shift+örvar breyta stærð, Enter heldur, Esc afturkallar |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Gluggi > Flísa*, *Stalla*, *Loka öllum* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | lokar eins og notandinn bað um: spyr fyrst ef glugginn þarf þess |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | lokar strax, án spurninga |

`Desktop.open_windows` er hvarfgjarn túpull (tuple) glugganna, skipt út þegar gluggi opnast eða lokast; bittu við hann
til að sýna þá alla. *Gluggi > Listi* (Alt+0) er skipunin `WindowManager`, sem skjáborðið keyrir; hún telur upp hvern
glugga eftir [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), sem gluggi má yfirskrifa.

Eigin lyklar skjáborðsins: Ctrl+F5 stærð/færsla, Alt+Z stækkun, F9/Shift+F9 næsti/fyrri, Ctrl+F4 loka, Alt+0 listinn.

## Að spyrja áður en lokað er

Gluggi sem hefur einhverju að tapa segir það í
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), sem er samstillt, og spyr í
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), sem má sýna svarglugga.
Lokunartáknið, Ctrl+F4, *Loka öllum* og lokun forritsins fara öll í gegnum þær.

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

## Valmyndastikan í ívafi

Valmyndir eru skrifaðar sem tré. `SubMenu` opnar valmyndarglugga, `MenuItem` biður um skipun, `MenuLine` er
skillína. Innfellda formið heldur hverju atriði á einni línu:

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

- Atriði sem hefur skipun sem ekkert getur keyrt einmitt núna er grátt; atriði án `command` er alltaf grátt.
- `key` sést aðeins á meðan engin lyklatafla bindur skipunina; bundinn lykill er lesinn af bindingunni.
- `tooltip` sést yfir opinni valmyndinni; `help_topic` er það sem F1 sýnir á meðan atriðið er auðkennt.
- ✓ við hlið atriðis er `checks()` skipunarinnar (lína `checked:` í blokk `commands:`); `ticked: True` hakar við það
  óháð því.
- Gefðu hverri undirvalmynd `id`: þannig finnur Python hana (`main_menu.window`).

## Eigin valmynd glugga

`SubMenu` sem er barn glugga bætist við stikuna á meðan sá gluggi er virkur, staðsett með `after`/`before` (enskur
texti á stikunni). `local_menu` gerir sömu valmynd að valmynd hans fyrir hægrismell og Shift+F10:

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

Stikan sýnir slíkar valmyndir þegar
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) hennar er glugginn; Navigator
bindur hann við virka glugga skjáborðsins.

## Valmyndir úr Python

`MenuBar` og `SubMenu` deila aðferðum
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Viðmið (`before=`, `after=`,
`remove_entry`) er atriði, enski texti þess án tilda, eða skipun.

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

## Sprettivalmyndir

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) sýnir eina `SubMenu` hvar sem er
og svarar með valda `MenuItem`, eða `None`. Eins og svargluggi er hún ræst með `spawn` og beðið eftir henni þar.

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

## Samhengisvalmyndir

Hægrismellur, Menu-lykillinn eða Shift+F10 opnar samhengisvalmynd viðmótshluta. Gluggi fær hana úr `local_menu`.
Hver annar viðmótshluti blandar inn
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) og hefur
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) sem barn, sem bætist
aldrei við stikuna:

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

Valda skipunin keyrir frá hýslinum, ekki frá því sem hafði lyklaborðið. Yfirskrifaðu
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) til að
smíða valmynd sem fer eftir því hvað er undir músarbendlinum.

## Skipanaspjaldið

Alt+Shift+P opnar skipanaspjald Navigator: hvert virkt eða grátt `MenuItem` með skipun, frá þeim stað sem
lyklaborðið var á, auk hverrar skipunar með titli sem lyklatafla bindur þar. Ný skipun þarf ekkert aukalega til að
birtast: valmyndaratriði eða flýtilykill með `title` nægir.
