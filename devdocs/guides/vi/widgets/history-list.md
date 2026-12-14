<!-- source: 712ab3f62a2c -->
# HistoryList

Danh sách các dòng đã gõ trước đó, được nút `▐↓▌` bên cạnh thả xuống đè lên một dòng nhập: `THistory` và
`THistoryWindow` của Turbo Vision. Bạn đặt nút, một `History`; danh sách, một `HistoryList`, là thứ nút mở ra. Mọi nút
đặt tên cùng một `history_id` dùng chung một danh sách, được giữ trong cơ sở dữ liệu giữa các phiên.

![Một hộp thoại "Find" với lịch sử thả xuống đè lên dòng, con trỏ ở mục thứ hai](../../en/widgets/shots/history-list.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Nút đứng ngay sau dòng của nó và đặt tên dòng bằng `link`. Một [Field](field.md) là chú thích, dòng và nút này gộp
làm một: `history_id: "find"` trên một trường là đủ.

## Trong Python

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY` là kho mà mọi nút dùng: `add(id, text)` đặt một dòng lên đầu (một danh sách giữ hai mươi dòng, mới nhất
trước), `entries(id)` đọc lại một danh sách, `remove` và `clear` xóa đi. Danh sách trong hình được thả xuống bằng
`History.open()`, như Down trong dòng làm. Nó ghi lại `on_key` của chính dòng trước, nên danh sách mở ra ở mục thứ
hai, mục trước đó.

Không cần làm gì thêm để ghi nhớ những gì đã gõ: chấp nhận hộp thoại sẽ ghi lại mọi dòng có lịch sử, còn hủy nó thì
không ghi gì. Gọi `button.record()` để tự làm việc đó.

### Thay vào đó, một danh sách cố định

Một nút được cho `choices` sẽ thả xuống các mục đó thay cho lịch sử: một danh sách mà chương trình đưa vào, chẳng hạn
những người dùng có thể được giao một tệp. Nó không ghi lại gì, mở ra ở mục mà dòng đang chứa, và gõ phím sẽ tìm
trong nó.

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Thuộc tính

`History`, nút:

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md) mà nút ghi nhớ và thay thế văn bản. |
| `history_id` | `""` | Danh sách nào; mọi nút đặt tên cùng một id dùng chung nó. |
| `choices` | `[]` | Một danh sách cố định để thả xuống thay cho lịch sử, khi không rỗng. |

`store` là `HistoryStore` mà nút đọc, là `HISTORY` trừ khi chương trình đưa vào một kho khác. `HistoryList` mà nút
thả xuống là một [ListViewer](list-viewer.md) rộng hơn dòng một cột ở mỗi bên và cao tám dòng, bị cắt theo hộp
thoại.

## Sự kiện và phím

| Phím | Tác dụng |
|---|---|
| Down trong dòng, hoặc nhấp vào `▐↓▌` | Ghi lại dòng và thả xuống danh sách |
| Enter, nhấp đúp | Đặt mục vào dòng, chọn toàn bộ, để gõ phím sẽ thay thế nó |
| Esc | Đóng danh sách; dòng giữ nguyên như cũ |
| Del | Xóa mục dưới con trỏ (chỉ với lịch sử) |
| Gõ phím | Tìm trong danh sách `choices`: mục đầu tiên bắt đầu như vậy |

## Xem thêm

- [`History` và `HistoryList` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Cơ sở dữ liệu](../12-database.md)
