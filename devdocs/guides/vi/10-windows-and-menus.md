<!-- source: 805c5d2b0d41 -->
# Cửa sổ và menu

Các cửa sổ nằm trên một [`Desktop`](../../reference/navml/widgets/desktop/desktop.md#desktop), chồng lên nhau, mỗi cửa
sổ là một [`Window`](../../reference/navml/widgets/window/window.md#window) mà người dùng có thể kéo, đổi kích thước,
phóng to và đóng. Menu là những cây widget mục menu vô hình, được một
[`MenuBar`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar) hoặc một
[`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) hiển thị.

## Cửa sổ trong đánh dấu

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

- **Hình chữ nhật là trạng thái.** Kéo, đổi kích thước và phóng to đều gán `x`, `y`, `width` và `height`, vì vậy hãy
  cho chúng giá trị ban đầu bằng `=`, không bao giờ bằng ràng buộc.
- `first_focus` chỉ định điều khiển nhận bàn phím mỗi khi cửa sổ trở thành hoạt động.
- `zoomable`, `resizable`, `closable` và `tileable` (mặc định đều bật) tắt từng phần của khung cửa sổ.
- `zoomed = True` mở cửa sổ phủ kín màn hình nền.

## Mở, đưa lên trên và đóng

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

| Lời gọi | Làm gì |
|---|---|
| [`Desktop.open(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopopen) | thêm lên trên cùng, đánh số, trao bàn phím cho nó |
| [`Desktop.activate(window)`](../../reference/navml/widgets/desktop/desktop.md#desktopactivate) | đưa nó lên trên và trả bàn phím lại cho điều khiển đã giữ bàn phím trước đó |
| [`Window.move_to(x, y)`](../../reference/navml/widgets/window/window.md#windowmove_to), [`resize_to(w, h)`](../../reference/navml/widgets/window/window.md#windowresize_to), [`locate(x, y, w, h)`](../../reference/navml/widgets/window/window.md#windowlocate) | đặt vị trí, luôn giữ trên màn hình nền và không nhỏ hơn kích thước tối thiểu |
| [`Window.toggle_zoom()`](../../reference/navml/widgets/window/window.md#windowtoggle_zoom) | phủ kín màn hình nền, hoặc trở lại |
| [`Window.begin_move()`](../../reference/navml/widgets/window/window.md#windowbegin_move) | Ctrl+F5: phím mũi tên di chuyển, Shift+mũi tên đổi kích thước, Enter giữ lại, Esc hoàn tác |
| [`Desktop.tile()`](../../reference/navml/widgets/desktop/desktop.md#desktoptile), [`cascade()`](../../reference/navml/widgets/desktop/desktop.md#desktopcascade), [`close_all()`](../../reference/navml/widgets/desktop/desktop.md#desktopclose_all) | Cửa sổ > Lát gạch, Xếp chồng, Đóng tất cả |
| [`Window.request_close()`](../../reference/navml/widgets/window/window.md#windowrequest_close) | đóng như người dùng yêu cầu: hỏi trước nếu cửa sổ cần hỏi |
| [`Window.close()`](../../reference/navml/widgets/window/window.md#windowclose) | đóng ngay, không hỏi gì |

`Desktop.open_windows` là một tuple phản ứng (reactive) chứa các cửa sổ, được thay thế mỗi khi có cửa sổ mở hoặc đóng;
hãy ràng buộc vào nó để hiển thị tất cả. Cửa sổ > Danh sách (Alt+0) là lệnh `WindowManager`, do màn hình nền chạy;
nó liệt kê mỗi cửa sổ theo [`list_name()`](../../reference/navml/widgets/window/window.md#windowlist_name), phương thức
mà cửa sổ có thể ghi đè.

Các phím riêng của màn hình nền: Ctrl+F5 đổi kích thước/di chuyển, Alt+Z phóng to, F9/Shift+F9 cửa sổ kế tiếp/trước
đó, Ctrl+F4 đóng, Alt+0 danh sách.

## Hỏi trước khi đóng

Cửa sổ có thứ có thể bị mất thì báo điều đó trong
[`must_ask()`](../../reference/navml/widgets/window/window.md#windowmust_ask), một phương thức đồng bộ, và hỏi trong
[`ask_to_close()`](../../reference/navml/widgets/window/window.md#windowask_to_close), nơi có thể hiển thị một hộp
thoại. Biểu tượng đóng, Ctrl+F4, Đóng tất cả và việc thoát chương trình đều đi qua chúng.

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

## Thanh menu trong đánh dấu

Menu được viết dưới dạng cây. `SubMenu` mở một hộp, `MenuItem` yêu cầu một lệnh, `MenuLine` là đường phân cách. Dạng
viết trên một dòng giữ mỗi mục trên một dòng:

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

- Mục có lệnh mà hiện không gì chạy được sẽ bị làm mờ; mục không có `command` luôn bị làm mờ.
- `key` chỉ hiển thị khi không bảng phím nào gán lệnh đó; phím đã gán được đọc từ phím tắt.
- `tooltip` hiển thị phía trên menu đang mở; `help_topic` là thứ F1 hiển thị khi mục được tô sáng.
- Dấu ✓ cạnh một mục là `checks()` của lệnh (một dòng `checked:` trong khối `commands:`); `ticked: True` đánh dấu nó
  bất kể thế nào.
- Hãy cho mỗi menu con một `id`: đó là cách Python tìm thấy nó (`main_menu.window`).

## Menu riêng của cửa sổ

Một `SubMenu` là con của cửa sổ sẽ gia nhập thanh menu khi cửa sổ đó hoạt động, được đặt vị trí bằng `after`/`before`
(một nhãn tiếng Anh trên thanh). `local_menu` biến chính menu đó thành menu nhấp chuột phải và Shift+F10 của cửa sổ:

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

Thanh menu hiển thị những menu như vậy khi
[`context`](../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubarcontext) của nó là cửa sổ đó; Navigator
ràng buộc nó vào cửa sổ hoạt động của màn hình nền.

## Menu từ Python

`MenuBar` và `SubMenu` dùng chung các phương thức của
[`MenuContainer`](../../reference/navml/widgets/menu/sub_menu/sub_menu.md#menucontainer). Một điểm neo (`before=`,
`after=`, `remove_entry`) là một mục, nhãn tiếng Anh của nó không có dấu ngã, hoặc một lệnh.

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

## Menu bật lên

Một [`PopupMenu`](../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu) hiển thị một `SubMenu` ở bất
kỳ đâu và trả lời bằng `MenuItem` được chọn, hoặc `None`. Giống hộp thoại, nó được khởi động bằng `spawn` và được await
ở đó.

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

## Menu ngữ cảnh

Nhấp chuột phải, phím Menu hoặc Shift+F10 mở menu ngữ cảnh của một widget. Cửa sổ có menu này từ `local_menu`. Mọi
widget khác trộn vào (mix in)
[`ContextMenuHost`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost) và giữ một con
[`ContextMenu`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu), thứ không bao giờ gia
nhập thanh menu:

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

Lệnh được chọn chạy từ host, chứ không từ thứ đang giữ bàn phím. Ghi đè
[`context_menu()`](../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhostcontext_menu) để
dựng một menu tùy thuộc vào thứ nằm dưới con trỏ chuột.

## Bảng lệnh

Alt+Shift+P mở bảng lệnh (command palette) của Navigator: mọi `MenuItem` có lệnh, dù đang bật hay bị làm mờ, tính từ
nơi bàn phím đang ở, cộng với mọi lệnh có tiêu đề mà một bảng phím gán ở đó. Một lệnh mới không cần thêm gì để xuất
hiện: một mục menu hoặc một phím tắt với `title` là đủ.
