<!-- source: a743ccc0260b -->
# Modal

Một hộp cố định, ở giữa, có khung, giữ mọi đầu vào cho đến khi đóng: khung, tiêu đề và biểu tượng đóng mà mọi
[Dialog](dialog.md) đều có, nhưng không có các nút và câu trả lời. Dùng nó cho một hộp chỉ hiển thị thứ gì đó và
được mã gỡ xuống, chẳng hạn một hộp "xin chờ"; dùng `Dialog` cho mọi thứ cần hỏi.

![Một hộp modal báo rằng nó đang đọc một thư mục](../../en/widgets/shots/modal.svg)

## Trong markup

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

Kích thước được ràng buộc với `modal_width` và `modal_height`, và hộp được đặt ở giữa: hãy đặt hai thuộc tính đó,
không bao giờ đặt `width` và `height`, nếu không hộp sẽ bị kéo giãn ra toàn màn hình khi hiển thị.

## Trong Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

Một modal không có `execute()`: hãy đưa nó lên bằng `overlay()` của ứng dụng và gỡ nó xuống bằng `close()`. Khi nó
đang hiển thị, phím và cú nhấp bên ngoài nó không đến được đâu, và tiêu điểm trở về chỗ cũ khi nó đóng.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `title` | `""` | Đặt ở giữa cạnh trên, mỗi bên một dấu cách. |
| `modal_width`, `modal_height` | `50`, `10` | Kích thước nó yêu cầu; nó được đặt ở giữa. |
| `closable` | `True` | Góc `[■]` có được vẽ hay không và một cú nhấp vào đó có đóng hộp hay không. |
| `first_focus` | `None` | Điều khiển nhận bàn phím đầu tiên, hoặc điều khiển đầu tiên theo thứ tự Tab. |
| `help_topic` | `""` | Thứ F1 hiển thị khi bàn phím đang ở trong hộp này. |

Thuộc tính style: `border` (mặc định `double`) và các phần `::title` và `::icon`. Một modal có bóng đổ.

## Phím

| Phím | Tác dụng |
|---|---|
| Alt+chữ cái | Kích hoạt điều khiển có chú thích đánh dấu chữ cái đó bằng `~` |

Tab và Esc là của một [Dialog](dialog.md); một modal trơn để chúng lại cho các điều khiển của nó.

## Xem thêm

- [`Modal` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
