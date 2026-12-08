<!-- source: 805c5d2b0d41 -->
# 視窗與選單

視窗位於 [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop) 上，彼此重疊，每一個都是使用者可以拖曳、調整大小、縮放和關閉的 [`Window`](../../reference/navml/widgets/window/window.md#window)。選單是由不可見的項目控制項組成的樹狀結構，由 [`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) 或 [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) 顯示出來。

## 用標記撰寫視窗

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

- **矩形是狀態。** 拖曳、調整大小和縮放都會對 `x`、`y`、`width` 和 `height` 賦值，所以要用 `=` 給它們起始值，絕不使用繫結。
- `first_focus` 指定每當視窗變成作用中時，鍵盤要移往的控制項。
- `zoomable`、`resizable`、`closable` 和 `tileable`（預設全部開啟）可以關閉視窗外框的各個部分。
- `zoomed = True` 會讓視窗一開啟就填滿桌面。

## 開啟、前置和關閉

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

| 呼叫 | 作用 |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | 加在最上層，為它編號，把鍵盤交給它 |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | 把它移到最上層，並把鍵盤還給原本擁有鍵盤的控制項 |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to)、[`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to)、[`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | 放置視窗，保持在桌面內且不小於最小尺寸 |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | 填滿桌面，或恢復原狀 |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5：方向鍵移動，Shift+方向鍵調整大小，Enter 保留，Esc 復原 |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile)、[`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade)、[`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | *視窗 > 並排*、*層疊*、*全部關閉* |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | 依使用者的要求關閉：視窗需要時會先詢問 |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | 立即關閉，不詢問 |

`Desktop.open_windows` 是由各視窗組成的反應式 tuple，每當有視窗開啟或關閉時就會被取代；繫結到它就能把所有視窗都顯示出來。*視窗 > 清單*（Alt+0）是 `WindowManager` 命令，由桌面執行；它以 [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name) 列出每個視窗，視窗可以覆寫這個方法。

桌面自己的按鍵：Ctrl+F5 調整大小/移動，Alt+Z 縮放，F9/Shift+F9 下一個/上一個，Ctrl+F4 關閉，Alt+0 清單。

## 關閉前先詢問

有東西可能遺失的視窗，在同步的 [`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask) 中表明這一點，並在可以顯示對話方塊的 [`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close) 中詢問。關閉圖示、Ctrl+F4、*全部關閉* 和結束程式都會經過它們。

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

## 用標記撰寫選單列

選單寫成樹狀結構。`SubMenu` 開啟一個方塊，`MenuItem` 請求一個命令，`MenuLine` 是分隔線。內嵌寫法讓每個項目都只佔一行：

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

- 命令目前沒有任何對象能執行的項目會變成灰色；沒有 `command` 的項目永遠是灰色。
- `key` 只在沒有任何按鍵表繫結該命令時才會顯示；已繫結的按鍵會從繫結中讀出。
- `tooltip` 顯示在開啟的選單上方；`help_topic` 是項目反白時 F1 所顯示的內容。
- 項目旁的 ✓ 來自命令的 `checks()`（`commands:` 區塊中的 `checked:` 一行）；`ticked: True` 則不論如何都會打勾。
- 為每個子選單指定 `id`：Python 就是靠它找到子選單（`main_menu.window`）。

## 視窗自己的選單

視窗的 `SubMenu` 子項會在該視窗作用中時加入選單列，位置由 `after`/`before`（選單列上的英文標題）決定。`local_menu` 讓同一個選單成為它的右鍵選單與 Shift+F10 選單：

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

當選單列的 [`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) 是該視窗時，選單列就會顯示這類選單；Navigator 把它繫結到桌面的作用中視窗。

## 從 Python 操作選單

`MenuBar` 和 `SubMenu` 共用 [`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer) 的方法。錨點（`before=`、`after=`、`remove_entry`）可以是一個項目、項目不含波浪號的英文標題，或一個命令。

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

## 快顯選單

[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) 可在任何位置顯示一個 `SubMenu`，並以所選的 `MenuItem` 作答，或是 `None`。它和對話方塊一樣，用 `spawn` 啟動，並在那裡 await。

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

## 右鍵選單

按滑鼠右鍵、Menu 鍵或 Shift+F10 會開啟控制項的右鍵選單。視窗從 `local_menu` 取得右鍵選單。其他任何控制項則混入 [`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)，並擁有一個 [`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu) 子項，它永遠不會加入選單列：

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

所選的命令從宿主執行，而不是從原本擁有鍵盤的控制項執行。覆寫 [`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu)，就能建立隨指標下方內容而變的選單。

## 命令面板

Alt+Shift+P 會開啟 Navigator 的命令面板：從鍵盤原本所在之處能找到的、每一個帶有命令的 `MenuItem`（無論可用或灰色），再加上那裡的按鍵表所繫結、有標題的每一個命令。新命令不需要額外做什麼就會出現：一個選單項目或一個帶有 `title` 的按鍵繫結就足夠了。
