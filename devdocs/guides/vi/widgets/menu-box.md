<!-- source: ca7062c22550 -->
# MenuBox

Một menu đang mở: một cột các mục có khung với một mục được chọn, được vẽ như `TMenuBox.Draw` của Turbo Vision vẽ nó.
Một [MenuBar](menu-bar.md) thả một hộp như vậy xuống dưới chú thích của nó và một [PopupMenu](popup-menu.md) mở một
hộp ở bất cứ đâu; `MenuBox` là thứ chúng vẽ, và nó không tự nhận phím nào.

![Một hộp menu có tiêu đề "Edit", mục thứ hai được chọn và một mục bị mờ](../../en/widgets/shots/menu-box.svg)

Một ứng dụng hiếm khi tự tạo một hộp: nó viết [SubMenu](menu-bar.md#submenu-menuitem-và-menuline) và để một thanh
menu hoặc một menu bật lên mở nó. Hãy tạo trực tiếp một hộp để vẽ một menu không nhận bàn phím, chẳng hạn một bản xem
trước.

## Trong markup

Những gì một hộp hiển thị là các mục của một `SubMenu`; bản thân hộp được tạo bởi bên mở nó:

```nml
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: The entries an Edit box shows.
EditMenu(SubMenu):
    text: "~E~dit"
    MenuItem: text='Cu~t~', command=ClipboardCut
    MenuItem: text='~C~opy', command=ClipboardCopy
    MenuItem: text='~P~aste', command=ClipboardPaste
```

## Trong Python

<!-- shot: 32x10 -->
```python
from navml.widgets.dialog.commands import ClipboardCopy, ClipboardCut, ClipboardPaste, SelectAll
from navml.widgets.menu.menu_box import MenuBox
from navml.widgets.menu.sub_menu import SubMenu


def example() -> MenuBox:
    menu = SubMenu(text="~E~dit")
    menu.add_item("Cu~t~", ClipboardCut, key="Shift-Del")
    menu.add_item("~C~opy", ClipboardCopy, key="Ctrl-Ins")
    menu.add_item("~P~aste", ClipboardPaste, key="Shift-Ins").disabled = True
    menu.add_line()
    menu.add_item("Select ~a~ll", SelectAll)
    box = MenuBox(menu, title="Edit")
    width, height = MenuBox.measure(menu, title="Edit")
    box.pin_rect(2, 1, width, height)    # a box keeps the size it is opened with
    box.current = 1
    return box
```

`MenuBox.measure(menu)` là `(width, height)` mà một hộp cho *menu* chiếm: mục rộng nhất cộng sáu, phím của nó và hai
khoảng trắng, không bao giờ dưới mười; mỗi mục một hàng và hai hàng cho khung. Một hộp được mở thấp hơn thế sẽ cuộn,
với `▲` và `▼` trên khung ở những chỗ có mục bị ẩn.

## Thuộc tính

| Tên | Mặc định | Ý nghĩa |
|---|---|---|
| `menu` | `None` | `SubMenu` được hiển thị; đối số đầu tiên của hàm khởi tạo. |
| `current` | `-1` | Mục được chọn, một chỉ số trong `entries()`; -1 nếu không có. |
| `title` | `""` | Một chú thích căn giữa trên khung trên cùng; hộp nới rộng để chứa nó. |
| `footer` | `""` | Một chú thích căn giữa trên khung dưới cùng. |
| `behind` | `None` | Widget mà góc nhìn của nó quyết định những mục nào được bật. |
| `shadow` | `True` | Nó đổ bóng kiểu Turbo Vision. |

Một mục bị mờ khi nó `disabled` hoặc khi không gì chạy được lệnh của nó từ `behind`; một công tắc đang bật được đánh
dấu `√`. Các phần (part) của nó cho bảng định kiểu: `MenuBox::item` và `MenuBox::hotkey`, mỗi phần có `:selected` và
`:disabled`.

## Phím

Không có: thanh menu hoặc menu bật lên đã mở nó sẽ di chuyển `current` và chọn. `step(delta)`, `move(delta)` và
`page(delta)` là cách chúng di chuyển nó, bỏ qua các đường phân cách.

## Xem thêm

- [`MenuBox` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/menu/menu_box/menu_box.md#menubox)
- [MenuBar](menu-bar.md), [PopupMenu](popup-menu.md), [ContextMenu](context-menu.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
