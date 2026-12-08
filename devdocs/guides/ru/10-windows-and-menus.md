<!-- source: 805c5d2b0d41 -->
# Окна и меню

Окна находятся на [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) и перекрывают друг друга;
каждое из них — [`Window`](../../reference/navml/widgets/window/window.md#window), которое пользователь может
перетаскивать, менять в размере, разворачивать и закрывать. Меню — это деревья невидимых виджетов-пунктов, которые
показывает [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) или
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Окно в разметке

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

- **Прямоугольник окна — это состояние.** Перетаскивание, изменение размера и разворачивание присваивают `x`, `y`,
  `width` и `height`, поэтому задавайте им начальные значения через `=`, никогда не привязкой.
- `first_focus` называет элемент управления, к которому переходит клавиатура всякий раз, когда окно становится
  активным.
- `zoomable`, `resizable`, `closable` и `tileable` (по умолчанию все включены) отключают части рамки окна.
- `zoomed = True` открывает окно развёрнутым на весь рабочий стол.

## Открытие, перенос на передний план и закрытие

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

| Вызов | Что делает |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | добавляет окно поверх остальных, нумерует его и передаёт ему клавиатуру |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | поднимает окно и возвращает клавиатуру элементу управления, у которого она была |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | размещает окно, удерживая его на рабочем столе и не меньше минимального размера |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | разворачивает на весь рабочий стол или возвращает обратно |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: стрелки перемещают, Shift+стрелки меняют размер, Enter оставляет, Esc отменяет |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Окна > Уложить черепицей, Каскад, Закрыть все |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | закрывает так, как попросил пользователь: сначала спрашивает, если окно должно спросить |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | закрывает сразу, без вопросов |

`Desktop.open_windows` — реактивный кортеж окон, который заменяется, когда окно открывается или закрывается;
привяжитесь к нему, чтобы показать их все. *Окна > Список* (Alt+0) — это команда `WindowManager`, которую выполняет
рабочий стол; она перечисляет каждое окно по
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), который окно может переопределить.

Собственные клавиши рабочего стола: Ctrl+F5 — размер/сдвиг, Alt+Z — развернуть, F9/Shift+F9 — следующее/предыдущее,
Ctrl+F4 — закрыть, Alt+0 — список.

## Вопрос перед закрытием

Окно, которому есть что терять, сообщает об этом в
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), который синхронен, и спрашивает в
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), который может показать диалог.
Значок закрытия, Ctrl+F4, *Закрыть все* и выход из программы — всё проходит через них.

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

## Строка меню в разметке

Меню записываются деревом. `SubMenu` открывает окно меню, `MenuItem` запрашивает команду, `MenuLine` — разделитель.
Встроенная форма записи держит каждый пункт на одной строке:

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

- Пункт, команду которого сейчас ничто не может выполнить, показывается серым; пункт без `command` серый всегда.
- `key` показывается, только пока ни одна таблица клавиш не назначает команду; назначенная клавиша берётся из
  назначения.
- `tooltip` показывается над открытым меню; `help_topic` — то, что показывает F1, пока пункт выделен.
- Галочка ✓ рядом с пунктом — это `checks()` команды (строка `checked:` в блоке `commands:`); `ticked: True` ставит
  её в любом случае.
- Давайте каждому подменю `id`: так его находит Python (`main_menu.window`).

## Собственное меню окна

Дочерний `SubMenu` окна присоединяется к строке меню, пока это окно активно, и размещается по `after`/`before`
(английская подпись в строке меню). `local_menu` делает это же меню меню правого щелчка и Shift+F10:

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

Строка меню показывает такие меню, когда её
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) — это окно; Navigator привязывает
его к активному окну рабочего стола.

## Меню из Python

`MenuBar` и `SubMenu` разделяют методы
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Якорь (`before=`, `after=`,
`remove_entry`) — это пункт, его английская подпись без тильд или команда.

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

## Всплывающие меню

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) показывает один `SubMenu` в любом
месте и отвечает выбранным `MenuItem` или `None`. Как и диалог, его запускают через `spawn` и ждут там.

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

## Контекстные меню

Правый щелчок, клавиша Menu или Shift+F10 открывают контекстное меню виджета. Окно получает его из `local_menu`.
Любой другой виджет подмешивает [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
и держит дочерний [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), который
никогда не присоединяется к строке меню:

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

Выбранная команда выполняется от виджета-владельца, а не от того, у кого была клавиатура. Переопределите
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), чтобы
строить меню, зависящее от того, что находится под указателем.

## Палитра команд

Alt+Shift+P открывает палитру команд Navigator. В ней есть каждый доступный или серый `MenuItem` с командой, если
смотреть с того места, где была клавиатура, и каждая команда с заголовком, которую там назначает таблица клавиш. Новой команде
ничего не нужно, чтобы там появиться: достаточно пункта меню или назначения клавиши с `title`.
