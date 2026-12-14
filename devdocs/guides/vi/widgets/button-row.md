<!-- source: ae6b7e0dd26f -->
# ButtonRow

Hàng nút riêng của một hộp thoại: mọi nút cùng một độ rộng, cách nhau hai ô, căn giữa. Một
[HorizontalLayout](horizontal-layout.md) đặt các nút mà nếu không có nó hộp thoại phải tự đặt bằng tay.

![Một hộp thoại có hàng ba nút riêng: Replace, Skip và Cancel](../../en/widgets/shots/button-row.svg)

## Trong markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` bỏ các nút OK và Cancel riêng của hộp thoại; `buttons_row` liệt kê các nút này thay thế, để chúng
đứng cuối trong thứ tự Tab như các nút riêng của hộp thoại.

## Trong Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `button_width` | `11` | Số ô mỗi nút nhận được (chín ô cho mặt nút và dấu, một ô cho bóng, một ô để trống); `0` cho mỗi nút kích thước theo chú thích của nó. |
| `spacing` | `2` | Số ô giữa hai nút. |
| `justify` | `"center"` | Vị trí của hàng; không có gì giãn ra, nên các nút vẫn được căn giữa. |

Hàng cao hai dòng trừ khi nó nói khác. `basis` (và `grow`) riêng của một widget con trong `style:` của nó thắng
`button_width`, và một nút bị ẩn nhường chỗ của nó để các nút còn lại vẫn được căn giữa.

## Xem thêm

- [`ButtonRow` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
