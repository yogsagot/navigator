<!-- source: 150e2eb92d86 -->
# Spacer

Ruang kosong: widget yang mengisi areanya dengan latar belakangnya dan tidak ada yang lain. Dalam sebuah tata letak ia
mengambil ruang yang tersisa, mendorong tetangga-tetangganya menjauh. Di sini ia menjaga *Help* di kiri sebaris tombol
dan *OK* serta *Cancel* di kanan.

![Kotak dialog yang tombol-tombolnya terpisah: Help di kiri, OK dan Cancel di kanan](../../en/widgets/shots/spacer.svg)

## Dalam markup

Tombol-tombol meminta lebarnya (`basis`) dan tidak meminta bagian dari sisanya (`grow: 0`); spacer tidak menyatakan
apa-apa, sehingga ia membesar.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer

#: Buttons of its own, apart.
SaveDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Save"
    buttons: "none"

    StaticText:
        x: 2
        y: 2
        width: 46
        text: "Save the changes to readme.txt?"

    HorizontalLayout:
        x: 2
        y: 4
        width: 46
        height: 2
        spacing: 1

        Button:
            text: "~H~elp"
            style:
                basis: 10
                grow: 0
        Spacer:
        Button:
            text: "~O~K"
            default: True
            style:
                basis: 10
                grow: 0
        Button:
            text: "~C~ancel"
            style:
                basis: 10
                grow: 0
```

## Dalam Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.spacer import Spacer


def example() -> Dialog:
    dialog = Dialog(title="Save", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="Save the changes to readme.txt?")
    row = HorizontalLayout(parent=dialog, x=2, y=4, width=46, height=2, spacing=1)
    for caption in ("~H~elp", None, "~O~K", "~C~ancel"):
        if caption is None:
            Spacer(parent=row)                       # grows: the room between
        else:
            button = Button(caption, parent=row, default=caption == "~O~K")
            button.merge_style({"basis": 10, "grow": 0})
    return dialog
```

## Properti

Tidak memiliki properti sendiri. Ia digambar dengan latar belakang gaya hasil resolusinya, sehingga aturan stylesheet
atau `inline_style` dapat mewarnainya; dalam sebuah tata letak ia menerima petunjuk `basis` dan `grow` seperti anak
mana pun (`grow` bernilai 1 kecuali dinyatakan lain).

`Spacer` ditulis hanya dalam Python: subkelas `Widget` biasa dengan sebuah `render`, tanpa bagian markup. Ini adalah
contoh terkecil dari komponen yang hanya berupa Python.

## Lihat juga

- [`Spacer` di referensi pustaka](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponen](../08-components.md)
