<!-- source: 805c5d2b0d41 -->
# Penjireler we menýular

Penjireler [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop)-da biri-biriniň üstüne düşüp ýerleşýär,
her biri ulanyjynyň süýräp, ölçegini üýtgedip, ulaldyp we ýapyp bilýän
[`Window`](../../reference/navml/widgets/window/window.md#window)-y. Menýular görünmeýän element widjetleriniň
agaçlarydyr, olary [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ýa-da
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) görkezýär.

## Belgilemede penjire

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

- **Gönüburçluk ýagdaýdyr.** Süýremek, ölçegini üýtgetmek we ulaltmak `x`, `y`, `width` we `height`-e baha berýär,
  şonuň üçin olara başlangyç bahany `=` bilen beriň, hiç haçan baglama bilen däl.
- `first_focus` penjire her gezek işjeň bolanda klawiaturanyň geçýän dolandyryş elementini görkezýär.
- `zoomable`, `resizable`, `closable` we `tileable` (hemmesi bellenen ýagdaýda açyk) çarçuwanyň bölekleriniň
  degişlisini öçürýär.
- `zoomed = True` ony iş stolyny dolduryp açýar.

## Açmak, öňe çykarmak we ýapmak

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

| Çagyryş | Näme edýär |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | iň üstüne goşýar, oňa belgi berýär, klawiaturany berýär |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | öňe çykarýar we klawiaturanyň öňki dolandyryş elementini yzyna berýär |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | ýerleşdirýär, iş stolunda we iň kiçi ölçeginden uly saklaýar |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | iş stolyny doldurýar ýa-da yzyna gaýdýar |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: peýkamlar süýşürýär, Shift+peýkamlar ölçegini üýtgedýär, Enter saklaýar, Esc yzyna goýýar |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Penjire > Ýanaşyk*, *Basgançak*, *Hemmesini ýapmak* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | ulanyjynyň soraýşy ýaly ýapýar: penjire soramaly bolsa, ilki soraýar |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | häzir, soragsyz ýapýar |

`Desktop.open_windows` penjireleriň reaktiw kortežidir, biri açylanda ýa-da ýapylanda çalşyrylýar; hemmesini
görkezmek üçin oňa baglaň. *Penjire > Sanaw* (Alt+0) iş stolunyň işledýän `WindowManager` buýrugydyr; ol her
penjiräni [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) boýunça sanaýar, penjire ony
gaýtadan kesgitläp (override) biler.

Iş stolunyň öz düwmeleri: Ctrl+F5 ölçeg/süýşürmek, Alt+Z ulaltmak, F9/Shift+F9 indiki/öňki, Ctrl+F4 ýapmak, Alt+0
sanaw.

## Ýapmazdan öň soramak

Ýitirjek zady bolan penjire muny sinhron [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask)-da
aýdýar we dialog penjiresini görkezip bilýän
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close)-da soraýar. Ýapmak nyşany,
Ctrl+F4, *Hemmesini ýapmak* we programmadan çykmak hemmesi olaryň üsti bilen geçýär.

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

## Belgilemede menýu zolagy

Menýular agaç görnüşinde ýazylýar. `SubMenu` menýu gutusyny açýar, `MenuItem` buýruk soraýar, `MenuLine` aýyryjy çyzykdyr.
Setiriçi görnüş her elementi bir setirde saklaýar:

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

- Häzir hiç zadyň işledip bilmeýän buýrugy bolan element çal bolýar; `command`-y bolmadyk element hemişe çal bolýar.
- `key` diňe hiç bir düwme tablisasy buýrugy baglamaýan wagty görkezilýär; baglanan düwme baglamadan okalýar.
- `tooltip` açyk menýunyň üstünde görkezilýär; `help_topic` element saýlanyp durka F1-iň görkezýän zadydyr.
- Elementiň ýanyndaky ✓ buýrugyň `checks()`-idir (`commands:` blogundaky `checked:` setiri); `ticked: True` ony
  islendik ýagdaýda belleýär.
- Her kiçi menýuda `id` bolmaly: Python ony şonuň bilen tapýar (`main_menu.window`).

## Penjiräniň öz menýusy

Penjiräniň çagasy bolan `SubMenu` şol penjire işjeň wagty zolaga goşulýar, `after`/`before` (zolagyň iňlisçe
ýazgysy) bilen ýerleşdirilýär. `local_menu` şol menýuny sag basyş we Shift+F10 menýusy edýär:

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

Zolak şeýle menýulary öz [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-i şol
penjire bolanda görkezýär; Navigator ony iş stolunyň işjeň penjiresine baglaýar.

## Python-dan menýular

`MenuBar` we `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)-iň
metodlaryny paýlaşýar. Daýanç (`before=`, `after=`, `remove_entry`) element, onuň tildesiz iňlisçe ýazgysy ýa-da
buýruk bolup biler.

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

## Açylýan menýular

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) bir `SubMenu`-ny islendik ýerde
görkezýär we saýlanan `MenuItem`-i ýa-da `None` jogap berýär. Dialog penjiresi ýaly, ol `spawn` bilen başladylýar
we şol ýerde garaşylýar.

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

## Kontekst menýulary

Sag basyş, Menu düwmesi ýa-da Shift+F10 widjetiň kontekst menýusyny açýar. Penjire ony `local_menu`-dan alýar.
Beýleki islendik widjet [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
garyndysyny goşýar we hiç haçan zolaga goşulmaýan
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) çagasyny saklaýar:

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

Saýlanan buýruk klawiaturanyň kimde bolandygyndan däl-de, eýesinden (host) işleýär. Görkezijiniň aşagyndaky zada
bagly menýu gurmak üçin
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)-ny
gaýtadan kesgitläň.

## Buýruklar palitrasy

Alt+Shift+P Navigator-yň buýruklar palitrasyny açýar: klawiaturanyň bolan ýerinden elýeterli ýa-da çal bolan
buýrukly her `MenuItem`, üstesine şol ýerde düwme tablisasynyň baglaýan atly (`title`-ly) her buýrugy. Täze
buýrugyň görünmegi üçin goşmaça hiç zat gerek däl: `title`-ly menýu elementi ýa-da düwme baglamasy ýeterlik.
