<!-- source: c7cb46934b2d -->
# Widget

Lớp cơ sở của navkit, thứ mà mọi thứ trên màn hình đều là: một hình chữ nhật trong widget cha, có các widget con, một
style lấy từ bảng định kiểu, và một `render` vẽ nó. Một widget của riêng bạn là một lớp con khai báo trạng thái của nó
bằng các trường `reactive` và vẽ chúng; bất cứ thứ gì thay đổi một trường như vậy đều vẽ lại nó.

![Ba thước đo mức do một widget riêng vẽ: CPU, Memory và Disk](../../en/widgets/shots/widget.svg)

## Trong markup

Một tài liệu mà gốc không có lớp cơ sở, `Name:`, kế thừa từ `Widget`. Markup dựng một widget từ các widget khác; một
widget tự vẽ thì làm điều đó trong `render` của nửa viết tay.

```nml
from navml.widgets.dialog.static_text import StaticText

#: A status line: a message on the left, the time on the right.
StatusLine:
    class default_height: 1

    #: What it says.
    property message: ""
    #: The time, as it is shown.
    property clock: "12:00"

    style:
        fg: black
        bg: cyan

    StaticText:
        x: 1
        width: max(0, parent.width - 8)
        height: 1
        text: root.message

    StaticText:
        x: max(0, parent.width - 6)
        width: 5
        height: 1
        text: root.clock
```

## Trong Python

<!-- shot: 32x3 -->
```python
from navkit.reactive import reactive
from navkit.screen import Surface
from navkit.widget import Widget


class Level(Widget):
    """A caption and how full something is, as a bar."""

    caption: str = reactive("")
    value: int = reactive(0)          # out of 100

    #: The filled part of the bar, for a sheet to colour apart.
    parts = ("bar",)
    #: One row, unless whoever places it says more.
    default_height = 1

    def render(self, surface: Surface) -> None:
        room = max(0, self.width - 14)
        filled = room * min(100, max(0, self.value)) // 100
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        surface.draw_text(0, 0, self.caption, self.style, 8)
        surface.fill(8, 0, filled, 1, "█", self.part_style("bar"))
        surface.fill(8 + filled, 0, room - filled, 1, "·", self.style)
        surface.draw_text(self.width - 5, 0, f"{self.value:3d}%", self.style)


def example() -> Widget:
    board = Widget()
    for row, (caption, value) in enumerate((("CPU", 37), ("Memory", 64), ("Disk", 91))):
        level = Level(parent=board)
        level.caption, level.value = caption, value
        level.pin_rect(0, row, 32, 1)
    return board
```

Một lớp con `Widget` thông thường chỉ nhận các đối số từ khóa của lớp cơ sở (hình học, `parent`, `inline_style`): các
trường reactive của riêng nó được gán sau khi nó được tạo. Một thành phần markup, và một [Control](control.md), cũng
nhận các trường của chúng dưới dạng đối số từ khóa. Một `Widget` thông thường sắp xếp các widget con vào kích thước của
chính nó trừ khi một cạnh được ràng buộc: `pin_rect` ràng buộc cả bốn cạnh.

Một bảng định kiểu tạo style cho lớp mới theo tên của nó, và các phần (part) của nó sau `::`:

```nss
Level            { fg: white; bg: blue }
Level::bar       { fg: yellow }
```

Văn bản được vẽ bằng `draw_text` hoặc `draw_runs`, không bao giờ từng ô một, để tiếng Hebrew và tiếng Ả Rập hiện ra
đúng thứ tự.

## Những gì lớp con sử dụng

| Tên | Ý nghĩa |
|---|---|
| `x`, `y`, `width`, `height` | Vị trí của nó trong widget cha. Hãy ràng buộc chúng (`bind(lambda w: ...)`, `pin_rect`, `pin_edges`, `fill_parent`) để giữ chúng. |
| `visible` | Nó và các widget con của nó có được vẽ và tiếp cận hay không. |
| `can_focus` | Nó có nhận bàn phím hay không; `focus()` trao bàn phím cho nó. |
| `tooltip` | Điều hiển thị khi chuột dừng trên nó; `tooltip_at(x, y)` cho một widget vẽ nhiều thứ. |
| `inline_style`, `merge_style()` | Các khai báo riêng của nó, đè lên của bảng định kiểu. `style` được tính từ cả hai. |
| `parts`, `part_style(name, **states)` | Các mảnh nó vẽ với diện mạo riêng, và mỗi mảnh trông thế nào ở một trạng thái. |
| `default_height` | Chiều cao của nó khi không có chiều cao nào được cho. |
| `render(surface)` | Vẽ nó, theo tọa độ riêng của nó. |
| `mounted()`, `unmounting()` | Khi nó gia nhập một cây đang sống và khi rời khỏi: các hiệu ứng và bộ hẹn giờ bắt đầu và dừng ở đây. |
| `on_key`, `on_mouse_click`, `on_<event>` | Các trình xử lý, tất cả là `async`; `True` nghĩa là đã xử lý. |
| `keys` | Một bảng phím, `{"ctrl+s": Save}`. |
| `add(child)`, `remove(child)` | Các widget con của nó. |
| `emit(event)` | Phát một sự kiện lên nó và các tổ tiên của nó. |

## Xem thêm

- [`Widget` trong tài liệu tham khảo thư viện](../../../reference/navkit/widget.md#widget)
- [Control](control.md), lớp cơ sở của mọi thứ mà một hộp thoại có thể đưa tiêu điểm tới
- [Widget từ Python](../11-widgets-from-python.md) và [Bảng định kiểu](../06-stylesheets.md)
