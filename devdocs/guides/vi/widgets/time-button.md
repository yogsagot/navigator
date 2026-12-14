<!-- source: 5f9aca1879be -->
# TimeButton

Nút `▐↓▌` bên cạnh một dòng giờ, và `TimePicker` mà nó thả xuống: một mặt đồng hồ nhỏ với giờ, phút và giây đặt cạnh
nhau và một mũi tên phía trên và phía dưới mỗi phần. Nút đọc dòng của nó theo `time_format`, mở ra ở giờ đó (hoặc
lúc này), và ghi giờ được chọn trở lại theo cùng cách viết. Một [TimeField](time-field.md) gộp một chú thích, một
dòng và nút này làm một.

![Một dòng giờ với bộ chọn giờ đã thả xuống ở 09:30:00](../../en/widgets/shots/time-button.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` chỉ định dòng mà nút đọc và điền vào. Alt+Down trong dòng thả bộ chọn xuống, như một cú nhấp vào nút.

## Trong Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` thả bộ chọn xuống từ mã; nó trả về `TimePicker`, hoặc `None` khi dòng không nhận được một giờ.

## TimePicker

| Thuộc tính của `TimePicker` | Mặc định | Ý nghĩa |
|---|---|---|
| `values` | `(0, 0, 0)` | Giờ, phút và giây, luôn theo dạng 24 giờ. |
| `column` | `0` | Phần nào được các phím tăng giảm: 0, 1 hoặc 2. |
| `seconds` | `True` | Giây có được hiển thị và tăng giảm hay không. |
| `twelve` | `False` | Giờ có được hiển thị từ 1 đến 12 hay không, với một cột `am`/`pm` ở cuối. |

Nút đặt `seconds` và `twelve` theo định dạng của nó: `%S` hiển thị giây, `%p` hiển thị cột `am`/`pm`.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `link` | `None` | Dòng mà nút đọc và điền vào. |
| `time_format` | `"%H:%M:%S"` | Cách dòng viết một giờ, theo các chỉ thị của `strftime`. |

## Phím

Trong dòng:

| Phím | Tác dụng |
|---|---|
| Alt+Down | Thả bộ chọn xuống |
| Up, Down | Tăng giảm giờ theo vị trí dưới dấu nháy nhập |

Trong bộ chọn:

| Phím | Tác dụng |
|---|---|
| Left, Right, Tab, Shift+Tab | Chọn giờ, phút hoặc giây |
| Up, Down | Tăng giảm phần được chọn một đơn vị, quay vòng |
| PgUp, PgDn | Tăng giảm mười đơn vị |
| hai chữ số | Đặt giá trị, rồi chuyển sang phần kế tiếp |
| N | Lúc này |
| A, P | Buổi sáng hoặc buổi chiều, trên mặt đồng hồ 12 giờ |
| Enter | Chọn: giờ được ghi vào dòng |
| Esc | Đóng, giữ nguyên dòng như cũ |

Một cú nhấp vào một con số sẽ chọn nó, một cú nhấp vào `▲` hoặc `▼` tăng giảm nó, và con lăn chuột trên một con số
tăng giảm con số đó.

## Xem thêm

- [`TimeButton` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
