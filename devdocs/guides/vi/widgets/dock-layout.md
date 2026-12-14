<!-- source: c47ab470ac06 -->
# DockLayout

Các widget con neo vào các cạnh, và phần còn lại ở giữa được lấp đầy. Mỗi widget con cho biết neo vào đâu bằng gợi
ý style `dock` và dày bao nhiêu bằng `basis`. Bản thân nó không vẽ gì; ở đây nó chứa hai danh sách và hai dòng văn
bản trong một hộp thoại.

![Một hộp thoại có một dòng neo ở trên cùng, một dòng ở dưới cùng, một danh sách bên trái và một danh sách lấp đầy phần còn lại](../../en/widgets/shots/dock-layout.svg)

## Trong markup

Các gợi ý nằm trong khối `style:` của widget con. Các widget con neo cạnh cắt dải của chúng khỏi phần còn lại theo
thứ tự xuất hiện, nên `top` đầu tiên nằm trên cùng và một `left` đến sau nó bắt đầu bên dưới nó.

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout

#: A browser: folders on the left, their files filling the rest.
BrowseDialog(Dialog):
    modal_width: 50
    modal_height: 15
    title: "Browse"
    buttons: "ok"

    DockLayout:
        x: 2
        y: 2
        width: 46
        height: 8

        StaticText:
            text: "/home/user"
            style:
                dock: top
                basis: 1

        StaticText:
            text: "3 folders, 4 files"
            style:
                dock: bottom
                basis: 1

        ListViewer:
            id: folders
            items: ["bin", "docs", "src"]
            style:
                dock: left
                basis: 14

        ListViewer:
            id: files
            items: ["LICENSE", "Makefile", "README.md", "setup.cfg"]
```

## Trong Python

Cũng các gợi ý ấy được đưa bằng `merge_style`, dưới dạng một mapping hoặc một chuỗi khai báo:

<!-- shot: 56x17 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.dock_layout import DockLayout


def example() -> Dialog:
    dialog = Dialog(title="Browse", buttons="ok", modal_width=50, modal_height=15)
    dock = DockLayout(parent=dialog, x=2, y=2, width=46, height=8)
    path = StaticText(parent=dock, text="/home/user")
    path.merge_style({"dock": "top", "basis": 1})
    count = StaticText(parent=dock, text="3 folders, 4 files")
    count.merge_style("dock: bottom; basis: 1")
    folders = ListViewer(parent=dock, items=["bin", "docs", "src"])
    folders.merge_style({"dock": "left", "basis": 14})
    ListViewer(parent=dock, items=["LICENSE", "Makefile", "README.md", "setup.cfg"])  # fills the rest
    return dialog
```

## Gợi ý, đọc từ từng widget con

| Gợi ý | Mặc định | Ý nghĩa |
|---|---|---|
| `dock` | `fill` | `top`, `bottom`, `left`, `right`, `fill` hoặc `none`. |
| `basis` | `0` | Độ dày của widget con dọc theo cạnh của nó: số dòng với `top` và `bottom`, số cột với `left` và `right`. |

- Mọi widget con `fill` nhận **cùng một** hình chữ nhật còn lại, nên nhiều widget như vậy là các lớp, cái sau vẽ đè
  lên cái trước; chúng được đặt sau mọi widget neo cạnh, bất kể chúng đứng ở đâu giữa các widget con.
- `none` để nguyên hình học của widget con: dành cho thứ gì đó nổi trên phần còn lại.
- Một widget con bị ẩn không nhận dải nào, và các widget khác chiếm chỗ của nó.

Bố cục này không có thuộc tính riêng.

## Xem thêm

- [`DockLayout` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/layout/dock_layout/dock_layout.md#docklayout)
- [StackLayout](stack-layout.md), [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md),
  [GridLayout](grid-layout.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md#bố-cục)
