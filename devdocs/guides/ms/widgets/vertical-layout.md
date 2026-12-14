<!-- source: 61af99a2ba22 -->
# VerticalLayout

Anak-anak satu di bawah yang lain, dari atas ke bawah, setiap satu selebar susun atur itu. Susun atur mengira tinggi setiap anak, jadi anak-anaknya tidak menerima `y`, `height` atau `anchors`: setiap satu meminta ruang dengan petunjuk gaya `basis` dan `grow`. Susun atur tidak melukis apa-apa sendiri.

![Satu lajur baris input berlabel dengan sebaris butang di kakinya](../../en/widgets/shots/vertical-layout.svg)

## Dalam penanda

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

Setiap anak mempunyai `basis` tetap dan `grow: 0` kecuali label kosong, yang mengambil baki ruang: jadikan kotak dialog lebih tinggi dan butang kekal di kaki. Susun atur di dalam susun atur ialah cara sesebuah kotak dibina daripada baris dan lajur.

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

## Sifat

| Sifat | Lalai | Maksudnya |
|---|---|---|
| `spacing` | `0` | Baris kosong antara dua anak yang kelihatan. |
| `justify` | `"start"` | `start`, `center` atau `end`: tempat anak-anak duduk apabila tiada satu pun yang membesar dan mereka tidak memenuhi lajur itu. |

Setiap anak membawa dua petunjuk gaya, yang dibaca oleh susun atur:

| Petunjuk | Lalai | Maksudnya |
|---|---|---|
| `basis` | `0` | Baris yang diminta oleh anak, diberikan dahulu, mengikut susunan. |
| `grow` | `1` | Pemberatnya dalam baki ruang setelah setiap `basis` diberikan; `0` mengekalkannya pada `basis`nya. |

Anak yang tersembunyi tidak mendapat ruang dan tiada jarak, jadi menyembunyikan satu merapatkan celahnya. Anak yang tidak tinggal baris lagi dihadkan kepada sifar baris dan bukannya menghimpit anak-anak sebelumnya.

## Lihat juga

- [`VerticalLayout` dalam rujukan pustaka](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Kotak dialog dan kawalan](../09-dialogs-and-controls.md#susun-atur)
