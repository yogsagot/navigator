<!-- source: 2693d2f09389 -->
# Timer

Một widget vô hình phát ra một `TimerEvent` sau mỗi `interval` mili giây, để widget chứa nó xử lý dưới dạng
`on_timer`. Nó không vẽ gì và không chiếm chỗ: đặt nó vào một cây và nó sẽ đếm nhịp khi được gắn (mount).

![Một hộp thoại báo rằng nó sẽ đóng sau 10 giây, văn bản được bộ hẹn giờ cập nhật](../../en/widgets/shots/timer.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

Bộ hẹn giờ thay đổi một thuộc tính, và văn bản được ràng buộc với thuộc tính đó sẽ theo. Một dòng `on_timer:` trong
markup là một câu lệnh chạy ở mỗi nhịp; để chỉ định một phương thức thay vào đó, hãy cho bộ hẹn giờ một `id` và viết
`on_<id>_timer` trong nửa viết tay.

## Trong Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

Một `TimerEvent` đi ra ngoài từ bộ hẹn giờ như mọi sự kiện được phát ra, nên widget gần nhất có `on_timer` sẽ nhận
nó; trả về `True` để báo rằng nó đã được xử lý. Một nhịp được chuyển qua hàng đợi sự kiện, nên trình xử lý chạy trong
một lô như của một phím, và những gì nó thay đổi được vẽ ở khung hình tiếp theo.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `interval` | `1000` | Số mili giây giữa các sự kiện. `0` hoặc nhỏ hơn thì dừng; một thay đổi bắt đầu đếm lại. |

| Sự kiện | Trình xử lý | Mang theo |
|---|---|---|
| `TimerEvent` | `on_timer` | Không có gì. |

Nó chỉ đếm khi đang được gắn: từ khi nó tham gia một cây đang hoạt động, hoặc từ khi ứng dụng khởi động đối với một
cây được gắn trước đó, cho đến khi nó bị gỡ. Đặt nó trở lại sẽ bắt đầu một lần đếm mới. Đồng hồ của nó là
`call_every` của ứng dụng; hãy dùng trực tiếp hàm đó cho một việc lặp lại không cần widget.

## Xem thêm

- [`Timer` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), quay theo cùng đồng hồ đó
- [Sự kiện, lệnh và phím](../05-events-commands-keys.md) về cách một sự kiện được phát ra di chuyển
