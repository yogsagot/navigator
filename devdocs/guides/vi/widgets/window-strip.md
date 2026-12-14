<!-- source: f217fd9d443a -->
# WindowStrip

Các cửa sổ của một [Desktop](desktop.md) trên một dòng, theo số, cửa sổ trên cùng được đánh dấu; nhấp vào một cửa sổ
sẽ đưa nó lên trước và con lăn chuột duyệt qua chúng. Navigator đặt nó ở đầu bên phải thanh menu. Nó không vẽ gì khi
có ít hơn hai cửa sổ, vì một cửa sổ duy nhất không bao giờ bị khuất.

![Một thanh menu với dải cửa sổ ở đầu bên phải, phía trên ba cửa sổ](../../en/widgets/shots/window-strip.svg)

## Trong markup

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

Dải đứng sau thanh menu nên nó vẽ đè lên thanh.

## Trong Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `desktop` | `None` | Desktop có các cửa sổ được liệt kê. |
| `labels` | `False` | Một chip có mang `short_name()` của cửa sổ sau số của nó hay không. |
| `align` | `"left"` | Các chip bám vào đầu nào trong độ rộng của nó: `"left"` hoặc `"right"`. |

Các tên quá dài so với độ rộng được cắt đều nhau, có thể chỉ còn lại các số; phần vẫn không vừa được đếm ở cuối dưới
dạng `+3`. Chú giải của một chip là toàn bộ tên cửa sổ của nó và phím đưa cửa sổ đó lên trước.

Các phần (part) của nó dành cho bảng định kiểu: `WindowStrip::chip` và `WindowStrip::number`, mỗi phần có `:selected`
cho cửa sổ trên cùng.

## Sự kiện và phím

Nó không nhận phím nào. Nhấp vào một chip sẽ kích hoạt cửa sổ đó; con lăn chuột trên dải đưa lên trước cửa sổ mang số
tiếp theo hoặc trước đó, vòng từ số cuối về số đầu.

## Xem thêm

- [`WindowStrip` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
