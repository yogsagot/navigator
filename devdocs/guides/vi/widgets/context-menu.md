<!-- source: cb0792a55b81 -->
# ContextMenu

Menu riêng của một widget, mở ra tại nơi người dùng trỏ vào nó: một cú nhấp chuột phải, phím Menu hoặc Shift+F10.
Một điểm khác với bản gốc: DOS Navigator và Turbo Vision không có nó. Gồm hai phần: `ContextMenu`, một
[SubMenu](menu-bar.md#submenu-menuitem-và-menuline) được khai báo là con của widget mà nó thuộc về, không bao giờ
tham gia thanh menu; và `ContextMenuHost`, mixin mở nó trong một [PopupMenu](popup-menu.md) và chạy lệnh được chọn từ
widget chủ.

![Một danh sách trong cửa sổ với menu ngữ cảnh đang mở trên một hàng](../../en/widgets/shots/context-menu.svg)

## Trong markup

Một [Window](window.md) không cần mixin: `local_menu` của nó là menu nó mở. Hãy chỉ định ở đó một widget con
`ContextMenu`, hoặc một `SubMenu` mà thanh menu cũng hiển thị, để cả hai là một danh sách:

```nml
from navml.commands import CloseWindow, NextWindow, ZoomWindow
from navml.widgets.menu.context_menu import ContextMenu
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.window import Window

#: A window whose right click offers its own commands.
NotesWindow(Window):
    title: "Notes"
    local_menu: notes_menu

    ContextMenu:
        id: notes_menu
        MenuItem: text='~Z~oom', command=ZoomWindow
        MenuItem: text='~N~ext', command=NextWindow
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
```

Một [InputLine](input-line.md) có sẵn *Cắt*, *Sao chép*, *Dán*, *Xóa* và *Chọn tất cả* của riêng nó.

## Trong Python

Mọi widget khác trộn thêm `ContextMenuHost` và giữ một widget con `ContextMenu`:

<!-- shot: 46x12 -->
```python
from navml.widgets import ContextMenu, ContextMenuHost, ListViewer, Window
from navml.widgets.dialog.commands import ClipboardCopy, SelectAll


class FileList(ContextMenuHost, ListViewer):
    def __init__(self, **kwargs) -> None:
        super().__init__(**kwargs)
        menu = ContextMenu(parent=self)
        menu.add_item("~C~opy", ClipboardCopy, "Ctrl-Ins")
        menu.add_line()
        menu.add_item("Select ~a~ll", SelectAll)

    def prepare_context(self, x: int, y: int) -> None:
        index = self.index_at(x, y)          # move to the row clicked first
        if index is not None:
            self.cursor = index


def example() -> Window:
    window = Window(title="Files", x=2, y=1, width=36, height=10)
    files = FileList(parent=window, framed=False)
    files.pin_edges(left=1, right=1, top=1, bottom=1)
    files.items = ["notes.txt", "report.pdf", "photo.jpg", "backup.tar"]
    window.first_focus = files
    return window
```

Lệnh được chọn chạy từ widget chủ, không phải từ widget nào đang giữ bàn phím, nên các trình xử lý `on_*` và
`commands:` của widget chủ đáp lại nó.

## Các hook

Widget chủ có thể ghi đè những phương thức này; mỗi cái đều có mặc định.

| Phương thức | Mặc định | Ý nghĩa |
|---|---|---|
| `context_menu()` | widget con `ContextMenu` hiển thị đầu tiên | Menu cần hiện lúc này, hoặc None nếu không có. Ghi đè để dựng một menu tùy thuộc vào thứ dưới con trỏ chuột. |
| `prepare_context(x, y)` | không làm gì | Chuyển con trỏ của chính widget chủ đến chỗ nhấp, trước khi hộp mở. |
| `context_point()` | dưới dấu nháy nhập, ngược lại `(1, 1)` | Nơi bàn phím mở hộp. |
| `context_focus` | `True` | Mở menu có trao bàn phím cho widget chủ hay không. |

Một widget chủ dùng nút chuột phải cho việc khác thì trả về None từ `context_menu()` cho một cú nhấp.

Mã khác thêm mục vào mọi widget chủ của một lớp bằng `contribute(HostClass, add)`, trong đó `add(host, menu)` thêm
chúng; chúng được gỡ ra khi hộp đóng, và `withdraw()` rút lại phần đóng góp.

## Phím

| Phím | Tác dụng |
|---|---|
| Nhấp chuột phải | Chuẩn bị tại vị trí con trỏ chuột, rồi mở menu ở đó |
| Menu, Shift+F10 | Lệnh `ShowContextMenu`: mở menu tại `context_point()` |

Trong hộp, các phím là của một [PopupMenu](popup-menu.md), và nút chuột phải cũng chọn được.

## Xem thêm

- [`ContextMenu` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenu),
  [`ContextMenuHost`](../../../reference/navml/widgets/menu/context_menu/context_menu.md#contextmenuhost)
- [PopupMenu](popup-menu.md), [MenuBox](menu-box.md), [Window](window.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
