<!-- source: 805c5d2b0d41 -->
# Терезелер мен мәзірлер

Терезелер [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) үстінде бір-бірін жауып орналасады;
әрқайсысы -- пайдаланушы сүйреп апара, өлшемін өзгерте, үлкейте және жаба алатын
[`Window`](../../reference/navml/widgets/window/window.md#window). Мәзірлер -- көрінбейтін тармақ виджеттерінің
ағаштары, оларды [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) немесе
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) көрсетеді.

## Белгілеудегі терезе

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

- **Тіктөртбұрыш -- күй.** Сүйреу, өлшемін өзгерту және үлкейту `x`, `y`, `width` және `height` мәндерін береді,
  сондықтан оларға байлау емес, `=` арқылы бастапқы мән беріңіз.
- `first_focus` терезе белсенді болған сайын пернетақта өтетін басқару элементін атайды.
- `zoomable`, `resizable`, `closable` және `tileable` (бәрі әдепкі бойынша қосулы) терезе безендіруінің
  бөліктерін өшіреді.
- `zoomed = True` терезені жұмыс үстелін толтырып ашады.

## Ашу, алдыға шығару және жабу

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

| Шақыру | Не істейді |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | ең үстіне қосады, нөмір береді, пернетақтаны береді |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | алдыға шығарады және пернетақтаны бұрын ұстаған басқару элементіне қайтарады |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | орналастырады, жұмыс үстелінің ішінде және ең кіші өлшемінен үлкен етіп ұстайды |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | жұмыс үстелін толтырады немесе бұрынғы күйге қайтады |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: бағыт пернелері жылжытады, Shift+бағыт пернелері өлшемін өзгертеді, Enter сақтайды, Esc қайтарады |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Терезе > Қатар*, *Баспалдақ*, *Барлығын жабу* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | пайдаланушы сұрағандай жабады: терезеге қажет болса, алдымен сұрайды |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | дереу, сұрақсыз жабады |

`Desktop.open_windows` -- терезелердің реактивті кортежі, терезе ашылғанда немесе жабылғанда ол ауыстырылады;
барлығын көрсету үшін оған байлаңыз. *Терезе > Тізім* (Alt+0) -- жұмыс үстелі орындайтын `WindowManager`
пәрмені; ол әр терезені [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) бойынша
тізімдейді, терезе бұл әдісті қайта анықтай алады.

Жұмыс үстелінің өз пернелері: Ctrl+F5 өлшем/жылжыту, Alt+Z үлкейту, F9/Shift+F9 келесі/алдыңғы, Ctrl+F4 жабу,
Alt+0 тізім.

## Жаппас бұрын сұрау

Жоғалтатын нәрсесі бар терезе мұны синхронды
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) әдісінде айтады және диалог терезесін
көрсете алатын [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) әдісінде сұрайды.
Жабу белгішесі, Ctrl+F4, *Барлығын жабу* және бағдарламадан шығу -- бәрі солар арқылы өтеді.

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

## Белгілеудегі мәзір жолы

Мәзірлер ағаш түрінде жазылады. `SubMenu` мәзір терезесін ашады, `MenuItem` пәрменді сұратады, `MenuLine` -- бөлгіш.
Жолдағы (inline) түр әр тармақты бір жолда ұстайды:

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

- Қазір ештеңе орындай алмайтын пәрмені бар тармақ сұр болады; `command` жоқ тармақ әрқашан сұр.
- `key` ешбір пернелер кестесі пәрменді байламаған кезде ғана көрсетіледі; байланған перне тағайындаудан оқылады.
- `tooltip` ашық мәзірдің үстінде көрсетіледі; `help_topic` -- тармақ ерекшеленіп тұрғанда F1 көрсететін бет.
- Тармақтың жанындағы ✓ -- пәрменнің `checks()` нәтижесі (`commands:` блогындағы `checked:` жолы); `ticked: True`
  оны қалай болса да белгілейді.
- Әр ішкі мәзірге `id` беріңіз: Python оны солай табады (`main_menu.window`).

## Терезенің өз мәзірі

Терезенің `SubMenu` ішкі элементі сол терезе белсенді болған кезде мәзір жолына қосылады, оның орнын `after`/`before`
(мәзір жолындағы ағылшынша жазу) анықтайды. `local_menu` сол мәзірді терезенің оң жақ шерту және Shift+F10
мәзіріне айналдырады:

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

Мәзір жолы мұндай мәзірлерді өзінің
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) қасиеті сол терезе болғанда
көрсетеді; Navigator оны жұмыс үстелінің белсенді терезесіне байлайды.

## Python-нан мәзірлер

`MenuBar` және `SubMenu` [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer)
әдістерін ортақ пайдаланады. Тірек (`before=`, `after=`, `remove_entry`) -- тармақтың өзі, оның тильдасыз ағылшынша
жазуы немесе пәрмен.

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

## Қалқымалы мәзірлер

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) бір `SubMenu` мәзірін кез
келген жерде көрсетеді және таңдалған `MenuItem` тармағын немесе `None` қайтарады. Диалог терезесі сияқты, ол
`spawn` арқылы іске қосылады және сол жерде күтіледі (await).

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

## Контекстік мәзірлер

Оң жақ шерту, Menu пернесі немесе Shift+F10 виджеттің контекстік мәзірін ашады. Терезе оны `local_menu` арқылы
алады. Кез келген басқа виджет
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) қоспасын
қосады және мәзір жолына ешқашан қосылмайтын
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) ішкі элементін ұстайды:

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

Таңдалған пәрмен пернетақтаны ұстап тұрған элементтен емес, иесінен (host) орындалады. Тышқан меңзерінің астындағы нәрсеге
тәуелді мәзір құру үшін
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)
әдісін қайта анықтаңыз.

## Пәрмендер палитрасы

Alt+Shift+P Navigator-дың пәрмендер палитрасын ашады: пернетақта тұрған жерден көрінетін, пәрмені бар әр `MenuItem`
(қолжетімді немесе сұр), сонымен қатар сол жерде пернелер кестесі байлайтын `title` бар әр пәрмен. Жаңа пәрменнің
палитрада көрінуі үшін қосымша ештеңе қажет емес: `title` бар мәзір тармағы немесе перне тағайындауы жеткілікті.
