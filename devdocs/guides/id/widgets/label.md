<!-- source: b17231b80132 -->
# Label

Keterangan yang menjadi milik kontrol di sampingnya: `TLabel` milik Turbo Vision. Huruf yang ditandainya, atau klik
padanya, menempatkan papan ketik di kontrol yang disebutkan oleh `link`-nya, dan ia menyala selama kontrol itu
memegang papan ketik.

![Dua label di samping dua baris masukan dalam kotak dialog](../../en/widgets/shots/label.svg)

## Dalam markup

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

`link` menerima sebuah `id` dari dokumen yang sama. Keterangan dan barisnya yang berdampingan cukup umum sehingga
memiliki widget sendiri: [Field](field.md).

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

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `text` | `""` | Keterangannya, dengan satu potongan `~A~` yang menandai huruf yang menjangkaunya. |
| `align` | `"left"` | `left`, `center` atau `right`. |
| `link` | `None` | Kontrol pemilik keterangan ini; dalam markup, sebuah `id` dari dokumen yang sama. |

## Tombol

| Tombol | Fungsinya |
|---|---|
| Alt+huruf | Menempatkan papan ketik di kontrol yang ditautkan, hurufnya adalah yang ditandai `~` |

Klik pada label melakukan hal yang sama. Label itu sendiri tidak pernah mengambil papan ketik.

## Lihat juga

- [`Label` di referensi pustaka](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md)
