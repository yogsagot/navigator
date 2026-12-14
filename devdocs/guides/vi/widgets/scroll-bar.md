<!-- source: ced21dbcbf18 -->
# ScrollBar

Một thanh có mũi tên ở mỗi đầu và một con trượt cho biết một khung nhìn đang nằm ở đâu trong một thứ dài hơn chính
nó: `TScrollBar` của Turbo Vision. Nó là một phương tiện cho chuột và không bao giờ nhận bàn phím; khung nhìn bên
cạnh nó giữ các phím. Một [ListViewer](list-viewer.md) đã có sẵn một thanh cuộn; trang này dành cho khung nhìn của
riêng bạn.

![Một thanh cuộn dọc và một thanh cuộn ngang trong một hộp thoại](../../en/widgets/shots/scroll-bar.svg)

## Trong markup

**Thanh cuộn phát ra sự kiện thay vì tự di chuyển.** Một cú nhấp, một lần kéo hoặc con lăn chuột phát ra một
`ScrollEvent` mang giá trị được yêu cầu; widget sở hữu quyết định, và di chuyển thanh (cùng khung nhìn của nó) bằng
cách đặt `value`:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar

#: A page of a long text, and the bar beside it.
PageDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Page"

    ScrollBar:
        id: bar
        y: 1
        width: 1
        height: 7
        anchors:
            right: 1
        maximum: 100
        page: 10
        on_scroll: bar.value = event.value
```

Một `value` được ràng buộc (`value: parent.top`) là dạng thường gặp: khi đó trình xử lý di chuyển thứ mà nó được
ràng buộc vào.

## Trong Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.scroll_bar import ScrollBar, ScrollEvent


def example() -> Dialog:
    dialog = Dialog(title="Page", modal_width=40, modal_height=12)
    down = ScrollBar(parent=dialog, x=37, y=1, width=1, height=7, maximum=100, value=40, page=10)
    ScrollBar(parent=dialog, x=2, y=5, width=30, height=1, orientation="horizontal", maximum=100, value=75, page=10)

    async def scrolled(event: ScrollEvent) -> bool:
        down.value = event.value      # the owner decides; the bar does not move itself
        return True

    down.on_scroll = scrolled
    return dialog
```

`await bar.scroll_to(value)` yêu cầu điều tương tự từ mã: nó phát ra sự kiện, và không di chuyển gì.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `orientation` | `"vertical"` | `vertical` hoặc `horizontal`. |
| `value` | `0` | Nơi khung nhìn bắt đầu, từ 0 đến `maximum`. |
| `maximum` | `0` | `value` lớn nhất. Bằng không: không có gì để cuộn, rãnh đầy đủ và không có con trượt. |
| `page` | `1` | Một cú nhấp vào rãnh di chuyển bao xa, và con trượt được vẽ dài bao nhiêu. |
| `step` | `1` | Một cú nhấp vào mũi tên di chuyển bao xa. |

| Thuộc tính style | Mặc định | Ý nghĩa |
|---|---|---|
| `chars` | của terminal | Các mũi tên, rãnh và con trượt được vẽ từ những ký tự nào. |

Các phần của nó là `arrow` và `thumb`, để bảng định kiểu tô màu chúng khác với rãnh.

## Sự kiện và chuột

| Sự kiện | Mang theo | Khi nào |
|---|---|---|
| `ScrollEvent` (`on_scroll`) | `value`: nơi người dùng yêu cầu đi tới | Một cú nhấp, một lần kéo con trượt, con lăn chuột |

- Nhấn vào mũi tên thì bước theo `step`, vào rãnh thì theo `page`, và cả hai lặp lại khi giữ chuột trên phần được
  nhấn.
- Nhấn vào con trượt thì kéo nó: thanh giữ chuột cho đến khi nhả.
- Con lăn di chuyển ba bước mỗi nấc.

## Xem thêm

- [`ScrollBar` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/scroll_bar/scroll_bar.md#scrollbar)
- [ListViewer](list-viewer.md), [TreeView](tree-view.md)
- [Sự kiện, lệnh và phím](../05-events-commands-keys.md)
