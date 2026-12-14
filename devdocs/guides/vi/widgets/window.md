<!-- source: 7ab097e11283 -->
# Window

Một cửa sổ có khung trên một [Desktop](desktop.md) mà người dùng có thể kéo, đổi kích thước, phóng to và đóng:
`TWindow` của Turbo Vision. Các cửa sổ chồng lên nhau; cửa sổ trên cùng đang hoạt động và giữ bàn phím.

![Một cửa sổ có tiêu đề "Bookmarks" chứa một danh sách](../../en/widgets/shots/window.svg)

## Trong markup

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
    height = 12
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

Hình chữ nhật là trạng thái: kéo, đổi kích thước và phóng to đều gán `x`, `y`, `width` và `height`, nên hãy cho chúng
giá trị ban đầu bằng `=`, không bao giờ bằng một ràng buộc.

## Trong Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Window:
    window = Window(title="Bookmarks", x=5, y=1, width=40, height=10, min_width=24)
    places = ListViewer(parent=window, framed=False)
    places.pin_edges(left=1, right=1, top=1, bottom=1)   # markup's `anchors: fill: 1`
    places.items = ["/home/user", "/etc", "/var/log", "/srv/backup", "/tmp"]
    window.first_focus = places
    return window
```

Một cửa sổ được hiển thị bằng cách mở nó trên một desktop, desktop đánh số nó, đặt nó lên trên cùng và trao bàn phím
cho nó:

```python
from navml.widgets import Desktop, Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
notes.move_to(4, 2)       # kept on the desktop
notes.resize_to(36, 12)   # kept above min_width and min_height
notes.toggle_zoom()       # fill the desktop, or go back
notes.close()             # off the desktop; the next one is activated
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `title` | `""` | Hiển thị ở giữa cạnh trên. |
| `number` | `0` | Vị trí của nó trong Win+1 .. Win+9 và dải cửa sổ; desktop cấp số này. |
| `closable` | `True` | Biểu tượng `[■]` có được vẽ và đóng cửa sổ hay không. |
| `zoomable` | `True` | Biểu tượng `[↑]` có được vẽ hay không và nhấp đúp vào tiêu đề có phóng to hay không. |
| `resizable` | `True` | Góc dưới bên phải có phải là tay nắm đổi kích thước hay không. |
| `tileable` | `True` | *Cửa sổ > Lát gạch* và *Xếp chồng* có sắp xếp nó hay không. |
| `min_width`, `min_height` | `16`, `6` | Kích thước nhỏ nhất mà việc đổi kích thước có thể đưa về. |
| `zoomed` | `False` | Đang lấp đầy toàn bộ desktop; bật/tắt bằng `toggle_zoom()`, không bao giờ ràng buộc. |
| `first_focus` | `None` | Điều khiển nhận bàn phím mỗi khi cửa sổ trở thành đang hoạt động. |
| `local_menu` | `None` | Menu mà nhấp chuột phải hoặc Shift+F10 mở trên nó; xem [ContextMenu](context-menu.md). |
| `help_topic` | `""` | Thứ F1 hiển thị khi cửa sổ đang hoạt động. |

Một cửa sổ có thứ có thể bị mất sẽ trả về `True` từ `must_ask()` và hỏi trong `ask_to_close()`; biểu tượng đóng,
Ctrl+F4, *Đóng tất cả* và việc thoát đều đi qua chúng.

## Phím

Các phím của desktop tác động lên cửa sổ đang hoạt động:

| Phím | Tác dụng |
|---|---|
| Ctrl+F5 | Đổi kích thước và di chuyển: mũi tên di chuyển, Shift+mũi tên đổi kích thước, Enter giữ lại, Esc hoàn tác |
| Alt+Z | Phóng to, hoặc trở lại |
| F9, Shift+F9 | Cửa sổ kế tiếp hoặc trước đó |
| Ctrl+F4 | Đóng |
| Alt+0 | Danh sách cửa sổ ([WindowManagerDialog](window-manager-dialog.md)) |
| Alt+Shift+F1 .. F9 | Cửa sổ có số đó |

Kéo trên tiêu đề sẽ di chuyển cửa sổ, kéo trên tay nắm sẽ đổi kích thước, nhấp vào `[■]` sẽ đóng nó.

## Xem thêm

- [`Window` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/window/window.md#window)
- [Desktop](desktop.md), [WindowStrip](window-strip.md), [WindowManagerDialog](window-manager-dialog.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
