<!-- source: 9c2100ae9b4a -->
# Tooltip

Hộp mà `tooltip` của một widget được hiển thị trong đó: navkit hiện một hộp như vậy cạnh con trỏ chuột khi chuột dừng
trên một widget có chú giải, và gỡ nó đi ở lần nhập tiếp theo. Shift+F11 hiển thị chú giải của nơi bàn phím đang ở,
dành cho terminal không báo con trỏ chuột đứng yên và cho người không dùng đến chuột. Bạn cung cấp văn bản; ứng dụng
tạo hộp.

![Một hộp thoại với hộp kiểm thứ hai đang có tiêu điểm, chú giải của nó hiện bên dưới](../../en/widgets/shots/tooltip.svg)

## Trong markup

`tooltip` là một thuộc tính của mọi widget, nên nó chỉ là một dòng ở bất cứ đâu widget được khai báo:

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: Copy's options, each explained by a tooltip.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 9
    title: "Copy"
    buttons: "ok"

    CheckBoxes:
        x: 3
        y: 2
        width: 34
        height: 2
        items: ["~K~eep dates", "Copy ~a~ccess rights"]
        tooltips: ["The copy gets the original's times", "Owner, group and mode as the original's"]
        tooltip: "How the copies are made"
```

Một cluster nhận mỗi mục một chú giải (`tooltips`); một mục không có chú giải sẽ hiển thị `tooltip` riêng của cluster.
Một widget không có chú giải sẽ hiển thị điều mà tổ tiên gần nhất có chú giải nói.

## Trong Python

<!-- shot: 60x11 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="ok", modal_width=40, modal_height=9)
    options = CheckBoxes(parent=dialog, x=3, y=2, width=34, height=2,
                         items=["~K~eep dates", "Copy ~a~ccess rights"])
    options.tooltips = ["The copy gets the original's times", "Owner, group and mode as the original's"]
    options.tooltip = "How the copies are made"
    return dialog
```

Hình là Shift+F11 được nhấn trên hộp kiểm thứ hai: `app.show_focus_tooltip()` làm điều tương tự từ mã. Một widget vẽ
nhiều thứ sẽ trả lời theo vị trí, bằng cách ghi đè `tooltip_at(x, y)`, và cho biết bàn phím đang ở đâu giữa chúng
bằng `tooltip_anchor()`:

```python
from navkit.widget import Widget


class Ruler(Widget):
    def tooltip_at(self, x: int, y: int) -> str:
        return f"Column {x + 1}"

    def tooltip_anchor(self) -> tuple[int, int]:
        return (0, 0)
```

## Phím trong chú giải

Một chuỗi thường được hiển thị nguyên như nó là, kể cả dấu ngã, nên một đường dẫn không bao giờ cần thoát ký tự. Để
làm nổi một phím bằng màu `key` của chú giải, hãy dựng văn bản bằng `with_keys`, hàm này biến nó thành `Markup`:

```python
from navkit.tooltip import lines, plain, with_keys

text = with_keys("Close the window", "Ctrl-F4")
assert plain(text) == "Close the window (Ctrl-F4)"
both = lines(text, "Nothing to close")      # a line each
assert plain(both) == "Close the window (Ctrl-F4)\nNothing to close"
```

## Thuộc tính

| Trên mọi widget | Ý nghĩa |
|---|---|
| `tooltip` | Điều hiển thị khi chuột dừng trên nó; `""` là không có. |
| `tooltip_passes` | Khi không có chú giải riêng, nó có để tổ tiên trả lời hay không. `False` trên thanh cuộn của một danh sách. |
| `tooltip_at(x, y)` | Chú giải tại một điểm theo tọa độ riêng của nó: `tooltip`, trừ khi bị ghi đè. |
| `tooltip_anchor()` | Bàn phím đang ở đâu trong nó, cho Shift+F11: dấu nháy nhập, nếu không thì góc. |

| Trên ứng dụng | Ý nghĩa |
|---|---|
| `tooltip_delay` | Số mili giây con trỏ chuột đứng yên trước khi hộp hiện ra. |
| `show_focus_tooltip()` | Hiển thị ngay chú giải của bàn phím; `False` nếu không có. |

Bản thân widget `Tooltip` có `text` (mỗi dòng một `\n`) và `anchor`, ô của con trỏ chuột. Nó tự đặt mình thấp hơn
một ô và lệch phải so với anchor, hoặc sang trái hay lên trên nếu không sẽ vượt quá mép, và ngắt các dòng rộng hơn màn
hình. Phần (part) `::key` của nó tô màu các phím được nêu trong `Markup`.

## Xem thêm

- [`Tooltip` trong tài liệu tham khảo thư viện](../../../reference/navkit/tooltip.md#tooltip)
- [Toast](toast.md), một hộp tự biến mất
- [Widget](widget.md), nơi `tooltip` được khai báo
