<!-- source: b17231b80132 -->
# Label

Yonidagi boshqaruv elementiga tegishli sarlavha: Turbo Vision dagi `TLabel`. Uning belgilangan harfi yoki unga
bosish klaviaturani `link` koʻrsatgan boshqaruv elementiga oʻtkazadi, oʻsha element klaviaturani ushlab turganda esa
yorliq yorishadi.

![Muloqot oynasida ikki kiritish satri yonidagi ikki yorliq](../../en/widgets/shots/label.svg)

## Belgilashda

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

`link` oʻsha hujjatdagi `id` ni oladi. Sarlavha va uning satri yonma-yon turishi shunchalik koʻp uchraydiki, buning
oʻz vidjeti bor: [Field](field.md).

## Python da

<!-- shot: 46x12 -->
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

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `text` | `""` | Sarlavha; bitta `~A~` boʻlagi unga yetib boradigan harfni belgilaydi. |
| `align` | `"left"` | `left`, `center` yoki `right`. |
| `link` | `None` | Bu sarlavha tegishli boshqaruv elementi; belgilashda -- oʻsha hujjatdagi `id`. |

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| Alt+harf | Klaviaturani bogʻlangan boshqaruv elementiga oʻtkazadi; harf -- `~` belgilagan harf |

Yorliqqa bosish ham shuni qiladi. Yorliqning oʻzi hech qachon klaviaturani olmaydi.

## Shuningdek qarang

- [`Label` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
