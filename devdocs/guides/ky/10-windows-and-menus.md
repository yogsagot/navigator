<!-- source: 805c5d2b0d41 -->
# Терезелер жана менюлар

Терезелер [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) үстүндө бири-бирин жаап жайгашат;
алардын ар бири — колдонуучу сүйрөй, өлчөмүн өзгөртө, чоңойто жана жаба ала турган
[`Window`](../../reference/navml/widgets/window/window.md#window). Менюлар — көрүнбөгөн пункт виджеттеринин
дарактары, аларды [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) же
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) көрсөтөт.

## Белгилөөдөгү терезе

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

- **Тик бурчтук — бул абал.** Сүйрөө, өлчөмүн өзгөртүү жана чоңойтуу `x`, `y`, `width` жана `height` маанилерин
  ыйгарат, ошондуктан аларга баштапкы маанилерди байланыштыруу менен эмес, `=` менен бериңиз.
- `first_focus` терезе активдүү болгон сайын клавиатура өтө турган башкаруу элементин атайт.
- `zoomable`, `resizable`, `closable` жана `tileable` (баары демейки боюнча күйүк) терезе рамкасынын бөлүктөрүн
  өчүрөт.
- `zoomed = True` терезени иш тактаны толтуруп ачат.

## Ачуу, алдыга чыгаруу жана жабуу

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

| Чакыруу | Эмне кылат |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | эң үстүнө кошот, номер берет, ага клавиатураны берет |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | алдыга чыгарат жана клавиатура мурда болгон башкаруу элементин ага кайтарат |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | жайгаштырат, иш тактанын ичинде жана минималдуу өлчөмүнөн кичирейтпей |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | иш тактаны толтурат же мурунку абалына кайтат |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: жебелер жылдырат, Shift+жебелер өлчөмүн өзгөртөт, Enter калтырат, Esc жокко чыгарат |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Терезе > Катар*, *Тепкич*, *Баарын жабуу* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | колдонуучу сурагандай жабат: терезе талап кылса, адегенде сурайт |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | дароо, суроосуз жабат |

`Desktop.open_windows` — терезелердин реактивдүү кортежи, терезе ачылганда же жабылганда алмаштырылат; баарын
көрсөтүү үчүн ага байланыштырыңыз. *Терезе > Тизме* (Alt+0) — бул `WindowManager` буйругу, аны иш такта аткарат; ал ар
бир терезени [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) боюнча тизмелейт, аны
терезе кайра аныктай алат.

Иш тактанын өз баскычтары: Ctrl+F5 өлчөм/жылдыруу, Alt+Z чоңойтуу, F9/Shift+F9 кийинки/мурунку, Ctrl+F4 жабуу, Alt+0
тизме.

## Жабуудан мурун суроо

Жоготуп ала турган нерсеси бар терезе муну синхрондуу
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) методунда билдирет, ал эми диалог
көрсөтө ала турган [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) методунда
сурайт. Жабуу белгиси, Ctrl+F4, *Баарын жабуу* жана программадан чыгуу — баары алар аркылуу өтөт.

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

## Белгилөөдөгү меню тилкеси

Менюлар дарак катары жазылат. `SubMenu` меню кутусун ачат, `MenuItem` буйрукту сурайт, `MenuLine` — бөлгүч сызык.
Бир саптуу форма ар бир пунктту бир сапта калтырат:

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

- Буйругун азыр эч ким аткара албаган пункт боз болот; `command` жок пункт ар дайым боз.
- `key` буйрукту эч бир баскычтар таблицасы байлабаган учурда гана көрсөтүлөт; байланган баскыч байлоонун өзүнөн
  окулат.
- `tooltip` ачык менюнун үстүндө көрүнөт; `help_topic` — пункт белгиленип турганда F1 көрсөтө турган тема.
- Пункттун жанындагы ✓ — буйруктун `checks()` (`commands:` блогундагы `checked:` сабы); `ticked: True` аны ар
  дайым белгилейт.
- Ар бир ички менюга `id` бериңиз: Python аны ушул аркылуу табат (`main_menu.window`).

## Терезенин өз менюсу

Терезенин бала `SubMenu` элементи ошол терезе активдүү кезде меню тилкесине кошулат жана `after`/`before` (тилкедеги
англисче аталыш) боюнча жайгашат. `local_menu` ошол эле менюну терезенин оң баскыч менен чыкылдатуу жана Shift+F10
менюсу кылат:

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

Тилке мындай менюларды анын [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext)
касиети ошол терезе болгондо көрсөтөт; Navigator аны иш тактанын активдүү терезесине байланыштырат.

## Python'дон менюлар

`MenuBar` жана `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)
методдорун бөлүшөт. Таяныч (`before=`, `after=`, `remove_entry`) — бул пункттун өзү, анын тильдасыз англисче
аталышы же буйрук.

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

## Калкып чыгуучу менюлар

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) бир `SubMenu` менюну каалаган
жерде көрсөтөт жана тандалган `MenuItem` пунктун же `None` кайтарат. Диалог сыяктуу эле, ал `spawn` менен башталат
жана ошол жерде күтүлөт.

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

## Контексттик менюлар

Оң баскыч менен чыкылдатуу, Menu баскычы же Shift+F10 виджеттин контексттик менюсун ачат. Терезе аны `local_menu`
аркылуу алат. Башка ар кандай виджет
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) аралашмасын
(mixin) кошот жана [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) бала
виджетин кармайт, ал эч качан меню тилкесине кошулбайт:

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

Тандалган буйрук клавиатурага ээ болгон виджеттен эмес, хосттон аткарылат. Көрсөткүчтүн астындагы нерсеге жараша
менюну түзүү үчүн
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)
методун кайра аныктаңыз.

## Буйруктар палитрасы

Alt+Shift+P Navigator'дун буйруктар палитрасын ачат: клавиатура турган жерден жеткиликтүү, буйругу бар ар бир
`MenuItem` (иштеп турганы да, боз болгону да), плюс ошол жерде баскычтар таблицасы байлаган, аталышы бар ар бир
буйрук. Жаңы буйрук палитрада пайда болушу үчүн кошумча эч нерсе керек эмес: `title` бар меню пункту же баскычты
байлоо жетиштүү.
