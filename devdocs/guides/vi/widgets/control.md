<!-- source: bb334b16b18d -->
# Control

Lớp cơ sở của mọi thứ mà một hộp thoại có thể trao bàn phím cho: view nhận tiêu điểm của Turbo Vision. Một `Control`
là một [Widget](widget.md) nhận tiêu điểm trừ khi bị vô hiệu hóa, đáp lại chữ cái `~X~` của nó, và nhận các thuộc
tính đã khai báo làm đối số từ khóa của hàm khởi tạo. Hãy tạo lớp con của nó cho một điều khiển mà thư viện chưa có.

![Một hộp thoại với bộ tăng giảm số lượng, dựng trên Control, và một nút OK](../../en/widgets/shots/control.svg)

## Trong markup

Nửa markup của một điều khiển khai báo những gì nó chứa; cách nó vẽ và tác dụng của các phím thuộc về nửa viết tay
(`stepper.py` bên cạnh `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Đặt vào một hộp thoại, nó giống như mọi điều khiển khác: `Stepper:` với `text: "~Q~uantity"`, `value: 3`, và thứ tự
Tab của hộp thoại, chữ cái của nó và `disabled` hoạt động ngay.

## Trong Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` là thứ giúp `Stepper(value=3)` hoạt động: mọi giá trị reactive mà lớp khai báo đều là một đối số từ
khóa. Điều khiển đầu tiên của hộp thoại nhận bàn phím, nên hình cho thấy bộ tăng giảm đang có tiêu điểm.

Một bảng định kiểu định kiểu nó theo tên lớp, các phần (part) và trạng thái của nó (các biến riêng của theme giữ nó
theo dáng vẻ của hộp thoại):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## Những gì nó thêm vào Widget

| Tên | Ý nghĩa |
|---|---|
| `accepts_focus` | Thuộc tính lớp: liệu nó có nhận bàn phím nếu được bật hay không. `False` đối với một [Label](label.md). |
| `disabled` | Đưa nó ra khỏi thứ tự Tab và làm mờ nó; `inert` là true khi nó hoặc một tổ tiên bị vô hiệu hóa. |
| `can_focus` | Được ràng buộc với `accepts_focus and not inert`: hãy đọc nó, đừng gán nó. |
| `key` | Thứ nó chỉnh sửa, theo tên, cho một trang khởi tạo và thu thập các điều khiển theo tên đó. |
| `shortcut` | Giá trị tính toán: `~letter~` trong `text` của nó, viết thường, hoặc `""`. |
| `shortcut_match(letter)` | Liệu chữ cái đó lúc này có đến được nó hay không. |
| `activate(letter)` | Tác dụng của chữ cái: đặt tiêu điểm, trừ khi lớp con quy định thêm (một nút thì được nhấn). |
| `on_mouse_click` | Đặt tiêu điểm khi nhấn chuột trái, và không giữ lại sự kiện: hãy gọi nó trước tiên từ phương thức ghi đè. |

`parse_shortcut("~O~K")` cho `("OK", 0, "o")`; `shortcut_runs` và `draw_caption` vẽ một chú thích với chữ cái của nó
được tô sáng trong một lần gọi.

## Xem thêm

- [`Control` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), điều khiển đứng sau hộp kiểm và nút chọn
- [Widget](widget.md), và [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
