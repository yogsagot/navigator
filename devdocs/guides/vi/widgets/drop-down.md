<!-- source: ea6e78e6edaf -->
# DropDown

Hộp mà một nút thả xuống trên một dòng của hộp thoại: có khung, đổ bóng, đặt đè lên hộp thoại như một hộp modal, và
được gỡ đi bằng Esc, bằng một lựa chọn hoặc bằng một cú nhấp ra ngoài nó. Đây không phải là widget bạn đặt vào, mà là
lớp cơ sở chung của ba danh sách thả xuống trong thư viện -- [HistoryList](history-list.md) (một danh sách), `Calendar`
của [DateButton](date-button.md) (một tháng) và `TimePicker` của [TimeButton](time-button.md) (một mặt đồng hồ) --
và là lớp cơ sở cho danh sách thả xuống của riêng bạn.

![Một trường lựa chọn với danh sách người dùng được thả xuống trên hộp thoại](../../en/widgets/shots/drop-down.svg)

## Trong markup

Một danh sách thả xuống không bao giờ được khai báo: chỉ nút thả nó xuống mới được khai báo. Ở đây `▐↓▌` của một
[ChoiceField](choice-field.md) thả xuống một `HistoryList` gồm các `choices` của nó:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## Trong Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` thả nó xuống từ mã, như một phím hoặc một cú nhấp trên dòng.

## Danh sách thả xuống của riêng bạn

Trộn `DropDown` vào sau lớp view của nó, đặt nó bằng `pin_rect` theo tọa độ màn hình và giao nó cho `overlay` của
ứng dụng. `close()` gỡ nó đi:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `close_on_outside_click` | `True` | Liệu một cú nhấp bên ngoài có đóng nó hay không, như Esc. |
| `shadow` | `True` | Đổ bóng như một cửa sổ (một thuộc tính lớp). |

Nó là modal ngay từ đầu: bàn phím ở lại trong nó cho đến khi nó đóng.

## Phím

| Phím | Tác dụng |
|---|---|
| Esc | Đóng nó, không chọn gì |
| Enter, nhấp đúp | Chọn (`choose()` riêng của view) |

Các phím riêng của view được ưu tiên: một `HistoryList` di chuyển bằng các phím mũi tên và tìm kiếm khi bạn gõ.

## Xem thêm

- [`DropDown` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
