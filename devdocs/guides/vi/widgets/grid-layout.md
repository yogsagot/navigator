<!-- source: 579f523063ca -->
# GridLayout

Các widget con trong những ô bằng nhau, rộng một số cột cố định, được lấp đầy theo từng hàng. Bản thân nó không vẽ gì:
nó chỉ đặt vị trí cho các widget con, nên ở đây nó được minh họa khi chứa một bàn phím số gồm các nút trong một hộp
thoại.

![Một hộp thoại với chín nút trong lưới ba nhân ba](../../en/widgets/shots/grid-layout.svg)

## Trong markup

Các widget con không nhận `x`, `y` hay kích thước: bố cục cấp cho mỗi widget một ô. Bản thân bố cục được đặt như mọi
widget con khác của hộp thoại.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## Trong Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

Một widget con được thêm vào sau (`keys.add(...)`) hoặc bị ẩn đi (`button.visible = False`) sẽ sắp xếp lại các widget
còn lại: một widget con bị ẩn không được cấp ô nào.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `columns` | `1` | Số ô trên một hàng. Số hàng bằng số mà các widget con đang hiển thị cần. |
| `spacing` | `0` | Số ô trống giữa hai cột, và giữa hai hàng. |

Mọi cột rộng bằng nhau và mọi hàng cao bằng nhau; các ô còn dư sau phép chia được dành cho các cột và hàng cuối. Không
có ô gộp và không có kích thước riêng cho từng cột, và các gợi ý `basis` và `grow` của widget con bị bỏ qua.

## Xem thêm

- [`GridLayout` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md#bố-cục)
