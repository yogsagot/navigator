<!-- source: c5da391243bf -->
# InputLine

Một dòng văn bản có thể sửa, có dấu nháy nhập: `TInputLine` của Turbo Vision. Thường nó nằm trong một hộp thoại,
hay nằm trong một [Field](field.md), thứ thêm vào một chú thích và một nút lịch sử.

![Một dòng nhập trong một hộp thoại, chứa "readme.txt"](../../en/widgets/shots/input-line.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` được gán giá trị ban đầu, không bao giờ được ràng buộc: widget gán nó ở mỗi lần gõ phím. Hãy đưa văn bản
ban đầu từ Python (`dialog.new_name.value = "readme.txt"`) hoặc dưới dạng đối số từ khóa của hàm khởi tạo.

## Trong Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Đọc lại văn bản trong `accept()` hoặc sau khi hộp thoại trả lời: `name.value`.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `value` | `""` | Văn bản. Được gán giá trị ban đầu, không bao giờ được ràng buộc. |
| `max_length` | `0` | Văn bản dài nhất mà nó chấp nhận; `0` là không giới hạn. |
| `password` | `False` | Hiển thị mọi ký tự thành `*` và không sao chép gì từ nó. |

## Phím

| Phím | Tác dụng |
|---|---|
| Left, Right, Home, End | Di chuyển dấu nháy nhập; Ctrl+Left/Right theo từ; kèm Shift thì chọn |
| Backspace, Delete | Xóa một ký tự, hoặc vùng chọn |
| Ctrl+Insert, Ctrl+C | Sao chép vùng chọn |
| Shift+Insert, Ctrl+V | Dán |
| Down | Thả xuống lịch sử, khi dòng có lịch sử |

Một lần nhấn chuột đặt dấu nháy nhập dưới con trỏ chuột, kéo thì chọn và nhấp đúp thì chọn một từ.

## Xem thêm

- [`InputLine` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
