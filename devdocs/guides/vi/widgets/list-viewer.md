<!-- source: 5b7e60cc24ee -->
# ListViewer

Một danh sách cuộn có con trỏ, bên trong khung riêng của nó: `TListViewer` của Turbo Vision. Nó tự vẽ các hàng của
mình, nên một hàng là một giá trị bất kỳ, không bao giờ là một widget; một thanh cuộn xuất hiện trên khung bên phải
khi danh sách dài hơn số hàng của nó. [TreeView](tree-view.md), [FileList](file-list.md) và
[HistoryList](history-list.md) là những danh sách thuộc loại này.

![Một danh sách các bảng màu trong một hộp thoại, con trỏ ở "nord"](../../en/widgets/shots/list-viewer.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

#: Pick a colour scheme.
SchemeDialog(Dialog):
    modal_width: 36
    modal_height: 14
    title: "Colour scheme"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~S~chemes"
        link: schemes

    ListViewer:
        id: schemes
        framed: False
        x: 3
        y: 3
        height: 6
        anchors:
            right: 3
        items: ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]
```

Trong một hộp thoại, danh sách không có khung riêng (`framed: False`), như của DOS Navigator: khung của hộp thoại là
đủ, và thanh cuộn chiếm cột cuối. `items` và `cursor` được gán giá trị khởi đầu, không bao giờ được ràng buộc: danh
sách tự di chuyển con trỏ, và một danh sách phải được thay thế chứ không sửa tại chỗ thì mới được tính là đã thay đổi
(`schemes.items = [*schemes.items, "ember"]`).

## Trong Python

<!-- shot: 42x16 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.list_viewer import ListViewer

SCHEMES = ["default", "dark", "norton", "nord", "gruvbox", "paper", "phosphor", "sepia"]


def example() -> Dialog:
    dialog = Dialog(title="Colour scheme", modal_width=36, modal_height=14)
    schemes = ListViewer(parent=dialog, x=3, y=3, width=30, height=6, framed=False, items=SCHEMES, cursor=3)
    Label(parent=dialog, x=2, y=2, width=20, text="~S~chemes", link=schemes)
    schemes.focus()
    return dialog
```

`selected` là mục dưới con trỏ (`schemes.selected == "nord"`), hoặc `None` trong một danh sách trống.

Nội dung một hàng, các chú thích trên khung và ý nghĩa của Enter là những phương thức để ghi đè:

```python
from typing import Any

from navml.widgets.dialog.list_viewer import ListViewer


class SchemeList(ListViewer):
    def row_text(self, index: int, item: Any) -> str:
        return f" {index + 1}. {item}"       # str(item) by default

    def title_text(self) -> str:
        return "Schemes"                     # written into the top frame

    def footer_text(self) -> str:
        return f"{len(self.items)} schemes"  # written into the bottom frame

    async def choose(self) -> bool:
        """Enter, or a double click on a row: close the dialog with it."""
        self.parent.close(self.selected)
        return True
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `[]` | Những gì được liệt kê. Gán giá trị khởi đầu, không bao giờ ràng buộc; hãy thay thế nó để thay đổi. |
| `cursor` | `0` | Hàng mà con trỏ đang ở. Gán giá trị khởi đầu, không bao giờ ràng buộc. |
| `scroll` | `0` | Hàng đầu tiên được hiển thị; nó tự đi theo con trỏ. |
| `header` | `0` | Số dòng giữ lại dưới khung trên cùng, cho tiêu đề cột. |
| `framed` | `True` | Liệu danh sách có tự vẽ khung riêng hay không; khi tắt, thanh cuộn chiếm cột cuối. |
| `tooltips` | `[]` | Một chú giải cho mỗi mục, theo thứ tự của các mục. |
| `page_keys` | `True` | Liệu PgUp và PgDn có lật trang danh sách hay không; khi tắt, chúng được chuyển ra ngoài (cho một tab view). |
| `error` | `None` | Một thông báo hiển thị thay cho các hàng. |

Hàng con trỏ chỉ hiển thị khi danh sách đang có bàn phím.

## Phím

| Phím | Tác dụng |
|---|---|
| Up, Down | Hàng trước hoặc hàng sau |
| PgUp, PgDn | Lên hoặc xuống một trang |
| Home, End | Hàng đầu tiên hoặc hàng cuối cùng |
| Enter | `choose()`: không làm gì, cho đến khi một lớp con quy định |

Một cú nhấp di chuyển con trỏ và giữ nút chuột sẽ kéo con trỏ, cuộn qua các mép; nhấp đúp là `choose()`; con lăn
chuột cuộn ba hàng.

## Xem thêm

- [`ListViewer` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer)
- [TreeView](tree-view.md), [FileList](file-list.md), [HistoryList](history-list.md), [ScrollBar](scroll-bar.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
