<!-- source: 2dc25dfcc489 -->
# PopupMenu

Một hộp menu được mở riêng, ở bất cứ đâu, trả về mục được chọn: `TMenuPopup` của Turbo Vision, thứ DOS Navigator
chạy để đưa ra các ký tự ổ đĩa trên một bảng. Nó chạy như một hộp thoại: `execute()` trả về `MenuItem` được chọn,
hoặc None khi nhấn Esc.

![Một menu bật lên có tiêu đề "Go to" với menu con Recent được mở bên cạnh](../../en/widgets/shots/popup-menu.svg)

Các mục của nó không cần lệnh: menu bật lên trả về mục, và bên gọi xử lý nó. Một mục có chỉ định lệnh sẽ bị mờ khi
không gì chạy được lệnh đó.

## Trong markup

Các mục là một `SubMenu`, được khai báo như mọi menu; menu bật lên được tạo và chạy từ Python:

```nml
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu

#: Where Go to can take a panel.
GoToMenu(SubMenu):
    text: "Go to"
    footer: "Ins add"
    MenuItem: text='~1~ /home/user'
    MenuItem: text='~2~ /etc'
    MenuItem: text='~3~ /var/log'
    MenuLine:
    SubMenu: text='~R~ecent'
        id: recent
        MenuItem: text='/srv/backup'
        MenuItem: text='/tmp'
```

## Trong Python

<!-- shot: 50x12 -->
```python
from navml.widgets.menu.popup_menu import PopupMenu
from navml.widgets.menu.sub_menu import SubMenu


def example() -> PopupMenu:
    menu = SubMenu()
    for key, path in enumerate(("/home/user", "/etc", "/var/log"), 1):
        menu.add_item(f"~{key}~ {path}")
    menu.add_line()
    recent = menu.add_submenu("~R~ecent")
    recent.add_item("/srv/backup")
    recent.add_item("/tmp")
    # The box's corner at 4, 1; Recent (entry 4) opened, its first entry selected.
    return PopupMenu(menu, 4, 1, title="Go to", submenu=(4, 0))
```

Hãy chạy nó từ một tác vụ (task) mà trình xử lý khởi động, không bao giờ await bên trong trình xử lý, và đọc câu trả
lời:

```python
from navml.widgets.menu.popup_menu import PopupMenu


async def go_to(app, menu, panel) -> None:
    popup = PopupMenu(menu, 4, 1, title="Go to", keys=("insert",))
    chosen = await popup.execute(app)
    if popup.pressed == "insert":
        ...                                    # Ins closed it on popup.selected
    elif chosen is not None:
        panel.path = chosen.text.split(" ", 1)[-1]
```

## Thuộc tính

Tất cả đều là của hàm khởi tạo: `PopupMenu(menu, x, y, *, ...)`.

| Đối số | Mặc định | Ý nghĩa |
|---|---|---|
| `menu` | một `SubMenu` trống | Các mục. |
| `x`, `y` | `0`, `0` | Góc trên bên trái của hộp trên màn hình; được dời trở lại màn hình nếu không vừa. |
| `current` | `-1` | Mục được chọn khi nó mở; -1 cho mục đầu tiên có thể chọn. |
| `title`, `footer` | `""` | Các chú thích trên khung trên cùng và dưới cùng của hộp. |
| `behind` | `None` | Widget mà góc nhìn của nó quyết định lệnh của một mục có được bật hay không. |
| `keys` | `()` | Các phím đóng hộp trên mục đang được chọn; `pressed` cho biết phím nào, `selected` cho biết ở đâu. |
| `buttons` | `("left",)` | Các nút chuột dùng để chọn; một menu ngữ cảnh thêm `"right"`. |
| `submenu` | `None` | `(index, current)`: một menu con của hộp đầu tiên được mở ngay, và mục của nó được chọn. |
| `hints` | `()` | Nội dung thanh phím khi nó đang mở, dưới dạng các cặp `(label, caption)`. |
| `help_topic` | `""` | Những gì F1 hiển thị khi mục được chọn không chỉ định chủ đề nào. |

Sau khi nó đóng, `selected` là chỉ số của mục đã được chọn và `pressed` là phím trong `keys` đã đóng nó, hoặc None.
Một hộp cao hơn màn hình bị cắt cho vừa và sẽ cuộn.

## Phím

| Phím | Tác dụng |
|---|---|
| Up, Down, Home, End | Di chuyển, bỏ qua các đường phân cách và quay vòng |
| PgUp, PgDn | Một chiều cao của hộp, khi hộp cuộn |
| Enter, chữ cái được đánh dấu | Chọn; một menu con mở ra bên cạnh mục của nó |
| Right, Left | Mở menu con đang được chọn; đóng hộp trên cùng |
| Esc | Đóng hộp trên cùng; hộp cuối cùng trả về None |
| F1 | Trợ giúp: `help_topic` của mục đang được chọn |

Một cú nhấp chọn mục mà nút chuột được nhả ra trên đó; nhấn chuột bên ngoài mọi hộp sẽ đóng menu bật lên.

## Xem thêm

- [`PopupMenu` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/menu/popup_menu/popup_menu.md#popupmenu)
- [MenuBox](menu-box.md), [ContextMenu](context-menu.md), [MenuBar](menu-bar.md)
- [Cửa sổ và menu](../10-windows-and-menus.md)
