<!-- source: 61af99a2ba22 -->
# VerticalLayout

Các widget con nằm cái này dưới cái kia, từ trên xuống dưới, mỗi widget rộng bằng bố cục. Bố cục tự tính chiều cao
của từng widget con, nên các widget con của nó không nhận `y`, `height` hay `anchors`: mỗi widget xin chỗ bằng các gợi
ý style `basis` và `grow`. Bố cục tự nó không vẽ gì.

![Một cột các dòng nhập có nhãn với một hàng nút ở dưới cùng](../../en/widgets/shots/vertical-layout.svg)

## Trong markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Mọi widget con đều có basis cố định và `grow: 0` trừ nhãn rỗng, nhãn này chiếm phần còn lại: làm hộp thoại cao hơn thì
các nút vẫn ở dưới cùng. Một bố cục bên trong một bố cục là cách dựng một hộp từ các hàng và các cột.

## Trong Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `spacing` | `0` | Số hàng trống giữa hai widget con hiển thị. |
| `justify` | `"start"` | `start`, `center` hoặc `end`: các widget con nằm ở đâu khi không widget nào lớn lên và chúng không lấp đầy cột. |

Mỗi widget con mang hai gợi ý style, do bố cục đọc:

| Gợi ý | Mặc định | Ý nghĩa |
|---|---|---|
| `basis` | `0` | Số hàng mà widget con xin, được cấp trước, theo thứ tự. |
| `grow` | `1` | Trọng số của nó trong phần còn lại sau khi mọi basis đã được cấp; `0` giữ nó ở đúng basis. |

Một widget con bị ẩn không nhận chỗ và không có khoảng cách, nên ẩn một widget sẽ khép khoảng trống lại. Một widget
con không còn hàng nào sẽ bị giới hạn về không thay vì chèn ép các widget trước nó.

## Xem thêm

- [`VerticalLayout` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md#bố-cục)
