<!-- source: 9a294b3f4fbf -->
# DateField

Một chú thích, một dòng chứa ngày và nút `▐↓▌` thả xuống một tờ lịch để chọn ngày: một [Field](field.md) có nút
lịch sử là một [DateButton](date-button.md). Dòng này là một [MaskedLine](masked-line.md) với các chữ số ở những
vị trí mà `date_format` quy định.

![Một trường ngày chứa 15-03-2026 trong một hộp thoại](../../en/widgets/shots/date-field.svg)

## Trong markup

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Khác với [Field](field.md), một `DateField` không có chiều cao riêng: hãy viết `height: 1`. `value` là văn bản của
dòng, viết theo cách của `date_format`. Gán giá trị ban đầu cho nó từ Python (`dialog.due.value = "15-03-2026"`)
và đọc lại theo cùng cách; `datetime.datetime.strptime(value, format)` biến nó thành một ngày.

## Trong Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `label_text` | `""` | Chú thích, với một đoạn `~A~`. |
| `label_width` | `12` | Số cột chú thích chiếm trước khi dòng bắt đầu. |
| `date_format` | `"%d-%m-%Y"` | Cách dòng viết một ngày, bằng các chỉ thị của `strftime`. |
| `value` | `""` | Văn bản trong dòng (một bí danh của `value` của `MaskedLine` bên trong). |

Các widget con của nó có id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) và `picker`
([DateButton](date-button.md)).

## Phím

| Phím | Tác dụng |
|---|---|
| chữ số | Gõ đè lên các vị trí mà định dạng dành cho chúng |
| Up, Down | Tăng giảm ngày theo vị trí dưới dấu nháy nhập: một ngày hoặc mười ngày, một tháng hoặc mười tháng, một năm cho tới một nghìn năm |
| Alt+Down | Thả xuống tờ lịch |
| Alt+chữ cái | Chữ cái được đánh dấu của chú thích chuyển tiêu điểm tới dòng |

Việc tăng giảm có nhớ sang phần kế bên như một tờ lịch: `31-10-2026` thêm một ngày là `01-11-2026`.

## Xem thêm

- [`DateField` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
