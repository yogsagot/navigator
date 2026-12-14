<!-- source: 3fe14bd186e9 -->
# TabView

Các trang nằm sau một hàng thẻ, mỗi lúc hiển thị một trang: một hộp thoại chứa nhiều nhóm cài đặt. Mỗi widget con là
một trang, và thẻ của nó mang chú thích là `title` của trang. `TabPage` là một trang không có gì hơn thế: một vùng
chứa có tiêu đề mà các điều khiển bên trong giữ id của hộp thoại.

![Một hộp thoại với ba thẻ, đang hiển thị trang General](../../en/widgets/shots/tab-view.svg)

## Trong markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Hàng đầu tiên của một trang là đường nền của các thẻ: hãy bố trí các điều khiển của nó từ `y: 1` trở xuống, như trong
một hộp thoại mà hàng đầu tiên là khung của nó. Mọi id đều thuộc về hộp thoại, bất kể nằm trên trang nào
(`dialog.temp.value`).

## Trong Python

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Bất kỳ widget nào cũng có thể là một trang: một thành phần riêng có thuộc tính `title` hoạt động tốt như một
`TabPage`. Hãy chuyển trang bằng `tabs.select(index)`, không bao giờ bằng cách gán `current`: `select` còn ẩn các
trang khác và chuyển bàn phím.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `current` | `0` | Chỉ số của trang được hiển thị. Thay đổi nó bằng `select()`. |
| `side` | `"top"` | `top`: các thẻ có khung phía trên trang; `left`: một cột thẻ bên cạnh trang; `simple`: chú thích trơn phía trên một đường kẻ. |
| `tooltips` | `[]` | Chú giải của từng thẻ, theo cùng thứ tự với các trang. |
| `joins_frame` | `False` | Liệu hai đầu của dải thẻ có nằm trên khung của widget cha, nối với khung bằng các chữ T hay không. |
| `TabPage.title` | `""` | Chú thích trên thẻ của trang. |

Thuộc tính style: `border` (`single`) cho các thẻ và đường nền; các phần (part) `::tab`, `::selected`, `::arrow` và
`::current`.

| Phương thức | Tác dụng |
|---|---|
| `select(index)` | Chỉ hiển thị trang *index* và trao bàn phím cho nó |
| `pages` | Các trang, theo thứ tự thẻ |
| `page_of(widget)` | Trang mà một widget nằm trên đó |

## Phím

| Phím | Tác dụng |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Trang tiếp theo hoặc trước đó, từ bất kỳ đâu trên một trang (cũng như Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Như trên, trừ khi điều khiển đang có bàn phím nhận chúng |
| Left, Right, Home, End | Khi bàn phím ở trên dải thẻ: một thẻ khác |
| Tab | Từ dải thẻ vào trang, tới nơi bàn phím ở lần cuối trên trang đó |

Dải thẻ đứng cuối cùng trong thứ tự Tab của hộp thoại, sau các nút của nó. Nhấp vào một thẻ sẽ chọn thẻ đó; các thẻ
không vừa sẽ cuộn giữa `←` và `→`.

## Xem thêm

- [`TabView` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
