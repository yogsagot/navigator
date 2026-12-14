<!-- source: b17231b80132 -->
# Label

Một chú thích thuộc về điều khiển bên cạnh nó: `TLabel` của Turbo Vision. Chữ cái được đánh dấu của nó, hoặc một cú
nhấp vào nó, đưa bàn phím vào điều khiển mà `link` của nó chỉ định, và nó sáng lên khi điều khiển đó giữ bàn phím.

![Hai nhãn bên cạnh hai dòng nhập trong một hộp thoại](../../en/widgets/shots/label.svg)

## Trong markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` nhận một `id` trong cùng tài liệu. Một chú thích và dòng của nó đặt cạnh nhau phổ biến đến mức có widget riêng:
[Field](field.md).

## Trong Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Thuộc tính

| Thuộc tính | Mặc định | Ý nghĩa |
|---|---|---|
| `text` | `""` | Chú thích, với một đoạn `~A~` đánh dấu chữ cái đi đến nó. |
| `align` | `"left"` | `left`, `center` hoặc `right`. |
| `link` | `None` | Điều khiển mà chú thích này thuộc về; trong markup, một `id` trong cùng tài liệu. |

## Phím

| Phím | Tác dụng |
|---|---|
| Alt+chữ cái | Đưa bàn phím vào điều khiển được liên kết, chữ cái là chữ được `~` đánh dấu |

Một cú nhấp vào nhãn cũng làm như vậy. Bản thân nhãn không bao giờ nhận bàn phím.

## Xem thêm

- [`Label` trong tài liệu tham khảo thư viện](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Hộp thoại và điều khiển](../09-dialogs-and-controls.md)
