<!-- source: 36b89890519f -->
# MaskedField

Một chú thích và một [MaskedLine](masked-line.md) đặt cạnh nhau: các chữ số ở những vị trí cố định, và không gì khác.
Hình dạng của [Field](field.md), không có nút lịch sử.

![Một trường có mặt nạ trong một hộp thoại, chứa một giờ](../../en/widgets/shots/masked-field.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## Trong Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` đi tới dòng bên trong (`field.entry.value`) theo cả hai chiều.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `value` | `""` | Văn bản trong dòng (một bí danh của `entry.value`). |
| `label_text` | `""` | Chú thích, với một đoạn `~A~`. |
| `label_width` | `12` | Số cột chú thích chiếm trước khi dòng bắt đầu. |
| `mask` | `""` | Hình dạng: `9` là vị trí của một chữ số, mọi thứ khác là ký tự cố định. |
| `base` | `10` | Một vị trí nhận những chữ số nào, từ `0` đến `base - 1`. |
| `page_keys` | `True` | PgUp và PgDn tăng giảm dòng theo bước mười, hay được chuyển ra ngoài. |
| `key` | `""` | Thứ mà trường chỉnh sửa, theo tên, cho một trang gán giá trị ban đầu và thu thập các trường của nó. |

Các phần của nó có id: `caption` (`Label`) và `entry` (`MaskedLine`).

## Phím

Alt+chữ cái đưa bàn phím vào dòng; mọi phím khác là của [MaskedLine](masked-line.md).

## Xem thêm

- [`MaskedField` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
