<!-- source: 805c5d2b0d41 -->
# 窗口和菜单

窗口位于 [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) 上，可以相互重叠，每个都是一个 [`Window`](../../reference/navml/widgets/window/window.md#window)，用户可以拖动、调整大小、缩放和关闭它。菜单是由不可见的菜单项控件组成的树，由 [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) 或 [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) 显示出来。

## 用标记编写窗口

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

- **矩形是状态。** 拖动、调整大小和缩放都会给 `x`、`y`、`width` 和 `height` 赋值，所以要用 `=` 给它们起始值，绝不使用绑定。
- `first_focus` 指定窗口每次成为活动窗口时获得键盘的控件。
- `zoomable`、`resizable`、`closable` 和 `tileable`（默认全部打开）用于关闭窗口边框上的相应部分。
- `zoomed = True` 使窗口打开时铺满桌面。

## 打开、前置和关闭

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

| 调用 | 作用 |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | 放到最上面，给它编号，把键盘交给它 |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | 把它前置，并把键盘还给之前拥有键盘的控件 |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to)、[`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to)、[`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | 放置它，保持在桌面内且不小于最小尺寸 |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | 铺满桌面，或还原 |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5：方向键移动，Shift+方向键调整大小，Enter 保留，Esc 撤消 |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile)、[`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade)、[`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *窗口 > 平铺*、*层叠*、*全部关闭* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | 按用户的要求关闭：窗口需要询问时先询问 |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | 立即关闭，不询问 |

`Desktop.open_windows` 是窗口组成的响应式元组，每当有窗口打开或关闭时被替换；绑定到它即可显示所有窗口。*窗口 > 列表*（Alt+0）是 `WindowManager` 命令，由桌面运行；它用 [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) 列出每个窗口，窗口可以重写该方法。

桌面自己的按键：Ctrl+F5 调整大小/移动，Alt+Z 缩放，F9/Shift+F9 下一个/上一个，Ctrl+F4 关闭，Alt+0 窗口列表。

## 关闭前询问

有内容可能丢失的窗口在 [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) 中说明这一点，该方法是同步的；并在 [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) 中询问，该方法可以显示对话框。关闭图标、Ctrl+F4、*全部关闭* 和退出程序都会经过它们。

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

## 用标记编写菜单栏

菜单写成一棵树。`SubMenu` 打开一个框，`MenuItem` 请求一个命令，`MenuLine` 是分隔线。内联形式让每一项占一行：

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

- 当前没有任何对象能运行其命令的菜单项显示为灰色；没有 `command` 的菜单项始终是灰色。
- `key` 只在没有按键表绑定该命令时显示；已绑定的按键从绑定中读取。
- `tooltip` 显示在打开的菜单上方；`help_topic` 是该项高亮时 F1 显示的内容。
- 菜单项旁的 ✓ 来自命令的 `checks()`（`commands:` 块中的 `checked:` 行）；`ticked: True` 则无论如何都打勾。
- 给每个子菜单一个 `id`：Python 靠它找到子菜单（`main_menu.window`）。

## 窗口自己的菜单

作为窗口子项的 `SubMenu` 在该窗口活动时加入菜单栏，位置由 `after`/`before`（菜单栏上的英文标题）决定。`local_menu` 让同一个菜单成为该窗口的右键菜单和 Shift+F10 菜单：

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

当菜单栏的 [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) 是该窗口时，菜单栏显示这类菜单；Navigator 把它绑定到桌面的活动窗口。

## 从 Python 操作菜单

`MenuBar` 和 `SubMenu` 共享 [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) 的方法。锚点（`before=`、`after=`、`remove_entry`）可以是一个菜单项、去掉波浪号的英文标题，或一个命令。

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

## 弹出菜单

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) 在任意位置显示一个 `SubMenu`，返回所选的 `MenuItem`，或 `None`。与对话框一样，它用 `spawn` 启动，并在那里被 await。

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

## 上下文菜单

右键单击、Menu 键或 Shift+F10 打开控件的上下文菜单。窗口从 `local_menu` 获得上下文菜单。其他控件则混入 [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)，并持有一个 [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) 子控件，它从不加入菜单栏：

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

所选命令从宿主控件运行，而不是从当时拥有键盘的控件运行。重写 [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) 可以构建随指针下的内容而变化的菜单。

## 命令面板

Alt+Shift+P 打开 Navigator 的命令面板：其中有从键盘所在位置可达的每个带命令的 `MenuItem`（无论可用还是灰色），以及在那里由按键表绑定的每个带标题的命令。新命令无需额外工作就会出现在其中：一个菜单项，或一个带 `title` 的按键绑定就足够了。
