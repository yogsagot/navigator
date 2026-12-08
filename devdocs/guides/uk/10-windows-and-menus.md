<!-- source: 805c5d2b0d41 -->
# Вікна та меню

Вікна живуть на [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), перекриваючи одне одного, і кожне з них — [`Window`](../../reference/navml/widgets/window/window.md#window), яке користувач може перетягувати, змінювати його розмір, розгортати й закривати. Меню — це дерева невидимих віджетів-пунктів, які показує [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) або [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Вікно в розмітці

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

- **Прямокутник — це стан.** Перетягування, зміна розміру й розгортання присвоюють `x`, `y`, `width` і `height`, тож задавайте їм початкові значення через `=`, ніколи не прив'язкою.
- `first_focus` називає елемент керування, до якого переходить клавіатура щоразу, коли вікно стає активним.
- `zoomable`, `resizable`, `closable` і `tileable` (усі типово увімкнені) вимикають відповідні частини рамки вікна.
- `zoomed = True` відкриває вікно розгорнутим на весь робочий стіл.

## Відкриття, підняття та закриття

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

| Виклик | Що робить |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | додає вікно нагору, дає йому номер і передає йому клавіатуру |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | піднімає вікно й повертає клавіатуру елементу керування, який мав її раніше |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | розміщує вікно, утримуючи його на робочому столі й не менше за мінімальний розмір |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | розгортає на весь робочий стіл або повертає назад |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: стрілки переміщують, Shift+стрілки змінюють розмір, Enter зберігає, Esc скасовує |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Вікно > Мозаїка*, *Каскад*, *Закрити всі* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | закриває так, як попросив користувач: спершу запитує, якщо вікно цього вимагає |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | закриває одразу, без запитань |

`Desktop.open_windows` — реактивний кортеж вікон, який замінюється, коли вікно відкривається чи закривається; прив'яжіться до нього, щоб показати їх усі. *Вікно > Список* (Alt+0) — це команда `WindowManager`, яку виконує робочий стіл; він показує кожне вікно за його [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), яке вікно може перевизначити.

Власні клавіші робочого столу: Ctrl+F5 — розмір/переміщення, Alt+Z — розгорнути, F9/Shift+F9 — наступне/попереднє вікно, Ctrl+F4 — закрити, Alt+0 — список.

## Запит перед закриттям

Вікно, у якому можна щось утратити, повідомляє про це в [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), який синхронний, і запитує в [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), який може показати діалог. Значок закриття, Ctrl+F4, *Закрити всі* та вихід із програми — усі проходять через них.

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

## Рядок меню в розмітці

Меню записуються деревом. `SubMenu` відкриває вікно меню, `MenuItem` запитує команду, `MenuLine` — роздільник. Вбудована форма тримає кожен пункт в одному рядку:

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

- Пункт, чию команду зараз ніщо не може виконати, затінюється; пункт без `command` затінений завжди.
- `key` показується, лише поки жодна таблиця клавіш не призначає цю команду; призначену клавішу беруть із призначення.
- `tooltip` показується над відкритим меню; `help_topic` — те, що показує F1, поки пункт підсвічений.
- ✓ біля пункту — це `checks()` команди (рядок `checked:` у блоці `commands:`); `ticked: True` ставить позначку незалежно від неї.
- Давайте кожному підменю `id`: так Python його знаходить (`main_menu.window`).

## Власне меню вікна

`SubMenu`, дочірній елемент вікна, приєднується до рядка меню, поки це вікно активне, і розміщується за `after`/`before` (англійський підпис у рядку меню). `local_menu` робить те саме меню його меню правого кліку та Shift+F10:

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

Рядок меню показує такі меню, коли його [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) — це вікно; Navigator прив'язує його до активного вікна робочого столу.

## Меню з Python

`MenuBar` і `SubMenu` мають спільні методи [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Опорна точка (`before=`, `after=`, `remove_entry`) — це пункт, його англійський підпис без тильд або команда.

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

## Спливні меню

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) показує один `SubMenu` будь-де й відповідає вибраним `MenuItem` або `None`. Як і діалог, його запускають через `spawn` і чекають на нього там.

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

## Контекстні меню

Правий клік, клавіша Menu або Shift+F10 відкривають контекстне меню віджета. Вікно отримує його з `local_menu`. Будь-який інший віджет домішує [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) і містить дочірній [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), який ніколи не приєднується до рядка меню:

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

Вибрана команда виконується від хоста, а не від того, що мало клавіатуру. Перевизначте [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), щоб будувати меню, яке залежить від того, що під вказівником.

## Палітра команд

Alt+Shift+P відкриває палітру команд Navigator: кожен `MenuItem` із командою, доступний чи затінений, з того місця, де була клавіатура, а також кожну команду з `title`, яку там призначає таблиця клавіш. Новій команді не потрібно нічого додаткового, щоб з'явитися там: досить пункту меню або призначення клавіші з `title`.
