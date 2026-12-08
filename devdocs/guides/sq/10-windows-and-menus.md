<!-- source: 805c5d2b0d41 -->
# Dritaret dhe menytë

Dritaret jetojnë në një [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), të mbivendosura, secila
një [`Window`](../../reference/navml/widgets/window/window.md#window) që përdoruesi mund ta zhvendosë, t'i ndryshojë
madhësinë, ta zmadhojë dhe ta mbyllë. Menytë janë pemë widget-esh të padukshme për zërat, që i shfaq një
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ose një
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Një dritare në shënjim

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

- **Drejtkëndëshi është gjendje.** Një zhvendosje, një ndryshim madhësie dhe një zmadhim caktojnë `x`, `y`, `width`
  dhe `height`, prandaj jepuni vlera fillestare me `=`, kurrë me një lidhje.
- `first_focus` emërton kontrollin te i cili shkon tastiera sa herë që dritarja bëhet aktive.
- `zoomable`, `resizable`, `closable` dhe `tileable` (të gjitha të ndezura si parazgjedhje) fikin pjesët e kornizës.
- `zoomed = True` e hap duke mbushur desktopin.

## Hapja, ngritja përpara dhe mbyllja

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

| Thirrja | Çfarë bën |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | e shton sipër, i jep një numër, i jep tastierën |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | e ngre përpara dhe i kthen kontrollin që kishte tastierën |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | e vendos, brenda desktopit dhe jo nën madhësinë e saj minimale |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | mbush desktopin, ose kthehet mbrapsht |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: shigjetat zhvendosin, Shift+shigjetat ndryshojnë madhësinë, Enter e mban, Esc e zhbën |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Dritarja > Pllaka, Kaskadë, Mbyll të gjitha |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | mbyll si e kërkoi përdoruesi: pyet më parë nëse dritarja duhet të pyesë |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | mbyll tani, pa pyetje |

`Desktop.open_windows` është një tuple reaktiv i dritareve, që zëvendësohet kur hapet ose mbyllet njëra prej tyre;
lidhuni me të për t'i shfaqur të gjitha. Dritarja > Lista (Alt+0) është komanda `WindowManager`, të cilën e ekzekuton
desktopi; ajo e rendit çdo dritare sipas
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), të cilën një dritare mund ta
mbishkruajë.

Tastet e vetë desktopit: Ctrl+F5 madhësia/zhvendosja, Alt+Z zmadhimi, F9/Shift+F9 tjetra/e mëparshmja, Ctrl+F4
mbyllja, Alt+0 lista.

## Pyetja përpara mbylljes

Një dritare që ka diçka për të humbur e thotë këtë në
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), e cila është sinkrone, dhe pyet në
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), e cila mund të shfaqë një kuti
dialogu. Ikona e mbylljes, Ctrl+F4, Mbyll të gjitha dhe dalja nga programi kalojnë të gjitha përmes tyre.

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

## Shiriti i menysë në shënjim

Menytë shkruhen si pemë. `SubMenu` hap një kuti, `MenuItem` kërkon një komandë, `MenuLine` është ndarës. Forma në
një rresht e mban çdo zë në një rresht të vetëm:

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

- Një zë, komandën e të cilit nuk mund ta ekzekutojë asgjë tani, është gri; një zë pa `command` është gjithmonë gri.
- `key` shfaqet vetëm kur asnjë tabelë tastesh nuk e lidh komandën; një tast i lidhur lexohet nga lidhja.
- `tooltip` shfaqet mbi menynë e hapur; `help_topic` është ajo që shfaq F1 kur zëri është i theksuar.
- Një ✓ pranë një zëri është `checks()` i komandës (një rresht `checked:` në një bllok `commands:`); `ticked: True`
  e shënon pavarësisht nga kjo.
- Jepini çdo nënmenyje një `id`: kështu e gjen Python-i (`main_menu.window`).

## Menyja e vetë një dritareje

Një fëmijë `SubMenu` i një dritareje i bashkohet shiritit për sa kohë që ajo dritare është aktive, i vendosur sipas
`after`/`before` (një titull anglisht i shiritit). `local_menu` e bën të njëjtën meny menynë e saj të klikimit të
djathtë dhe të Shift+F10:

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

Shiriti i shfaq menytë e tilla kur
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) i tij është dritarja; Navigator e
lidh atë me dritaren aktive të desktopit.

## Menytë nga Python

`MenuBar` dhe `SubMenu` ndajnë metodat e
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Një pikë referimi
(`before=`, `after=`, `remove_entry`) është një zë, titulli i tij anglisht pa tilda, ose një komandë.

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

## Menytë kërcyese

Një [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) shfaq një `SubMenu` kudo dhe
përgjigjet me `MenuItem`-in e zgjedhur, ose `None`. Ashtu si një kuti dialogu, niset me `spawn` dhe pritet atje me
`await`.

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

## Menytë e kontekstit

Një klikim i djathtë, tasti Menu ose Shift+F10 hap menynë e kontekstit të një widget-i. Një dritare e merr një të tillë
nga `local_menu`. Çdo widget tjetër përzien
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) dhe mban një fëmijë
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), i cili nuk i bashkohet
kurrë shiritit:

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

Komanda e zgjedhur ekzekutohet nga strehuesi, jo nga ai që kishte tastierën. Mbishkruani
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) për të
ndërtuar një meny që varet nga ajo që ndodhet nën treguesin e miut.

## Paleta e komandave

Alt+Shift+P hap paletën e komandave të Navigator: çdo `MenuItem` me një komandë, i aktivizuar ose gri, nga vendi ku
ishte tastiera, plus çdo komandë me titull që e lidh atje një tabelë tastesh. Një komandë e re nuk ka nevojë për asgjë
shtesë që të shfaqet: mjafton një zë menyje ose një tast i shkurtër me `title`.
