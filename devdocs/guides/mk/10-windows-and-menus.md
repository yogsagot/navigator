<!-- source: 805c5d2b0d41 -->
# Прозорци и менија

Прозорците живеат на [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), еден преку друг, и секој е
[`Window`](../../reference/navml/widgets/window/window.md#window) што корисникот може да го влече, да му ја менува
големината, да го зголеми и да го затвори. Менијата се дрва од невидливи виџети-ставки што ги прикажува
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) или
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Прозорец во јазикот за означување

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

- **Правоаголникот е состојба.** Влечењето, менувањето на големината и зголемувањето доделуваат `x`, `y`, `width` и
  `height`, па дајте им почетни вредности со `=`, никогаш со врзување.
- `first_focus` ја именува контролата до која оди тастатурата секогаш кога прозорецот ќе стане активен.
- `zoomable`, `resizable`, `closable` и `tileable` (сите по основно вклучени) ги исклучуваат деловите од рамката.
- `zoomed = True` го отвора така што ја пополнува работната површина.

## Отворање, кревање напред и затворање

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

| Повик | Што прави |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | го додава најгоре, му дава број и му ја дава тастатурата |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | го крева напред и ѝ ја враќа тастатурата на контролата што ја имала |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | го поставува, задржан на работната површина и над најмалата големина |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | ја пополнува работната површина, или се враќа назад |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: стрелките поместуваат, Shift+стрелките ја менуваат големината, Enter задржува, Esc враќа |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Прозорец > Поплочи*, *Каскада*, *Затвори ги сите* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | затвора како што побарал корисникот: прво прашува ако прозорецот мора |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | затвора веднаш, без прашања |

`Desktop.open_windows` е реактивна торка (tuple) од прозорците, заменета кога некој ќе се отвори или затвори; врзете
се за неа за да ги прикажете сите. *Прозорец > Листа* (Alt+0) е командата `WindowManager`, која ја извршува
работната површина; таа го наведува секој прозорец според
[`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), која прозорецот може да ја препокрие.

Сопствените тастери на работната површина: Ctrl+F5 големина/поместување, Alt+Z зголемување, F9/Shift+F9
следен/претходен, Ctrl+F4 затворање, Alt+0 листата.

## Прашување пред затворање

Прозорец што има нешто да изгуби го кажува тоа во
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), која е синхрона, и прашува во
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), која може да прикаже дијалог.
Иконата за затворање, Ctrl+F4, *Затвори ги сите* и излегувањето од програмата сите минуваат низ нив.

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

## Лентата со менија во јазикот за означување

Менијата се пишуваат како дрво. `SubMenu` отвора прозорче, `MenuItem` бара команда, `MenuLine` е разделник.
Краткиот облик ја држи секоја ставка во еден ред:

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

- Ставка чија команда моментално ништо не може да ја изврши е засивена; ставка без `command` е секогаш засивена.
- `key` се прикажува само додека ниедна табела на тастери не ја врзува командата; врзаниот тастер се чита од
  врзувањето.
- `tooltip` се прикажува над отвореното мени; `help_topic` е она што F1 го прикажува додека ставката е истакната.
- ✓ покрај ставката е `checks()` на командата (ред `checked:` во блок `commands:`); `ticked: True` ја штиклира без
  оглед на тоа.
- Дајте му `id` на секое подмени: така Python го наоѓа (`main_menu.window`).

## Сопственото мени на прозорецот

`SubMenu` што е дете на прозорец се приклучува на лентата додека тој прозорец е активен, поставено според
`after`/`before` (англиски наслов од лентата). `local_menu` го прави истото мени негово мени на десен клик и на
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

Лентата ги прикажува таквите менија кога нејзиниот
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) е прозорецот; Navigator го врзува
за активниот прозорец на работната површина.

## Менија од Python

`MenuBar` и `SubMenu` ги делат методите на
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Сидро (`before=`, `after=`,
`remove_entry`) е ставка, нејзиниот англиски наслов без тилди, или команда.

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

## Скокачки менија

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) прикажува едно `SubMenu` каде било
и ја одговара избраната `MenuItem`, или `None`. Како и дијалогот, се стартува со `spawn` и таму се чека со await.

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

## Контекстни менија

Десен клик, тастерот Menu или Shift+F10 го отвора контекстното мени на виџетот. Прозорецот добива едно од
`local_menu`. Секој друг виџет го вмешува миксинот (mixin)
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) и држи дете
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), кое никогаш не се
приклучува на лентата:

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

Избраната команда се извршува од домаќинот, а не од она што ја имало тастатурата. Препокријте ја
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) за да
изградите мени што зависи од она што е под покажувачот.

## Палетата на команди

Alt+Shift+P ја отвора палетата на команди на Navigator: секоја `MenuItem` со команда, овозможена или засивена, од
местото каде што била тастатурата, плус секоја команда со наслов што ја врзува некоја табела на тастери таму. На нова
команда не ѝ треба ништо дополнително за да се појави: доволна е ставка во менито или кратенка на тастатурата со
`title`.
