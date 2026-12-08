<!-- source: 805c5d2b0d41 -->
# Oynalar va menyular

Oynalar [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) ustida, bir-birini qoplab yashaydi;
har biri foydalanuvchi sudrashi, oʻlchamini oʻzgartirishi, kengaytirishi va yopishi mumkin boʻlgan
[`Window`](../../reference/navml/widgets/window/window.md#window). Menyular -- koʻrinmas band vidjetlaridan iborat
daraxtlar boʻlib, ularni [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) yoki
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) koʻrsatadi.

## Belgilashdagi oyna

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

- **Toʻrtburchak -- bu holat.** Sudrash, oʻlchamni oʻzgartirish va kengaytirish `x`, `y`, `width` va `height` ga
  qiymat beradi, shuning uchun ularning boshlangʻich qiymatlarini bogʻlash bilan emas, `=` bilan bering.
- `first_focus` oyna faol boʻlgan har safar klaviatura oʻtadigan boshqaruv elementini koʻrsatadi.
- `zoomable`, `resizable`, `closable` va `tileable` (hammasi sukut boʻyicha yoqilgan) oyna bezaklarining qismlarini
  oʻchiradi.
- `zoomed = True` oynani ish stolini toʻldirgan holda ochadi.

## Ochish, oldinga chiqarish va yopish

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

| Chaqiruv | Nima qiladi |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | eng ustiga qoʻshadi, raqam beradi, klaviaturani unga beradi |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | oldinga chiqaradi va klaviatura boʻlgan boshqaruv elementini unga qaytaradi |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | joylashtiradi, ish stolida va eng kichik oʻlchamdan katta holda saqlaydi |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ish stolini toʻldiradi yoki ortga qaytaradi |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: strelkalar siljitadi, Shift+strelkalar oʻlchamini oʻzgartiradi, Enter qoldiradi, Esc bekor qiladi |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Oyna > Yonma-yon*, *Zinapoya*, *Hammasini yopish* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | foydalanuvchi soʻragandek yopadi: kerak boʻlsa, avval soʻraydi |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | hozir, savolsiz yopadi |

`Desktop.open_windows` -- oynalarning reaktiv kortaji; oyna ochilganda yoki yopilganda u almashtiriladi. Hammasini
koʻrsatish uchun unga bogʻlang. *Oyna > Roʻyxat* (Alt+0) -- `WindowManager` buyrugʻi, uni ish stoli bajaradi; u har
bir oynani [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) boʻyicha roʻyxatlaydi,
oyna bu metodni qayta aniqlashi mumkin.

Ish stolining oʻz tugmalari: Ctrl+F5 oʻlcham/siljitish, Alt+Z kengaytirish, F9/Shift+F9 keyingi/oldingi, Ctrl+F4
yopish, Alt+0 roʻyxat.

## Yopishdan oldin soʻrash

Yoʻqotadigan narsasi bor oyna buni sinxron
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) da aytadi va muloqot oynasini
koʻrsatishi mumkin boʻlgan
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) da soʻraydi. Yopish belgisi,
Ctrl+F4, *Hammasini yopish* va dasturdan chiqish -- hammasi ular orqali oʻtadi.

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

## Belgilashdagi menyu satri

Menyular daraxt shaklida yoziladi. `SubMenu` quti ochadi, `MenuItem` buyruq soʻraydi, `MenuLine` -- ajratgich.
Qatordagi shakl har bir bandni bir qatorda saqlaydi:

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

- Buyrugʻini hozir hech narsa bajara olmaydigan band kulrang boʻladi; `command` siz band doim kulrang.
- `key` faqat buyruqni hech bir tugmalar jadvali biriktirmagan paytda koʻrsatiladi; biriktirilgan tugma
  biriktirishdan oʻqiladi.
- `tooltip` ochiq menyu ustida koʻrinadi; `help_topic` -- band ajratib koʻrsatilgan paytda F1 koʻrsatadigan narsa.
- Band yonidagi ✓ -- buyruqning `checks()` i (`commands:` blokidagi `checked:` qatori); `ticked: True` uni har
  qanday holatda belgilaydi.
- Har bir quyi menyuga `id` bering: Python uni shu orqali topadi (`main_menu.window`).

## Oynaning oʻz menyusi

Oynaning bolasi boʻlgan `SubMenu` shu oyna faol paytda menyu satriga qoʻshiladi, uning oʻrnini `after`/`before`
(satrdagi inglizcha sarlavha) belgilaydi. `local_menu` xuddi shu menyuni oynaning oʻng tugma va Shift+F10 menyusiga
aylantiradi:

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

Menyu satri bunday menyularni uning
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) i shu oyna boʻlganda koʻrsatadi;
Navigator uni ish stolining faol oynasiga bogʻlaydi.

## Python dan menyular

`MenuBar` va `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)
metodlarini baham koʻradi. Langar (`before=`, `after=`, `remove_entry`) -- bu band, uning tildasiz inglizcha
sarlavhasi yoki buyruq.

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

## Qalqib chiquvchi menyular

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) bitta `SubMenu` ni istalgan
joyda koʻrsatadi va tanlangan `MenuItem` ni yoki `None` ni javob qiladi. Muloqot oynasi kabi, u `spawn` bilan ishga
tushiriladi va oʻsha yerda kutiladi.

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

## Kontekst menyulari

Oʻng tugma bilan bosish, Menu tugmasi yoki Shift+F10 vidjetning kontekst menyusini ochadi. Oyna uni `local_menu`
dan oladi. Boshqa har qanday vidjet
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) ni aralashtiradi
va [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) bolasini saqlaydi,
u hech qachon menyu satriga qoʻshilmaydi:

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

Tanlangan buyruq klaviaturaga ega boʻlgan narsadan emas, xostdan bajariladi. Koʻrsatkich ostidagi narsaga bogʻliq
menyu qurish uchun
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) ni
qayta aniqlang.

## Buyruqlar palitrasi

Alt+Shift+P Navigator ning buyruqlar palitrasini ochadi: klaviatura turgan joydan koʻrinadigan buyruqli har bir
`MenuItem` (yoqilgan yoki kulrang), hamda u yerda tugmalar jadvali biriktirgan sarlavhali har bir buyruq. Yangi
buyruqqa paydo boʻlishi uchun qoʻshimcha hech narsa kerak emas: `title` li menyu bandi yoki tugma biriktirishi
yetarli.
