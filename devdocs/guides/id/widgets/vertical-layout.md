<!-- source: 61af99a2ba22 -->
# VerticalLayout

Anak-anak bersusun ke bawah, dari atas ke bawah, masing-masing selebar tata letaknya. Tata letak menghitung tinggi
setiap anak, sehingga anak-anaknya tidak diberi `y`, `height` atau `anchors`: masing-masing meminta ruang dengan
petunjuk gaya `basis` dan `grow`. Tata letak tidak menggambar apa pun sendiri.

![Satu kolom baris masukan berlabel dengan sebaris tombol di kakinya](../../en/widgets/shots/vertical-layout.svg)

## Dalam markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

#: A column of captions and lines, then a row of buttons kept at the foot.
ConnectDialog(Dialog):
    modal_width: 40
    modal_height: 12
    title: "Connect"
    buttons: "none"

    VerticalLayout:
        x: 2
        y: 1
        anchors:
            right: 2
            bottom: 1

        Label:
            text: "~H~ost"
            link: host
            style:
                basis: 1
                grow: 0

        InputLine:
            id: host
            style:
                basis: 1
                grow: 0

        Label:
            text: "~U~ser"
            link: user
            style:
                basis: 1
                grow: 0

        InputLine:
            id: user
            style:
                basis: 1
                grow: 0

        #: Nothing in it: it takes the rows left over.
        Label:

        HorizontalLayout:
            spacing: 2
            justify: "center"
            style:
                basis: 2
                grow: 0

            Button:
                text: "~C~onnect"
                default: True
                style:
                    basis: 12
                    grow: 0

            Button:
                text: "Cancel"
                style:
                    basis: 10
                    grow: 0
```

Setiap anak memiliki basis tetap dan `grow: 0` kecuali label kosong, yang mengambil sisa ruang: buatlah kotak dialog
lebih tinggi, dan tombol-tombolnya tetap di kaki. Tata letak di dalam tata letak adalah cara membangun kotak dari
baris dan kolom.

## Dalam Python

<!-- shot: 46x14 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout
from navml.widgets.layout.vertical_layout import VerticalLayout

FIXED = {"basis": 1, "grow": 0}


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=40, modal_height=12, buttons="none")
    column = VerticalLayout(parent=dialog, x=2, y=1, width=36, height=9)
    for caption, value in (("~H~ost", "example.org"), ("~U~ser", "guest")):
        line = InputLine(value=value, inline_style=FIXED)
        Label(parent=column, text=caption, link=line, inline_style=FIXED)
        column.add(line)
    Label(parent=column)                                      # grows: the rest
    buttons = HorizontalLayout(parent=column, spacing=2, justify="center",
                               inline_style={"basis": 2, "grow": 0})
    Button("~C~onnect", parent=buttons, default=True, inline_style={"basis": 12, "grow": 0})
    Button("Cancel", parent=buttons, inline_style={"basis": 10, "grow": 0})
    return dialog
```

## Properti

| Properti | Bawaan | Artinya |
|---|---|---|
| `spacing` | `0` | Baris kosong di antara dua anak yang tampak. |
| `justify` | `"start"` | `start`, `center` atau `end`: letak anak-anak ketika tidak satu pun dari mereka bertambah dan mereka tidak mengisi kolom. |

Setiap anak membawa dua petunjuk gaya, yang dibaca oleh tata letak:

| Petunjuk | Bawaan | Artinya |
|---|---|---|
| `basis` | `0` | Jumlah baris yang diminta anak itu, diberikan lebih dulu, menurut urutan. |
| `grow` | `1` | Bobotnya dalam sisa ruang setelah setiap basis diberikan; `0` menahannya pada basisnya. |

Anak yang tersembunyi tidak mendapat ruang maupun jarak, sehingga menyembunyikannya menutup celahnya. Anak yang tidak
kebagian baris dijepit menjadi nol baris alih-alih menghimpit anak-anak sebelumnya.

## Lihat juga

- [`VerticalLayout` di referensi pustaka](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Kotak dialog dan kontrol](../09-dialogs-and-controls.md#tata-letak)
