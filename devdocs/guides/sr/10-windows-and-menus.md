<!-- source: 805c5d2b0d41 -->
# Прозори и менији

Прозори живе на радној површи, [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), преклапајући се,
а сваки је [`Window`](../../reference/navml/widgets/window/window.md#window) који корисник може да превлачи, мења му
величину, увећава га и затвара. Менији су стабла невидљивих виџета ставки које приказује
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) или
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu).

## Прозор у означавању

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

- **Правоугаоник је стање.** Превлачење, промена величине и увећање додељују `x`, `y`, `width` и `height`, па им
  почетне вредности дајте са `=`, никада везивањем.
- `first_focus` именује контролу којој иде тастатура кад год прозор постане активан.
- `zoomable`, `resizable`, `closable` и `tileable` (подразумевано сви укључени) искључују делове оквира прозора.
- `zoomed = True` отвара прозор тако да испуњава радну површ.

## Отварање, подизање и затварање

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

| Позив | Шта ради |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | додаје прозор на врх, нумерише га, даје му тастатуру |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | подиже прозор и враћа му контролу која је имала тастатуру |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | поставља прозор, задржан на радној површи и изнад најмање величине |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | испуњава радну површ или се враћа назад |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: стрелице померају, Shift+стрелице мењају величину, Enter задржава, Esc поништава |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *Прозор > Поплочај*, *Каскадно*, *Затвори све* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | затвара као што је корисник затражио: прво пита ако прозор то мора |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | затвара одмах, без питања |

`Desktop.open_windows` је реактивна торка прозора, која се замењује када се неки отвори или затвори; вежите се за њу
да бисте приказали све прозоре. *Прозор > Списак* (Alt+0) је наредба `WindowManager`, коју извршава радна површ; она
сваки прозор наводи према [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), што прозор
може да редефинише.

Сопствени тастери радне површи: Ctrl+F5 величина/померање, Alt+Z увећање, F9/Shift+F9 следећи/претходни, Ctrl+F4
затварање, Alt+0 списак.

## Питање пре затварања

Прозор који има шта да изгуби то каже у
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), која је синхрона, а пита у
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), која може да прикаже дијалог.
Иконица за затварање, Ctrl+F4, *Затвори све* и излазак из програма пролазе кроз њих.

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

## Трака менија у означавању

Менији се пишу као стабло. `SubMenu` отвара оквир, `MenuItem` тражи наредбу, `MenuLine` је раздвајач. Уградни
облик држи сваку ставку у једном реду:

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

- Ставка чију наредбу тренутно ништа не може да изврши је засивљена; ставка без `command` је увек засивљена.
- `key` се приказује само док ниједна табела тастера не везује наредбу; везани тастер се чита из везивања.
- `tooltip` се приказује изнад отвореног менија; `help_topic` је оно што F1 приказује док је ставка истакнута.
- ✓ поред ставке је `checks()` наредбе (ред `checked:` у блоку `commands:`); `ticked: True` је означава без обзира
  на то.
- Сваком подменију дајте `id`: по њему га Python налази (`main_menu.window`).

## Сопствени мени прозора

`SubMenu` као дете прозора прикључује се траци док је тај прозор активан, на месту које одређују `after`/`before`
(енглески натпис са траке). `local_menu` чини исти мени менијем десног клика и Shift+F10:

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

Трака приказује такве меније када је њен
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) тај прозор; Navigator га везује за
активни прозор радне површи.

## Менији из Python-а

`MenuBar` и `SubMenu` деле методе класе
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Сидро (`before=`, `after=`,
`remove_entry`) је ставка, њен енглески натпис без тилди или наредба.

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

## Искачући менији

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) приказује један `SubMenu` било где
и као одговор враћа изабрани `MenuItem` или `None`. Као и дијалог, покреће се са `spawn` и тамо се чека.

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

## Контекстни менији

Десни клик, тастер Menu или Shift+F10 отвара контекстни мени виџета. Прозор га добија из `local_menu`. Сваки други
виџет умешава [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) и
садржи дете [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), које се
никада не прикључује траци:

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

Изабрана наредба се извршава од домаћина, а не од онога што је имало тастатуру. Редефинишите
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) да
бисте изградили мени који зависи од онога што је под показивачем.

## Палета наредби

Alt+Shift+P отвара Navigator-ову палету наредби: сваки `MenuItem` са наредбом, омогућен или засивљен, са места где је
била тастатура, плус свака наредба са насловом коју тамо везује нека табела тастера. Новој наредби не треба ништа
додатно да би се појавила: довољна је ставка менија или пречица тастатуре са `title`.
