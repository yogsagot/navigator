<!-- source: 150e2eb92d86 -->
# Spacer

Ruang kosong: widget yang mengisi kawasannya dengan latar belakangnya dan tiada yang lain. Dalam susun atur ia
mengambil ruang yang tinggal, menolak jiran-jirannya berjauhan. Di sini ia mengekalkan *Help* di sebelah kiri sebaris
butang dan *OK* serta *Cancel* di sebelah kanan.

![Kotak dialog yang butang-butangnya berjauhan: Help di kiri, OK dan Cancel di kanan](../../en/widgets/shots/spacer.svg)

## Dalam penanda

Butang-butang meminta lebarnya (`basis`) dan tiada bahagian daripada selebihnya (`grow: 0`); spacer tidak menyatakan
apa-apa, jadi ia membesar.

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

## Sifat

Tiada sifatnya sendiri. Ia dilukis dengan latar belakang gaya yang telah diselesaikannya, jadi peraturan helaian gaya
atau `inline_style` boleh mewarnakannya; dalam susun atur ia menerima petunjuk `basis` dan `grow` seperti mana-mana
anak (`grow` ialah 1 melainkan ia menyatakan sebaliknya).

`Spacer` ditulis dalam Python sahaja: subkelas `Widget` biasa dengan `render`, tanpa separuh penanda. Ia ialah contoh
paling kecil bagi komponen yang hanya Python.

## Lihat juga

- [`Spacer` dalam rujukan pustaka](../../../reference/navml/widgets/spacer/spacer.md#spacer)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [ButtonRow](button-row.md)
- [Komponen](../08-components.md)
