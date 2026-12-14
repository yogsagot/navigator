<!-- source: 420e7b47ef62 -->
# StackLayout

Mọi widget con phủ toàn bộ vùng, cái này chồng lên cái kia. Thứ tự các widget con là cách chúng xếp chồng: cái đầu
tiên được vẽ trước. Bản thân nó không vẽ gì. Hãy hiển thị từng lớp một bằng cách ràng buộc `visible` của các lớp
khác; ở đây các nút chọn quyết định danh sách nào được hiển thị.

![Một hộp thoại với hai nút chọn phía trên một danh sách: chồng lớp hiển thị danh sách mà nút đầu tiên chọn](../../en/widgets/shots/stack-layout.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout

#: One list or the other, in the same place.
ViewDialog(Dialog):
    modal_width: 40
    modal_height: 14
    title: "View"
    buttons: "ok"

    RadioButtons:
        id: view
        x: 2
        y: 2
        width: 36
        height: 1
        items: ["~F~olders", "F~i~les"]

    StackLayout:
        x: 2
        y: 4
        width: 36
        height: 5

        ListViewer:
            items: ["bin", "docs", "src"]
            visible: view.value == 0

        ListViewer:
            items: ["LICENSE", "Makefile", "README.md"]
            visible: view.value == 1
```

## Trong Python

`bind` là thứ mà một dòng markup như `visible: view.value == 0` được biên dịch thành:

<!-- shot: 46x16 -->
```python
from navkit.reactive import bind
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.radio_buttons import RadioButtons
from navml.widgets.layout.stack_layout import StackLayout


def example() -> Dialog:
    dialog = Dialog(title="View", buttons="ok", modal_width=40, modal_height=14)
    view = RadioButtons(parent=dialog, x=2, y=2, width=36, height=1, items=["~F~olders", "F~i~les"])
    stack = StackLayout(parent=dialog, x=2, y=4, width=36, height=5)
    folders = ListViewer(parent=stack, items=["bin", "docs", "src"])
    files = ListViewer(parent=stack, items=["LICENSE", "Makefile", "README.md"])
    folders.visible = bind(lambda w: view.value == 0)
    files.visible = bind(lambda w: view.value == 1)
    return dialog
```

Một lớp bị ẩn nằm ngoài việc vẽ và ngoài thứ tự Tab, nên bàn phím chỉ bao giờ đến được lớp đang hiển thị.

## Thuộc tính

Bố cục này không có thuộc tính riêng, và các gợi ý `basis` và `grow` của widget con bị bỏ qua: một lớp không có phần
nào để yêu cầu. Mọi widget con hiển thị đều được trao toàn bộ hình chữ nhật của bố cục.

## Xem thêm

- [`StackLayout` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/layout/stack_layout/stack_layout.md#stacklayout)
- [TabView](tab-view.md), hiển thị từng trang một sau các thẻ
- [DockLayout](dock-layout.md), [GridLayout](grid-layout.md), [HorizontalLayout](horizontal-layout.md)
- [Giá trị phản ứng](../04-reactive.md)
