<!-- source: c5da391243bf -->
# InputLine

Kareti bor bir qator tahrirlanadigan matn: Turbo Vision ning `TInputLine` i. Odatda u muloqot oynasida turadi, koʻpincha
sarlavha va tarix tugmasini qoʻshadigan [Field](field.md) ichida.

![Muloqot oynasidagi "readme.txt" ni saqlayotgan kiritish satri](../../en/widgets/shots/input-line.svg)

## Belgilashda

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

`value` ga boshlangʻich qiymat beriladi, u hech qachon bogʻlanmaydi: vidjet uni har bir tugma bosilganda oʻzi
belgilaydi. Boshlangʻich matnni Python dan (`dialog.new_name.value = "readme.txt"`) yoki konstruktorning kalit soʻzli
argumenti sifatida bering.

## Python da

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

Matnni `accept()` dan yoki muloqot oynasi javob bergandan keyin qaytarib oʻqing: `name.value`.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `value` | `""` | Matn. Boshlangʻich qiymat beriladi, hech qachon bogʻlanmaydi. |
| `max_length` | `0` | U qabul qiladigan eng uzun matn; `0` -- cheklovsiz. |
| `password` | `False` | Har bir belgini `*` qilib koʻrsatadi va undan hech narsa nusxalamaydi. |

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Left, Right, Home, End | Karetni suradi; Ctrl+Left/Right -- soʻzlab; Shift bilan -- tanlaydi |
| Backspace, Delete | Belgini yoki tanlanganni oʻchiradi |
| Ctrl+Insert, Ctrl+C | Tanlanganni nusxalaydi |
| Shift+Insert, Ctrl+V | Joylaydi |
| Down | Satrda tarix boʻlsa, uni ochadi |

Bosish karetni koʻrsatkich ostiga qoʻyadi, sudrash tanlaydi, ikki marta bosish esa soʻzni tanlaydi.

## Shuningdek qarang

- [`InputLine` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
