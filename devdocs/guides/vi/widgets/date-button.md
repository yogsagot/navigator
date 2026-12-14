<!-- source: 2d50aa797923 -->
# DateButton

Nút `▐↓▌` bên cạnh một dòng ngày, và `Calendar` mà nó thả xuống: `TCalendarView` của Turbo Vision với một con trỏ để
chọn. Nút đọc dòng của nó theo `date_format`, mở ra ở ngày đó (hoặc hôm nay), và ghi ngày được chọn trở lại theo
cùng cách viết. Một [DateField](date-field.md) gộp một chú thích, một dòng và nút này làm một.

![Một dòng ngày với lịch đã thả xuống, ở tháng 3 năm 2026](../../en/widgets/shots/date-button.svg)

## Trong markup

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` chỉ định dòng mà nút đọc và điền vào. Alt+Down trong dòng thả lịch xuống, như một cú nhấp vào nút.

## Trong Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` thả lịch xuống từ mã; nó trả về `Calendar`, hoặc `None` khi dòng không nhận được một ngày.

## Calendar

Lịch hiển thị một tháng: tháng và năm giữa hai mũi tên ở hàng trên cùng, tên các ngày trong tuần, sáu tuần, và bên
dưới là ngày dưới con trỏ viết theo `date_format` -- thứ mà việc chọn sẽ ghi vào. Tuần bắt đầu từ thứ Hai
(`first_weekday`, hoặc `CalendarView.default_first_weekday` cho mọi lịch). Một cú nhấp vào tháng hoặc năm thả xuống
danh sách của chúng. `CalendarView` là cùng lưới đó nhưng không có khung, dành cho một cửa sổ riêng.

| Thuộc tính của `CalendarView` | Mặc định | Ý nghĩa |
|---|---|---|
| `day` | `2000-01-01` | Ngày dưới con trỏ; tháng hiển thị là tháng của nó. |
| `first_weekday` | `0` | Ngày trong tuần của cột đầu tiên: 0 là thứ Hai, 6 là Chủ nhật. |
| `date_format` | `""` | Cách hàng dưới các tuần viết ngày; để trống thì không có hàng đó. |
| `system` | `"gregorian"` | Loại lịch của lưới, một khóa của `navml.calendars.SYSTEMS`. |
| `label` | `""` | Loại lịch mà hàng dưới các tuần dùng để viết ngày. |
| `compact` | `False` | Chỉ những tuần mà tháng có, hàng viết ngày ngay dưới chúng. |

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `link` | `None` | Dòng mà nút đọc và điền vào. |
| `date_format` | `"%d-%m-%Y"` | Cách dòng viết một ngày, theo các chỉ thị của `strftime`. |

## Phím

Trong dòng:

| Phím | Tác dụng |
|---|---|
| Alt+Down | Thả lịch xuống |
| Up, Down | Tăng giảm ngày theo vị trí dưới dấu nháy nhập |

Trong lịch:

| Phím | Tác dụng |
|---|---|
| Left, Right, Up, Down | Một ngày, một tuần |
| PgUp, PgDn | Một tháng |
| Ctrl+PgUp, Ctrl+PgDn | Một năm |
| Home, End | Ngày đầu và ngày cuối của tháng |
| T | Hôm nay |
| M, Y | Thả xuống danh sách tháng hoặc năm |
| Tab, Shift+Tab | Chuyển giữa các ngày, tháng và năm |
| Enter, Space | Chọn ngày: nó được ghi vào dòng |
| Esc | Đóng, giữ nguyên dòng như cũ |

Một cú nhấp vào một ngày sẽ chọn ngày đó; một cú nhấp vào mũi tên, hoặc con lăn chuột, chuyển tháng.

## Xem thêm

- [`DateButton` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
