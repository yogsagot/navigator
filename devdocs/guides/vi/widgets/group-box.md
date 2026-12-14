<!-- source: 9e5d10a7bc22 -->
# GroupBox

Một khung đơn có tiêu đề bao quanh các điều khiển liên quan, như cách Thông tin hệ thống của DOS Navigator vẽ các hộp
của nó: view có khung của Turbo Vision với một nhãn trên dòng trên cùng. Nó không bao giờ nhận bàn phím; các điều khiển
bên trong nó mới nhận.

![Một GroupBox có tiêu đề Options bao quanh hai hộp kiểm](../../en/widgets/shots/group-box.svg)

## Trong markup

Các widget con được đặt theo tọa độ riêng của hộp; khung chiếm hàng và cột ngoài cùng ở mỗi phía, nên ô trống đầu tiên
là `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## Trong Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `title` | `""` | Chú thích trên cạnh trên, lùi vào hai ô, có một ô trống ở mỗi bên; một đoạn `~A~` được vẽ bằng màu phím tắt. Rỗng: không có chú thích. |

| Thuộc tính style | Mặc định | Ý nghĩa |
|---|---|---|
| `border` | `single` | Các ký tự của khung: một trong các bộ ký tự khung (`single`, `double`...). |

Các phần (part) của nó là `title` và `shortcut`, để một bảng định kiểu tô màu chú thích và chữ cái được đánh dấu của nó.

## Xem thêm

- [`GroupBox` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Bảng định kiểu](../06-stylesheets.md)
