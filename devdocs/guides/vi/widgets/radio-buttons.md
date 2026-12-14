<!-- source: 6d035ea79436 -->
# RadioButtons

Một cột các lựa chọn trong đó đúng một lựa chọn được chọn: `TRadioButtons` của Turbo Vision. `value` của nó là chỉ số
của lựa chọn được chọn. Đây là một [Cluster](cluster.md), giống như [CheckBoxes](check-boxes.md).

![Ba nút chọn trong một hộp thoại, nút thứ hai được chọn](../../en/widgets/shots/radio-buttons.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## Trong Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Hãy đọc câu trả lời dưới dạng chỉ số hoặc dưới dạng chú thích của nó:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `[]` | Các chú thích, mỗi chú thích có thể có một chữ cái `~A~`. |
| `value` | `0` | Chỉ số của mục được chọn. |
| `sel` | `0` | Mục mà bàn phím đang ở; ở đây di chuyển nó cũng chọn luôn mục đó. |
| `enable_mask` | `-1` | Các mục có thể được chọn, mỗi mục một bit; một bit bị xóa làm mờ mục. |
| `tooltips` | `[]` | Chú giải của từng mục, theo cùng thứ tự với `items`. |
| `choice` | | Chú thích được chọn, không có dấu `~` (chỉ đọc). |

Số hàng nhiều hơn `height` có thể chứa sẽ tiếp tục ở một cột khác.

## Phím

| Phím | Tác dụng |
|---|---|
| Up, Down, Home, End | Di chuyển, và chọn mục được di chuyển tới |
| Left, Right | Cột tiếp theo, khi có nhiều cột |
| Space | Chọn mục |
| Alt+chữ cái, chữ cái | Chọn mục có chú thích đánh dấu chữ cái đó |

Một cú nhấp chọn mục dưới con trỏ chuột.

## Xem thêm

- [`RadioButtons` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
