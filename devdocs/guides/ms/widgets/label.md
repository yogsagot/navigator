<!-- source: b17231b80132 -->
# Label

Kapsyen yang menjadi milik kawalan di sebelahnya: `TLabel` Turbo Vision. Huruf bertandanya, atau klik padanya, meletakkan papan kekunci dalam kawalan yang dinamakan oleh `link` miliknya, dan ia menyala selagi kawalan itu memegang papan kekunci.

![Dua label di sebelah dua baris input dalam kotak dialog](../../en/widgets/shots/label.svg)

## Dalam penanda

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

`link` menerima sebuah `id` daripada dokumen yang sama. Kapsyen dan barisnya bersebelahan cukup lazim sehingga mempunyai widget sendiri: [Field](field.md).

## Dalam Python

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `text` | `""` | Kapsyen, dengan satu larian `~A~` yang menandakan huruf yang mencapainya. |
| `align` | `"left"` | `left`, `center` atau `right`. |
| `link` | `None` | Kawalan pemilik kapsyen ini; dalam penanda, sebuah `id` daripada dokumen yang sama. |

## Kekunci

| Kekunci | Fungsinya |
|---|---|
| Alt+huruf | Meletakkan papan kekunci dalam kawalan yang dipautkan, hurufnya ialah huruf yang ditandakan oleh `~` |

Klik pada label melakukan perkara yang sama. Label itu sendiri tidak pernah mengambil papan kekunci.

## Lihat juga

- [`Label` dalam rujukan pustaka](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md)
