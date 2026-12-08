<!-- source: 805c5d2b0d41 -->
# Прозорци и менюта

Прозорците се намират върху [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) и се припокриват;
всеки от тях е [`Window`](../../reference/navml/widgets/window/window.md#window), който потребителят може да мести,
оразмерява, увеличава и затваря. Менютата са дървета от невидими уиджети-елементи, които показва
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) или
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Прозорец в маркирането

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

- **Правоъгълникът е състояние.** Преместването, оразмеряването и увеличаването присвояват `x`, `y`, `width` и
  `height`, затова им давайте начални стойности с `=`, никога с обвързване.
- `first_focus` посочва контролата, която получава клавиатурата всеки път, когато прозорецът стане активен.
- `zoomable`, `resizable`, `closable` и `tileable` (всички включени по подразбиране) изключват съответните части на
  рамката.
- `zoomed = True` го отваря така, че да запълва работния плот.

## Отваряне, издигане и затваряне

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

| Извикване | Какво прави |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | добавя го най-отгоре, номерира го, дава му клавиатурата |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | издига го и връща клавиатурата на контролата, която я е имала |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | поставя го, като го държи върху работния плот и не по-малък от минималния му размер |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | запълва работния плот или се връща обратно |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: стрелките местят, Shift+стрелките оразмеряват, Enter запазва, Esc отменя |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Прозорец > Плочки*, *Каскада*, *Затваряне на всички* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | затваря както е поискал потребителят: първо пита, ако прозорецът трябва |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | затваря веднага, без въпроси |

`Desktop.open_windows` е реактивен кортеж (tuple) от прозорците, който се заменя, когато някой се отвори или затвори;
обвържете се с него, за да ги покажете всичките. *Прозорец > Списък* (Alt+0) е командата `WindowManager`, която
работният плот изпълнява; тя изброява всеки прозорец чрез
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), който прозорецът може да предефинира.

Собствените клавиши на работния плот: Ctrl+F5 размер/преместване, Alt+Z увеличаване, F9/Shift+F9 следващ/предишен,
Ctrl+F4 затваряне, Alt+0 списъкът.

## Питане преди затваряне

Прозорец, който има какво да загуби, казва това в
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), който е синхронен, и пита в
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), който може да покаже диалогов
прозорец. Иконата за затваряне, Ctrl+F4, *Затваряне на всички* и изходът от програмата минават през тях.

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

## Лентата с менюта в маркирането

Менютата се пишат като дърво. `SubMenu` отваря прозорче, `MenuItem` иска команда, `MenuLine` е разделител.
Вграденият запис държи всеки елемент на един ред:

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

- Елемент, чиято команда в момента никой не може да изпълни, е посивен; елемент без `command` е винаги посивен.
- `key` се показва само докато никоя таблица с клавиши не обвързва командата; обвързаният клавиш се взема от
  клавишната комбинация.
- `tooltip` се показва над отвореното меню; `help_topic` е това, което F1 показва, докато елементът е осветен.
- Отметката ✓ до елемента е `checks()` на командата (ред `checked:` в блок `commands:`); `ticked: True` я
  поставя независимо от това.
- Давайте на всяко подменю `id`: така Python го намира (`main_menu.window`).

## Собствено меню на прозореца

Дете `SubMenu` на прозорец се присъединява към лентата, докато този прозорец е активен, на място, зададено с
`after`/`before` (английски надпис от лентата). `local_menu` прави същото меню негово меню за десен бутон и
Shift+F10:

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

Лентата показва такива менюта, когато нейният
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) е прозорецът; Navigator го
обвързва с активния прозорец на работния плот.

## Менюта от Python

`MenuBar` и `SubMenu` споделят методите на
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Котва (`before=`,
`after=`, `remove_entry`) е елемент, неговият английски надпис без тилди или команда.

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

## Изскачащи менюта

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) показва едно `SubMenu` където и
да е и отговаря с избрания `MenuItem` или с `None`. Както диалоговият прозорец, то се стартира със `spawn` и се
изчаква там.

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

## Контекстни менюта

Десен бутон, клавишът Menu или Shift+F10 отваря контекстното меню на уиджет. Прозорецът получава такова от
`local_menu`. Всеки друг уиджет добавя миксина
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) и съдържа дете
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), което никога не се
присъединява към лентата:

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

Избраната команда се изпълнява от хоста, а не от това, което е имало клавиатурата. Предефинирайте
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu), за да
изградите меню, което зависи от това какво има под показалеца.

## Палитрата с команди

Alt+Shift+P отваря палитрата с команди на Navigator: всеки активен или посивен `MenuItem` с команда, от мястото, където
е била клавиатурата, плюс всяка команда със заглавие, която таблица с клавиши обвързва там. Новата команда не се нуждае
от нищо допълнително, за да се появи: достатъчни са елемент на менюто или клавишна комбинация с `title`.
