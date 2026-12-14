<!-- source: c5561b764015 -->
# HorizontalLayout

Các widget con nằm cạnh nhau, từ trái sang phải, mỗi widget cao bằng bố cục. Bố cục tự tính chiều rộng của từng widget
con, nên các widget con của nó không nhận `x`, `width` hay `anchors`: mỗi widget xin chỗ bằng các gợi ý style `basis`
và `grow`. Bố cục tự nó không vẽ gì.

![Một hàng tìm kiếm: một nhãn, một dòng nhập chiếm phần còn lại, và một nút](../../en/widgets/shots/horizontal-layout.svg)

## Trong markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Kéo giãn hộp thoại thì chỉ dòng nhập lớn lên. Một widget con không nói gì có `grow: 1` và chia đều phần còn lại với các
widget anh em. Một quy tắc bảng định kiểu nói điều đó cho cả một lớp cùng lúc: `Dialog Button { basis: 10; grow: 0 }`.

Mọi widget con đều cao bằng bố cục. Hàng chỉ cao một dòng, nên nút là `flat`, vì bóng của một nút cần thêm một hàng
thứ hai.

## Trong Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

Trên một widget đã được dựng, `merge_style({"basis": 10, "grow": 0})` thêm các gợi ý vào những gì nó đã có.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `spacing` | `0` | Số ô trống giữa hai widget con hiển thị. |
| `justify` | `"start"` | `start`, `center` hoặc `end`: các widget con nằm ở đâu khi không widget nào lớn lên và chúng không lấp đầy hàng. |

Mỗi widget con mang hai gợi ý style, do bố cục đọc:

| Gợi ý | Mặc định | Ý nghĩa |
|---|---|---|
| `basis` | `0` | Số ô mà widget con xin, được cấp trước, theo thứ tự. |
| `grow` | `1` | Trọng số của nó trong phần còn lại sau khi mọi basis đã được cấp; `0` giữ nó ở đúng basis. |

Một widget con bị ẩn không nhận chỗ và không có khoảng cách. Đổi style hoặc ẩn một widget con sẽ sắp xếp lại phần còn
lại.

## Xem thêm

- [`HorizontalLayout` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md#bố-cục)
