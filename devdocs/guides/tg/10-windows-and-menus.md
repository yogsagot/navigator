<!-- source: 805c5d2b0d41 -->
# Тирезаҳо ва менюҳо

Тирезаҳо дар [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) ҷой доранд ва якдигарро
мепӯшонанд; ҳар кадом [`Window`](../../reference/navml/widgets/window/window.md#window) аст, ки корбар метавонад онро
кашад, андозаашро тағйир диҳад, калон кунад ва пӯшад. Менюҳо дарахтҳои виҷетҳои ноаёни бандҳо мебошанд, ки
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) ё
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) онҳоро нишон медиҳад.

## Тиреза дар нишонагузорӣ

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

- **Росткунҷа ҳолат аст.** Кашидан, тағйири андоза ва калон кардан ба `x`, `y`, `width` ва `height` қимат таъин
  мекунанд, бинобар ин ба онҳо қимати ибтидоиро бо `=` диҳед, ҳеҷ гоҳ пайвастан не.
- `first_focus` унсури идоракуниеро ном мебарад, ки ҳар бор тиреза фаъол шавад, клавиатура ба он меравад.
- `zoomable`, `resizable`, `closable` ва `tileable` (ҳама бе ишора фаъол) қисмҳои чаҳорчӯбаро хомӯш мекунанд.
- `zoomed = True` онро ба тамоми мизи корӣ кушода мекунад.

## Кушодан, ба пеш овардан ва пӯшидан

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

| Даъват | Чӣ мекунад |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | ба болои ҳама илова мекунад, рақам медиҳад ва клавиатураро ба он медиҳад |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | онро ба пеш меорад ва клавиатураро ба унсури идоракуние, ки пештар дошт, бармегардонад |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | онро ҷойгир мекунад, дар доираи мизи корӣ ва на хурдтар аз андозаи ҳадди ақалаш |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | мизи кориро пур мекунад ё бармегардад |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: тирҳо ҳаракат медиҳанд, Shift+тирҳо андозаро тағйир медиҳанд, Enter нигоҳ медорад, Esc бекор мекунад |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Тиреза > Паҳлӯ ба паҳлӯ*, *Зинапоя*, *Ҳамаро пӯшидан* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | мепӯшад, чунон ки корбар хост: агар тиреза бояд пурсад, аввал мепурсад |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | ҳозир мепӯшад, бе савол |

`Desktop.open_windows` кортежи реактивии тирезаҳост, ки ҳангоми кушода ё пӯшида шудани тиреза иваз мешавад; барои
нишон додани ҳамаи онҳо ба он пайвастан кунед. *Тиреза > Рӯйхат* (Alt+0) фармони `WindowManager` аст, ки мизи корӣ
иҷро мекунад; он ҳар тирезаро бо [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name)
номбар мекунад, ки тиреза метавонад онро аз нав муайян кунад.

Тугмаҳои худи мизи корӣ: Ctrl+F5 андоза/ҳаракат, Alt+Z калон кардан, F9/Shift+F9 навбатӣ/қаблӣ, Ctrl+F4 пӯшидан,
Alt+0 рӯйхат.

## Пурсидан пеш аз пӯшидан

Тирезае, ки чизи гумшаванда дорад, инро дар
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) мегӯяд, ки синхронӣ аст, ва дар
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) мепурсад, ки метавонад равзанаи
гуфтугӯ нишон диҳад. Нишонаи пӯшидан, Ctrl+F4, *Ҳамаро пӯшидан* ва баромадан аз барнома ҳама аз онҳо мегузаранд.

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

## Навори меню дар нишонагузорӣ

Менюҳо ҳамчун дарахт навишта мешаванд. `SubMenu` қуттиро мекушояд, `MenuItem` фармон дархост мекунад, `MenuLine`
ҷудокунанда аст. Шакли дарунсатрӣ ҳар бандро дар як сатр нигоҳ медорад:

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

- Банде, ки фармонашро ҳоло ҳеҷ кас иҷро карда наметавонад, хира мешавад; банди бе `command` ҳамеша хира аст.
- `key` танҳо то даме нишон дода мешавад, ки ҳеҷ ҷадвали тугмаҳо фармонро ба тугма пайваст накардааст; тугмаи
  пайвастшуда аз худи пайвастан хонда мешавад.
- `tooltip` болои менюи кушода нишон дода мешавад; `help_topic` он аст, ки F1 ҳангоми равшан будани банд нишон
  медиҳад.
- Аломати ✓ дар паҳлӯи банд `checks()`-и фармон аст (сатри `checked:` дар блоки `commands:`); `ticked: True` онро
  новобаста аз ин қайд мекунад.
- Ба ҳар зерменю `id` диҳед: Python онро бо ҳамин меёбад (`main_menu.window`).

## Менюи худи тиреза

Фарзанди `SubMenu`-и тиреза то даме ки ҳамон тиреза фаъол аст, ба навор ҳамроҳ мешавад ва ҷояш бо `after`/`before`
(сарлавҳаи англисии навор) муайян мешавад. `local_menu` ҳамон менюро менюи клики рост ва Shift+F10-и он мекунад:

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

Навор чунин менюҳоро вақте нишон медиҳад, ки
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)-и он ҳамон тиреза бошад;
Navigator онро ба тирезаи фаъоли мизи корӣ пайваст мекунад.

## Менюҳо аз Python

`MenuBar` ва `SubMenu` методҳои
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)-ро муштарак доранд. Лангар
(`before=`, `after=`, `remove_entry`) ин банд, сарлавҳаи англисии он бе тилдаҳо ё фармон аст.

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

## Менюҳои пайдошаванда

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) як `SubMenu`-ро дар ҳар ҷое
нишон медиҳад ва `MenuItem`-и интихобшуда ё `None`-ро ҷавоб медиҳад. Мисли равзанаи гуфтугӯ, он бо `spawn` оғоз
мешавад ва дар ҳамон ҷо интизори он мешаванд (await).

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

## Менюҳои контекстӣ

Клики рост, тугмаи Menu ё Shift+F10 менюи контекстии виҷетро мекушояд. Тиреза онро аз `local_menu` мегирад. Ҳар виҷети
дигар [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)-ро омехта
мекунад ва фарзанди [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu)
дорад, ки ҳеҷ гоҳ ба навор ҳамроҳ намешавад:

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

Фармони интихобшуда аз мизбон (host) иҷро мешавад, на аз он чи клавиатураро дошт. Барои сохтани менюе, ки аз чизи
зери нишондиҳанда вобаста аст,
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)-ро аз
нав муайян кунед.

## Палитраи фармонҳо

Alt+Shift+P палитраи фармонҳои Navigator-ро мекушояд: ҳар `MenuItem`-и фаъол ё хира, ки фармон дорад, аз ҷое ки
клавиатура буд, ва илова бар он ҳар фармони сарлавҳадоре, ки ҷадвали тугмаҳо дар он ҷо пайваст мекунад. Фармони нав
барои пайдо шудан чизи иловагӣ талаб намекунад: банди меню ё пайвасти тугмаҳо бо `title` кифоя аст.
