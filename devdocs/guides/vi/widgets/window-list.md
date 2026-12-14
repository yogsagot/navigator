<!-- source: 4d80a046ef86 -->
# WindowList

Một danh sách mà các hàng là cửa sổ: `TWindowList` của DOS Navigator, danh sách bên trong
[Trình quản lý cửa sổ](window-manager-dialog.md). Mỗi hàng là số của cửa sổ và `list_name()` của nó; con trỏ nằm trên
cửa sổ cần thao tác, nên không phải giữ một danh sách song song cho khớp.

![Một danh sách ba cửa sổ trong một hộp thoại, mỗi cửa sổ có số của nó](../../en/widgets/shots/window-list.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList

#: Pick one of the open windows.
PickWindowDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Go to window"

    WindowList:
        id: windows
        x: 2
        y: 2
        height: 5
        anchors:
            right: 2
        on_chosen: root.close(event.node)
```

Danh sách được điền từ Python: `dialog.windows.show(desktop.windows())`.

## Trong Python

<!-- shot: 46x14 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.window_list import WindowList


def example() -> Dialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    dialog = Dialog(title="Go to window", modal_width=40, modal_height=12)
    windows = WindowList(parent=dialog, x=2, y=2, width=36, height=5)
    windows.show(list(reversed(desktop.windows())))   # top first
    return dialog
```

`show(windows)` liệt kê chúng, hỏi mỗi cửa sổ mới `list_name()` của nó một lần; cửa sổ có tên rỗng bị bỏ qua.
`selected` là cửa sổ dưới con trỏ.

## Thuộc tính

`WindowList` là một [ListViewer](list-viewer.md); `items` của nó là các cửa sổ.

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `[]` | Các cửa sổ được liệt kê; đặt qua `show()`. |
| `cursor` | `0` | Hàng mà con trỏ đang ở. |
| `selected` | | Cửa sổ dưới con trỏ, hoặc None. |

## Sự kiện và phím

| Phím | Tác dụng |
|---|---|
| Up, Down, PgUp, PgDn, Home, End | Di chuyển con trỏ |
| Enter, nhấp đúp | Phát ra `ChosenEvent`, với `node` là cửa sổ |
| 1 .. 9 | Chọn ngay cửa sổ có số đó |

## Xem thêm

- [`WindowList` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/window_list/window_list.md#windowlist)
- [WindowManagerDialog](window-manager-dialog.md), [ListViewer](list-viewer.md), [Window](window.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
