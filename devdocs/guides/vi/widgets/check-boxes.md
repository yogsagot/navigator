<!-- source: ab11515117ab -->
# CheckBoxes

Một cột các hộp bật/tắt độc lập: `TCheckBoxes` của Turbo Vision. `value` của nó là một số duy nhất, mỗi mục một bit,
nên ba hộp được đánh dấu ở hộp đầu và hộp cuối sẽ đọc là `0b101`. Đây là một [Cluster](cluster.md), giống như
[RadioButtons](radio-buttons.md).

![Ba hộp kiểm trong một hộp thoại, hộp đầu và hộp cuối được đánh dấu, hộp giữa ở trạng thái lẫn lộn](../../en/widgets/shots/check-boxes.svg)

## Trong markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Đặt sẵn các dấu tích từ Python, dưới dạng một số: `dialog.options.value = 0b101`.

## Trong Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Đọc lại theo bit hoặc theo chú thích:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` hiển thị một hộp là `[?]`, không bật cũng không tắt: một hộp thoại áp lên nhiều thứ không thống nhất với nhau.
Bit như vậy là tắt trong `value`. Một lần nhấn chuyển nó sang bật; một bit trong `tristate` có thể quay lại `[?]` lần
nữa.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `items` | `[]` | Các chú thích, mỗi chú thích có thể có một chữ cái `~A~`. |
| `value` | `0` | Các hộp được đánh dấu, bit *i* cho mục *i*. |
| `mixed` | `0` | Các hộp hiển thị là `[?]`. |
| `tristate` | `0` | Các hộp mà một lần nhấn có thể đưa về lại `[?]`. |
| `sel` | `0` | Mục mà bàn phím đang đứng; di chuyển nó không đánh dấu gì cả. |
| `enable_mask` | `-1` | Các mục có thể thay đổi, mỗi mục một bit; bit bị xóa làm mục đó mờ đi. |
| `tooltips` | `[]` | Chú giải của từng mục, song song với `items`. |
| `checked` | | Các chú thích được đánh dấu, không có dấu `~` (chỉ đọc). |

Số hàng nhiều hơn mức `height` chứa được sẽ tiếp tục sang cột khác. Các dấu theo `--marks` của ứng dụng (`[X]`,
`[■]`...), hoặc theo thuộc tính style `look`.

## Phím

| Phím | Tác dụng |
|---|---|
| Up, Down, Home, End | Di chuyển giữa các mục |
| Left, Right | Sang cột tiếp theo, khi có nhiều cột |
| Space | Đánh dấu hoặc bỏ đánh dấu mục |
| Alt+chữ cái, chữ cái | Đánh dấu hoặc bỏ đánh dấu mục có chú thích đánh dấu chữ cái đó |

Một lần nhấp sẽ đánh dấu mục dưới con trỏ chuột.

## Xem thêm

- [`CheckBoxes` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
