<!-- source: 52603f794f43 -->
# WindowManagerDialog

*Cửa sổ > Danh sách* (Alt+0): *Trình quản lý cửa sổ* (Windows Manager) của DOS Navigator. Nó liệt kê các cửa sổ của
một [Desktop](desktop.md), cửa sổ trên cùng trước, trong một [WindowList](window-list.md); OK trả về cửa sổ dưới con
trỏ, Close đóng cửa sổ đó và hộp thoại vẫn mở khi còn cửa sổ nào.

![Trình quản lý cửa sổ liệt kê ba cửa sổ](../../en/widgets/shots/window-manager-dialog.svg)

Desktop tự mở nó cho lệnh `WindowManager` (Alt+0, Win+0) và đưa cửa sổ được chọn lên trước, nên một ứng dụng thường
không cần gì hơn ngoài phím.

## Trong markup

Một tài liệu kế thừa từ nó để thay đổi nội dung hiển thị hoặc trang trợ giúp mà nút Help yêu cầu; trong nửa viết tay,
danh sách là `windows` còn các nút là `pick`, `shut`, `abandon` và `helper`:

```nml
from navml.widgets.window_manager import WindowManagerDialog

#: The Windows Manager, pointing F1 at the application's own page.
AppWindowManager(WindowManagerDialog):
    title: "Windows"
    help_topic: "windows.md"
```

## Trong Python

<!-- shot: 74x17 -->
```python
from navml.widgets import Desktop, Window
from navml.widgets.window_manager import WindowManagerDialog


def example() -> WindowManagerDialog:
    desktop = Desktop(width=80, height=23)
    for title in ("Notes", "Log", "Bookmarks"):
        desktop.open(Window(title=title, width=30, height=8))
    return WindowManagerDialog(desktop)
```

Hãy chạy nó như mọi hộp thoại, từ một tác vụ (task) mà trình xử lý khởi động, không bao giờ await bên trong trình xử
lý:

```python
from navml.widgets.window_manager import WindowManagerDialog


async def pick_window(app, desktop) -> None:
    chosen = await WindowManagerDialog(desktop).execute(app)
    if chosen is not None:
        desktop.activate(chosen)
```

## Thuộc tính

| Tên | Ý nghĩa |
|---|---|
| `desktop` | Desktop có các cửa sổ được liệt kê; đối số của hàm khởi tạo. |
| `windows` | [WindowList](window-list.md). |
| `refresh()` | Liệt kê lại các cửa sổ đang hiển thị của desktop, cửa sổ trên cùng trước. |
| `accept()` | Cửa sổ dưới con trỏ: câu trả lời của hộp thoại. |
| `close_selected()` | Đóng cửa sổ dưới con trỏ, hỏi trước nếu cần. |

Đây là một [Dialog](dialog.md) 70 x 14, mọi hình chữ nhật đều như bản gốc. Close bị mờ khi cửa sổ dưới con trỏ không
`closable`, và hộp thoại đóng lại khi cửa sổ cuối cùng đóng.

## Phím

| Phím | Tác dụng |
|---|---|
| Enter, Alt+K | Trả về cửa sổ dưới con trỏ |
| Alt+L | Đóng cửa sổ đó |
| 1 .. 9 | Trả về cửa sổ có số đó |
| Esc | Hủy |
| Alt+H | Trợ giúp: lệnh `Help` của ứng dụng |

## Xem thêm

- [`WindowManagerDialog` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/window_manager/window_manager.md#windowmanagerdialog)
- [WindowList](window-list.md), [Window](window.md), [Desktop](desktop.md), [Dialog](dialog.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
