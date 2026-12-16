<!-- source: c5da391243bf -->
# InputLine

Курсортой, засварлаж болох нэг мөр текст: Turbo Vision-ий `TInputLine`. Ихэвчлэн харилцах цонхонд, ихэнхдээ бичвэр ба түүхийн товч нэмдэг [Field](field.md) дотор байрладаг.

![Харилцах цонх доторх "readme.txt" агуулсан оруулах мөр](../../en/widgets/shots/input-line.svg)

## Тэмдэглэгээнд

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

`value`-г анхны утгаар өгдөг, хэзээ ч холбодоггүй: виджет товч дарах бүрт түүнд утга онооно. Эхлэх текстийг Python-оос (`dialog.new_name.value = "readme.txt"`) эсвэл байгуулагчийн түлхүүр үгээр өгнө үү.

## Python-д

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

Текстийг `accept()`-ээс эсвэл харилцах цонх хариу буцаасны дараа буцааж уншина: `name.value`.

## Шинж чанарууд

| Шинж чанар | Анхдагч утга | Юу вэ |
|---|---|---|
| `value` | `""` | Текст. Анхны утгаар өгдөг, хэзээ ч холбодоггүй. |
| `max_length` | `0` | Хүлээн авах хамгийн урт текст; `0` бол хязгааргүй. |
| `password` | `False` | Тэмдэгт бүрийг `*` болгон харуулж, түүнээс юу ч хуулахгүй. |

## Товчнууд

| Товч | Юу хийдэг |
|---|---|
| Left, Right, Home, End | Курсорыг зөөнө; Ctrl+Left/Right үгээр; Shift-тэй бол сонгоно |
| Backspace, Delete | Тэмдэгт эсвэл сонголтыг устгана |
| Ctrl+Insert, Ctrl+C | Сонголтыг хуулна |
| Shift+Insert, Ctrl+V | Буулгана |
| Down | Мөр түүхтэй бол түүхийг унжуулна |

Дарахад курсор хулганы заагчийн доор очиж, чирэхэд сонгож, давхар дарахад үг сонгогдоно.

## Мөн үзнэ үү

- [Сангийн лавлах дахь `InputLine`](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Харилцах цонх ба удирдлагын элементүүд](../09-dialogs-and-controls.md)
