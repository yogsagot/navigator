<!-- source: 2238d4e7a151 -->
# TimeField

Một chú thích, một dòng chứa thời gian và nút `▐↓▌` thả xuống một mặt đồng hồ để chọn thời gian: một
[Field](field.md) mà nút lịch sử là một [TimeButton](time-button.md). Dòng này là một [MaskedLine](masked-line.md)
với các chữ số ở những vị trí mà `time_format` quy định.

![Một trường thời gian chứa 09:30:00 trong một hộp thoại](../../en/widgets/shots/time-field.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Giống như một [DateField](date-field.md), một `TimeField` không có chiều cao riêng: hãy viết `height: 1`. `value` là
văn bản của dòng theo cách viết của `time_format`; hãy đặt nó sau khi trường đã được dựng.

Một định dạng 12 giờ (`%I:%M %p`) được đọc và viết với `am`/`pm`; một định dạng không có `%S` cũng bỏ giây ra khỏi
mặt đồng hồ.

## Trong Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `label_text` | `""` | Chú thích, với một đoạn `~A~`. |
| `label_width` | `12` | Số cột mà chú thích chiếm trước khi dòng bắt đầu. |
| `time_format` | `"%H:%M:%S"` | Cách dòng viết một thời gian, theo các chỉ thị của `strftime`. |
| `value` | `""` | Văn bản trong dòng (một bí danh (alias) của `value` thuộc `MaskedLine` của nó). |

Các widget con của nó có id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) và `picker`
([TimeButton](time-button.md)).

## Phím

| Phím | Tác dụng |
|---|---|
| chữ số | Được gõ đè lên những vị trí mà định dạng quy định |
| Up, Down | Tăng giảm thời gian theo vị trí dưới dấu nháy nhập (caret), quay vòng trong ngày |
| Alt+Down | Thả xuống mặt đồng hồ |
| Alt+chữ cái | Chữ cái được đánh dấu của chú thích đặt tiêu điểm vào dòng |

Việc tăng giảm có nhớ sang như một chiếc đồng hồ: `23:59:30` cộng một phút là `00:00:30`.

## Xem thêm

- [`TimeField` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
