<!-- source: b45439e2b546 -->
# Spinner

Một ô quay trong khi công việc đang diễn ra: dành cho công việc không biết trước khi nào xong, để một hộp ghi
*Reading file* không trông như một chương trình bị treo. Nó tự chuyển động, cứ mỗi `interval` mili giây, khi nó đang ở
trên màn hình.

![Một hộp đang đọc tệp, một spinner quay cạnh thông báo của nó](../../en/widgets/shots/spinner.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## Trong Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

Nó bắt đầu quay khi được gắn (mount) và dừng khi bị gỡ: không có gì phải tự khởi động hay dừng. Đặt `interval` thành
`0` để nó đứng yên, hoặc ẩn nó (`visible`) khi công việc đã xong.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `interval` | `100` | Số mili giây giữa các khung hình; `0` hoặc nhỏ hơn làm nó đứng yên. |
| `frame` | `0` | Khung hình nào đang hiển thị; nó đếm tăng mãi mãi, ô hiển thị nó theo modulo độ dài của bộ ký tự. |

| Thuộc tính style | Mặc định | Ý nghĩa |
|---|---|---|
| `frames` | `auto` | Các ký tự mà nó quay qua: `auto` và `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) hoặc `ascii`. |

Các giá trị riêng của nó được gán sau khi khởi tạo (`spinner.interval = 0`), không truyền dưới dạng đối số từ khóa.

## Xem thêm

- [`Spinner` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) cho công việc biết trước độ dài
- [Timer](timer.md), chạy trên cùng một đồng hồ
