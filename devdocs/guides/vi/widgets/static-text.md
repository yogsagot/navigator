<!-- source: ca0c83f4b971 -->
# StaticText

Một khối văn bản tự xuống dòng và không bao giờ nhận bàn phím: `TStaticText` của Turbo Vision. Lời của chính hộp thoại
được đặt trong đó. Một chú thích thuộc về một điều khiển và đưa tiêu điểm tới điều khiển đó thì lại là một
[Label](label.md).

![Văn bản tĩnh trong một hộp thoại: một đoạn văn tự xuống dòng và một dòng căn giữa](../../en/widgets/shots/static-text.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Say what the program is.
AboutDialog(Dialog):
    modal_width: 46
    modal_height: 12
    title: "About"
    buttons: "ok"

    StaticText:
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        wrap: True
        text: "A two-panel file manager for POSIX terminals, in the manner of DOS Navigator."

    StaticText:
        x: 2
        y: 6
        anchors:
            right: 2
        align: "center"
        links: True
        text: "https://github.com/yogsagot/navigator"
```

`StaticText` cao một hàng trừ khi nói khác đi: hãy cho nó một `height` với văn bản tự xuống dòng.

## Trong Python

<!-- shot: 52x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="About", buttons="ok", modal_width=46, modal_height=12)
    StaticText(parent=dialog, x=2, y=2, width=42, height=3, wrap=True,
               text="A two-panel file manager for POSIX terminals, in the manner of DOS Navigator.")
    StaticText(parent=dialog, x=2, y=6, width=42, align="center", links=True,
               text="https://github.com/yogsagot/navigator")
    return dialog
```

Đổi điều nó nói bằng cách gán `text`; nó sẽ vẽ lại.

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `text` | `""` | Văn bản. Nó có thể chứa ký tự xuống dòng và một đoạn `~A~`, được vẽ bằng màu phím tắt. |
| `align` | `"left"` | `left`, `center` hoặc `right`, cho từng dòng riêng biệt. |
| `wrap` | `False` | Ngắt một dòng dài hơn widget sang dòng kế tiếp; khi tắt, dòng bị cắt bớt. |
| `links` | `False` | Viết một địa chỉ `http://` hoặc `https://` trong văn bản thành siêu liên kết mà terminal có thể mở. |

## Xem thêm

- [`StaticText` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/static_text/static_text.md#statictext)
- [Label](label.md), [Button](button.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
