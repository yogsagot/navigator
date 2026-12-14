<!-- source: 150e2eb92d86 -->
# Spacer

Khoảng trống: một widget tô vùng của nó bằng màu nền và không gì khác. Trong một bố cục, nó chiếm phần không gian
còn lại, đẩy các widget bên cạnh ra xa nhau. Ở đây nó giữ *Help* bên trái một hàng nút còn *OK* và *Cancel* bên
phải.

![Một hộp thoại có các nút đứng tách nhau: Help bên trái, OK và Cancel bên phải](../../en/widgets/shots/spacer.svg)

## Trong markup

Các nút yêu cầu độ rộng của chúng (`basis`) và không nhận phần nào của chỗ còn lại (`grow: 0`); spacer không nói gì,
nên nó giãn ra.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Trong Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Thuộc tính

Không có thuộc tính riêng. Nó được vẽ bằng màu nền của style đã phân giải, nên một quy tắc trong bảng định kiểu hoặc
một `inline_style` có thể tô màu nó; trong một bố cục, nó nhận các gợi ý `basis` và `grow` như mọi widget con (`grow`
là 1 trừ khi nó nói khác).

`Spacer` chỉ được viết bằng Python: một lớp con `Widget` bình thường có một `render`, không có nửa markup. Đây là ví
dụ nhỏ nhất về một thành phần chỉ có Python.

## Xem thêm

- [`Spacer` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Thành phần](../08-components.md)
