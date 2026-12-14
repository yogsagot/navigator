<!-- source: 10fdcd9cbfc8 -->
# MaskedLine

Một dòng mà các chữ số có vị trí cố định: một ngày, một giờ, một chế độ quyền của tệp. Các dấu phân cách là một phần
của dòng và không thể gõ đè lên; chỉ một chữ số được nhập vào, tại một vị trí dành cho chữ số. Bên dưới là một
[InputLine](input-line.md), nên nó đứng được ở bất cứ đâu một InputLine đứng.

![Hai MaskedLine trong một hộp thoại: một ngày và một chế độ quyền tệp dạng bát phân](../../en/widgets/shots/masked-line.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` là khuôn dạng: `9` là vị trí cho một chữ số, `A` là vị trí cho chữ `a` hoặc `p` của `am`/`pm` trong giờ 12 tiếng,
và mọi thứ khác được vẽ đúng như chính nó và được bước qua. `mask_for("%d-%m-%Y")` (trong cùng module) suy ra một mask
từ một định dạng `strftime`.

## Trong Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` là toàn bộ văn bản, kể cả các dấu phân cách. Một dòng rỗng vẫn rỗng cho đến khi một chữ số được nhập vào; sau
đó một vị trí trống là một dấu cách, nên hãy kiểm tra `value` trước khi đọc nó như một ngày.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `mask` | `""` | Khuôn dạng: `9` là vị trí của một chữ số, `A` là vị trí `am`/`pm`, mọi thứ khác là ký tự nguyên văn. |
| `base` | `10` | Những chữ số một vị trí nhận, từ `0` đến `base - 1`; tám cho chế độ quyền tệp. |
| `page_keys` | `True` | PgUp và PgDn có tăng giảm vị trí theo bước mười hay không; khi tắt, chúng được chuyển ra ngoài. |
| `value` | `""` | Văn bản, như của [InputLine](input-line.md). |

## Phím

| Phím | Tác dụng |
|---|---|
| Một chữ số | Ghi đè vị trí dưới dấu nháy nhập; dấu nháy nhập chuyển sang vị trí tiếp theo |
| `a`, `p` | Đặt vị trí `am`/`pm`, dù dấu nháy nhập đang ở đâu |
| Left, Right, Home, End | Di chuyển giữa các vị trí |
| Up, Down | Tăng giảm số dưới dấu nháy nhập theo giá trị của vị trí, có nhớ sang và quay vòng |
| PgUp, PgDn | Tăng giảm gấp mười lần như vậy |
| Delete, Backspace | Xóa trắng vị trí dưới dấu nháy nhập; Backspace sau đó lùi lại một bước |
| Alt+Down | Thả bộ chọn của nút nó xuống, trong một [DateField](date-field.md) hoặc một [TimeField](time-field.md) |

Mọi phím khác đều bị từ chối, kể cả chữ cái và dán, ngoài các phím của chính hộp thoại.

## Xem thêm

- [`MaskedLine` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
