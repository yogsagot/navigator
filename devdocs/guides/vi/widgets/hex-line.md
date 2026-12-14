<!-- source: 3ba862d1356b -->
# HexLine

Các byte của văn bản trong một dòng khác dưới dạng cặp hex, được chỉnh sửa dưới dạng hex: `THexLine` của DOS
Navigator, mà hộp *Tìm* của trình xem đặt dưới *Tìm*. Nó hiển thị và chỉnh sửa văn bản của [InputLine](input-line.md)
mà `link` của nó chỉ định; gõ vào bên nào cũng thay đổi cả hai.

![Một hộp thoại với một dòng văn bản và, bên dưới, cùng văn bản đó dưới dạng byte hex](../../en/widgets/shots/hex-line.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Search for text or bytes.
SearchDialog(Dialog):
    modal_width: 48
    modal_height: 11
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 6
        text: "~T~ext"
        link: text

    InputLine:
        id: text
        x: 9
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 6
        text: "~H~ex"
        link: bytes

    HexLine:
        id: bytes
        x: 9
        y: 4
        height: 1
        anchors:
            right: 2
        link: text
```

## Trong Python

<!-- shot: 54x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.hex_line import HexLine
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Find", modal_width=48, modal_height=11)
    text = InputLine(parent=dialog, x=9, y=2, width=37, value="Navigator")
    hexes = HexLine(parent=dialog, x=9, y=4, width=37, height=1, link=text)
    Label(parent=dialog, x=2, y=2, width=6, text="~T~ext", link=text)
    Label(parent=dialog, x=2, y=4, width=6, text="~H~ex", link=hexes)
    return dialog
```

`data` giữ các byte. Chúng là văn bản theo `encoding`, nhưng một lần sửa hex có thể tạo ra những byte không phải là
văn bản theo mã hóa đó (`FF` trong UTF-8): `data` vẫn giữ chúng, còn dòng văn bản hiện `U+FFFD` cho phần không giải
mã được. Hãy đọc `data`, không phải văn bản, khi thứ bạn cần là các byte.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `link` | `None` | `InputLine` mà văn bản của nó được hiển thị ở đây; trong markup, một `id` trong cùng tài liệu. |
| `encoding` | `"utf-8"` | Mã hóa của văn bản thành byte. |
| `data` | `b""` | Các byte, được thay thế toàn bộ sau mỗi lần sửa. |
| `cursor` | `0` | Byte mà con trỏ đang ở. |
| `low` | `False` | Con trỏ có ở nửa byte thấp hay không. |

## Phím

| Phím | Tác dụng |
|---|---|
| `0`-`9`, `A`-`F` | Đặt nửa byte cao, rồi nửa byte thấp, rồi đi tiếp; quá cuối thì một byte `00` được thêm vào trước |
| Left, Right | Đi một nửa byte |
| Backspace | Xóa byte phía trước (byte dưới con trỏ, khi đang ở nửa byte thấp của nó) |
| Delete | Xóa byte dưới con trỏ |
| Up | Điều khiển trước đó, như Shift+Tab |

Mọi phím in được khác đều bị bỏ qua. Tab, Enter và Esc thuộc về hộp thoại. Hai con trỏ theo nhau, và dòng vẫn từ trái
sang phải trên màn hình được lật gương.

## Xem thêm

- [`HexLine` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/hex_line/hex_line.md#hexline)
- [InputLine](input-line.md), [MaskedLine](masked-line.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
