<!-- source: 78e589ee2582 -->
# ProgressBar

Một thanh lấp đầy dần khi công việc được thực hiện: `value` trên `total`, vẽ bằng các ký tự thước đo của DOS Navigator,
`█` cho phần đã xong và `▒` cho phần còn lại. Nó dài bằng mức mà bên đặt nó quy định; phần trăm hay số đếm bên cạnh
nó là do bạn viết.

![Một hộp thoại đang sao chép tệp, thanh của nó đầy hai phần năm và 40% bên dưới](../../en/widgets/shots/progress-bar.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Ràng buộc `value` và `total` vào bất cứ thứ gì đếm công việc; thanh vẽ lại mỗi khi một trong hai thay đổi.

## Trong Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Công việc làm trên một luồng báo cáo vào các trường thường; hãy chép chúng vào `value` trên vòng lặp (một bộ hẹn giờ,
hoặc một sự kiện được gửi đi), không bao giờ từ chính luồng đó.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `value` | `0` | Công việc đã đi được bao xa. |
| `total` | `0` | Công việc đi tới đâu. `0` hoặc nhỏ hơn là công việc không có gì bên trong, hiển thị là đã xong. |
| `fraction` | được tính toán | Đã xong bao nhiêu, từ 0 đến 1. |
| `percent` | được tính toán | Phần trăm nguyên, làm tròn xuống: chỉ là 100 khi đã kết thúc. |

| Thuộc tính style | Mặc định | Ý nghĩa |
|---|---|---|
| `chars` | `dos` | Các ký tự: `dos` (`█▒`) hoặc `ascii` (`#.`). |
| Phần (part) `::done` | style của widget | Phần đã xong, để một bảng định kiểu tô màu khác với phần còn lại. |

Chiều cao mặc định của nó là một hàng. Khi nó không có `tooltip` riêng, đặt chuột lên nó sẽ hiển thị chính xác đã xong
bao nhiêu, trên tổng bao nhiêu, và còn lại bao nhiêu.

## Xem thêm

- [`ProgressBar` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) cho công việc không thể biết khi nào kết thúc
- [Vòng lặp sự kiện](../02-event-loop.md) để báo cáo từ một luồng
