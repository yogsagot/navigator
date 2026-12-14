<!-- source: 1cf80c3f3072 -->
# Dialog

Một hộp modal có khung, nằm giữa màn hình, có một hàng nút và một câu trả lời: `TDialog` của Turbo Vision. Mọi điều
khiển khác trong phòng trưng bày này thường nằm trong một hộp thoại. Một hộp thoại là một [Modal](modal.md) có nút.

![Một hộp thoại hỏi có xóa một tệp không, với Yes và No](../../en/widgets/shots/dialog.svg)

## Trong markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## Trong Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Chạy và đọc câu trả lời

`execute(app)` hiển thị hộp thoại và trả lời khi nó đóng. Một trình xử lý không bao giờ chờ (await) nó: trình xử lý
khởi động một tác vụ chờ nó, nếu không vòng lặp khung hình sẽ bị khóa chết (deadlock).

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

Câu trả lời phụ thuộc vào hàng nút; OK trả lời bất cứ gì `accept()` trả về:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `title` | `""` | Chú thích trên cạnh trên. |
| `buttons` | `"ok-cancel"` | Hàng nút: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` hoặc `none`. |
| `prompt` | `""` | Một dòng văn bản phía trên các nút. |
| `modal_width`, `modal_height` | `50`, `10` | Kích thước nó yêu cầu; nó được căn giữa. |
| `first_focus` | `None` | Điều khiển mà bàn phím tới trước tiên. |
| `help_topic` | `""` | Những gì F1 hiển thị khi bàn phím đang ở trong hộp thoại. |
| `closable` | `True` | Góc `[■]` có được vẽ và đóng hộp thoại hay không. |
| `close_on_outside_click` | `False` | Một cú nhấp bên ngoài có hủy hộp thoại như Esc hay không. |
| `buttons_row` | của chính nó | Các nút riêng của hộp thoại, đứng cuối trong thứ tự Tab; liệt kê nút của bạn với `buttons: "none"`. |

| Câu trả lời | Hàng nút |
|---|---|
| `accept()` / `None` | OK / Cancel hoặc Esc |
| `True` / `False` / `None` | Yes / No / Cancel hoặc Esc |

## Phím

| Phím | Tác dụng |
|---|---|
| Tab, Shift+Tab | Điều khiển kế tiếp hoặc trước đó; các nút của hộp thoại đứng cuối |
| Alt+chữ cái | Điều khiển có chú thích đánh dấu chữ cái đó bằng `~` |
| Enter | Nút mặc định (OK, Yes) |
| Esc | Hủy: hộp thoại trả lời `None` |

## Xem thêm

- [`Dialog` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
