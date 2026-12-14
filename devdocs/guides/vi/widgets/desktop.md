<!-- source: 1c0cf3dcafd1 -->
# Desktop

Lớp mà các cửa sổ nằm trên đó: `TDeskTop` của Turbo Vision, không có nền của nó. Nó giữ thứ tự các cửa sổ (cửa sổ
trên cùng có bàn phím), đánh số chúng từ 1 đến 9, và chạy các lệnh cửa sổ: phóng to, tiếp theo, đóng, lát gạch, xếp
chồng, danh sách. Desktop tự nó không vẽ gì, nên bất cứ thứ gì nằm sau nó đều hiện ra giữa các cửa sổ; ở đây đó là
hoa văn desktop của DOS Navigator.

![Hai cửa sổ chồng lên nhau trên một desktop, cửa sổ thứ hai ở trên cùng và đang hoạt động](../../en/widgets/shots/desktop.svg)

## Trong markup

Các cửa sổ được khai báo là con của desktop có mặt trên đó ngay từ đầu, được đánh số theo thứ tự; cửa sổ cuối cùng
ở trên cùng. Hình chữ nhật của chúng là trạng thái người dùng thay đổi, nên chúng được gán bằng `=`, không bao giờ được
ràng buộc.

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window

#: Two windows to start with.
Workspace(Desktop):
    Window:
        id: folders
        title: "Folders"
        x = 2
        y = 1
        width = 26
        height = 9

        ListViewer:
            items: ["bin", "docs", "src", "tests"]
            framed: False
            anchors:
                fill: 1

    Window:
        id: notes
        title: "Notes"
        x = 18
        y = 4
        width = 34
        height = 10

        ListViewer:
            items: ["Release on Friday", "Answer the mail", "Back up /srv"]
            framed: False
            anchors:
                fill: 1
```

Đặt desktop ở nơi các cửa sổ có thể đến, thường lấp đầy dải giữa thanh menu và thanh phím; kích thước của nó do bên
đặt nó ràng buộc, và mọi cửa sổ đều được kéo trở lại vào trong khi nó thu nhỏ.

## Trong Python

`open()` thêm một cửa sổ lên trên cùng, đánh số nó và trao cho nó bàn phím:

<!-- shot: 56x16 -->
```python
from navml.widgets.desktop import Desktop
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.window import Window


def example() -> Desktop:
    desktop = Desktop(width=56, height=16)
    for title, x, y, items in (("Folders", 2, 1, ["bin", "docs", "src", "tests"]),
                               ("Notes", 18, 4, ["Release on Friday", "Answer the mail", "Back up /srv"])):
        window = Window(title=title, x=x, y=y, width=34 if title == "Notes" else 26, height=10)
        lines = ListViewer(parent=window, items=items, framed=False)
        lines.pin_edges(left=1, top=1, right=1, bottom=1)
        desktop.open(window)
    return desktop
```

Sau đó, khi ứng dụng đang chạy:

```python
from navml.widgets.desktop import Desktop
from navml.widgets.window import Window

desktop = Desktop()
notes = desktop.open(Window(title="Notes", x=2, y=1, width=30, height=10))
log = desktop.open(Window(title="Log", x=10, y=4, width=30, height=10))
desktop.active_window          # log: the last opened is on top
desktop.activate(notes)        # bring it forward, with the control that had its keyboard
desktop.window_numbered(1)     # notes: Win+1, or Alt+Shift+F1
desktop.tile()                 # Window > Tile; also cascade() and close_all()
```

## Thuộc tính và phương thức

| Tên | Ý nghĩa |
|---|---|
| `active_window` | Cửa sổ trên cùng, cửa sổ có bàn phím; `None` trên một desktop trống. Phản ứng (reactive). |
| `open_windows` | Các cửa sổ theo thứ tự chúng xuất hiện, một tuple được thay thế khi một cửa sổ mở hoặc đóng. Phản ứng (reactive): ràng buộc vào nó để liệt kê chúng. |
| `open(window)` | Đặt một cửa sổ lên trên cùng, đánh số nó và trao cho nó bàn phím. |
| `activate(window)` | Đưa một cửa sổ lên và trả lại cho nó điều khiển đã có bàn phím của nó lần cuối. |
| `close_window(window)` | Gỡ một cửa sổ đi; cửa sổ tiếp theo được kích hoạt và các số được dồn lại. |
| `windows()` | Các cửa sổ, từ dưới lên trên. |
| `window_numbered(n)` | Cửa sổ mang số *n*, nếu có. |
| `next_window()`, `previous_window()` | Kích hoạt cửa sổ tiếp theo hoặc trước đó. |
| `tile()`, `cascade()`, `close_all()` | Cửa sổ > Lát gạch, Xếp chồng và Đóng tất cả của DOS Navigator. |

## Sự kiện và phím

| Sự kiện | Khi nào |
|---|---|
| `OpenedEvent` | Một cửa sổ đã được mở trong khi ứng dụng chạy. |
| `EmptiedEvent` | Cửa sổ cuối cùng đã được đóng. |

| Phím | Tác dụng |
|---|---|
| Ctrl+F5 | Đổi kích thước hoặc di chuyển cửa sổ đang hoạt động |
| Alt+Z | Phóng to cửa sổ đang hoạt động |
| F9, Shift+F9 | Cửa sổ tiếp theo hoặc trước đó |
| Ctrl+F4 | Đóng cửa sổ đang hoạt động |
| Alt+0, Win+0 | Danh sách cửa sổ |
| Win+1 .. Win+9, Alt+Shift+F1 .. F9 | Cửa sổ mang số đó |

Các phím đến desktop sau các widget con của chính cửa sổ đang hoạt động, nên một cửa sổ có thể giữ một phím cho riêng
mình.

## Xem thêm

- [`Desktop` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/desktop/desktop.md#desktop)
- [Window](window.md), [WindowList](window-list.md), [WindowStrip](window-strip.md),
  [WindowManagerDialog](window-manager-dialog.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
