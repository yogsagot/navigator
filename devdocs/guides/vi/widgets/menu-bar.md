<!-- source: ca34f140d756 -->
# MenuBar

Hàng menu dọc theo đỉnh màn hình: `TMenuBar` của Turbo Vision. F10 hoặc Alt+chữ cái kéo xuống một menu. Các menu của
nó là các [SubMenu](#submenu-menuitem-và-menuline); mỗi menu chứa các mục, các đường phân cách và các menu con khác.

![Một thanh menu với menu File được kéo xuống](../../en/widgets/shots/menu-bar.svg)

## Trong markup

Menu được viết dưới dạng cây. Dạng viết trên một dòng giữ mỗi mục trên một dòng:

```nml
from navml.commands import CascadeWindows, CloseWindow, NextWindow, TileWindows, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The application's menu.
MainMenu(MenuBar):
    SubMenu: text='~F~ile'
        id: file
        MenuItem: text='~O~pen...', key='F3'
        MenuItem: text='~S~ave', key='F2'
        MenuLine:
        MenuItem: text='E~x~it', key='Alt-X'
    SubMenu: text='~W~indow'
        id: window
        tooltip: "Arrange and switch windows"
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~T~ile', command=TileWindows
        MenuItem: text='C~a~scade', command=CascadeWindows
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Hãy đặt cho mỗi menu con một `id`: đó là cách Python tìm thấy nó (`main_menu.window`). Các mục của File chưa chỉ định
lệnh nào, nên chúng hiển thị mờ: hãy cho mỗi mục `command=` của một lệnh mà ứng dụng của bạn xử lý, như ví dụ Python
dưới đây làm.

## Trong Python

`MenuBar` và `SubMenu` có chung các phương thức để dựng và thay đổi menu. Một điểm neo (`before=`, `after=`) là một
mục, chú thích tiếng Anh của nó không có dấu ngã, hoặc một lệnh.

<!-- shot: 60x10 -->
```python
from navkit.commands import Command
from navml.commands import NextWindow, ZoomWindow
from navml.widgets.menu.menu_bar import MenuBar


class Open(Command):
    title = "Open"


class Save(Command):
    title = "Save"


class SaveAs(Command):
    title = "Save as"


class Exit(Command):
    title = "Exit"


def example() -> MenuBar:
    bar = MenuBar(width=60, height=1)
    file = bar.add_submenu("~F~ile")
    file.add_item("~O~pen...", Open, key="F3")
    file.add_item("~S~ave", Save, key="F2")
    file.add_line()
    file.add_item("E~x~it", Exit, key="Alt-X")
    file.add_item("Save ~a~s...", SaveAs, after="Save")
    window = bar.add_submenu("~W~indow")
    window.add_item("~Z~oom", ZoomWindow)
    window.add_item("~N~ext", NextWindow)
    return bar
```

Một mục được bật khi có thứ gì đó trong ứng dụng có thể chạy lệnh của nó: một khối `commands:`, hoặc một trình xử lý
`on_<command>` trên widget đang có tiêu điểm hoặc một trong các widget cha của nó.

Các mục có thể được thay đổi khi ứng dụng đang chạy:

```python
from navml.widgets.menu.menu_bar import MenuBar

bar = MenuBar()
file = bar.add_submenu("~F~ile")
file.add_item("~O~pen", key="F3")
file.add_item("~Q~uit")
file.entry("Open").disabled = True    # greyed whatever its command says
file.entry("Quit").hidden = True      # left out of the box
file.remove_entry("Open")
```

## SubMenu, MenuItem và MenuLine

| Widget | Ý nghĩa | Các dòng của nó |
|---|---|---|
| `SubMenu` | Một hộp menu, trên thanh hoặc bên trong một menu khác | `text`, `id`, `tooltip`, `help_topic`; `after`/`before` khi một cửa sổ thêm nó vào thanh |
| `MenuItem` | Một mục yêu cầu một lệnh | `text`, `command`, `key`, `tooltip`, `help_topic`, `ticked` |
| `MenuLine` | Một đường phân cách | không có |

- Một mục mà lệnh của nó lúc này không gì chạy được sẽ hiển thị mờ; một mục không có `command` luôn mờ trên thanh
  menu (một [PopupMenu](popup-menu.md) thì trả về nó thay vào đó).
- `key` chỉ được hiển thị khi không bảng phím nào gán phím cho lệnh; một phím đã gán được đọc từ phím tắt.
- Dấu ✓ cạnh một mục là `checks()` của lệnh; `ticked: True` đánh dấu nó bất kể thế nào.

## Phím

| Phím | Tác dụng |
|---|---|
| F10 | Kéo xuống menu đầu tiên |
| Alt+chữ cái | Kéo xuống menu có chú thích đánh dấu chữ cái đó |
| Left, Right | Menu bên cạnh |
| Up, Down, Home, End | Di chuyển trong menu đang mở |
| Enter, chữ cái | Chạy mục đang được tô sáng, hoặc mục được đánh dấu |
| Esc | Đóng menu |

## Xem thêm

- [`MenuBar` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/menu/menu_bar/menu_bar.md#menubar)
- [MenuBox](menu-box.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
