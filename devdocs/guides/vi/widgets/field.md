<!-- source: 42c4982f6bf9 -->
# Field

Một chú thích và dòng mà nó đặt tên, đặt cạnh nhau, với một nút `▐↓▌` tùy chọn thả xuống các dòng đã gõ trước đó:
một [Label](label.md), một [InputLine](input-line.md) và một nút [History](history-list.md) trên một hàng. Đây là
cách phần lớn hộp thoại hỏi một dòng văn bản.

![Hai trường trong một hộp thoại, trường đầu có nút lịch sử](../../en/widgets/shots/field.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

Một trường cao một dòng; đừng viết `height: 1`. Các dòng gõ vào những trường có cùng một `history_id` được tất cả
các trường đó gợi ý lại; OK ghi lại dòng, Cancel thì không.

## Trong Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` đi tới dòng bên trong (`field.entry.value`) theo cả hai chiều; hãy đọc nó trong `accept()`.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `value` | `""` | Văn bản trong dòng (một bí danh của `entry.value`). |
| `label_text` | `""` | Chú thích, với một đoạn `~A~`. |
| `label_width` | `12` | Số cột chú thích chiếm trước khi dòng bắt đầu. |
| `history_id` | `""` | Lịch sử mà dòng ghi nhớ vào; đặt tên một lịch sử sẽ hiện nút `▐↓▌`, nút này chiếm ba cột. |
| `choices` | `[]` | Một danh sách cố định mà nút thả xuống thay cho lịch sử. |
| `key` | `""` | Thứ mà trường chỉnh sửa, theo tên, cho một trang gán giá trị ban đầu và thu thập các trường của nó. |

Các phần của nó có id: `caption` (`Label`), `entry` (`InputLine`) và `history` (nút).

## Phím

| Phím | Tác dụng |
|---|---|
| Alt+chữ cái | Đưa bàn phím vào dòng, chữ cái là chữ mà chú thích đánh dấu |
| Down | Thả xuống lịch sử hoặc các lựa chọn |

Mọi phím khác là của [InputLine](input-line.md).

## Xem thêm

- [`Field` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
