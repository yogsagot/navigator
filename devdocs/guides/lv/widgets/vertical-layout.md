<!-- source: 61af99a2ba22 -->
# VerticalLayout

Bērni cits zem cita, no augšas uz leju, katrs tikpat plats kā izkārtojums. Izkārtojums aprēķina katra bērna augstumu, tāpēc tā bērniem nav `y`, `height` vai `anchors`: katrs pieprasa vietu ar stila norādēm `basis` un `grow`. Izkārtojums pats neko nezīmē.

![Kolonna ar ievades rindām un to uzrakstiem, apakšā pogu rinda](../../en/widgets/shots/vertical-layout.svg)

## Iezīmēšanā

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

Katram bērnam ir fiksēts `basis` un `grow: 0`, izņemot tukšo uzrakstu, kas aizņem atlikušo: padariet dialogu augstāku, un pogas paliek apakšā. Izkārtojums izkārtojumā ir veids, kā lodziņu uzbūvē no rindām un kolonnām.

## Python kodā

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `spacing` | `0` | Tukšas rindas starp diviem redzamiem bērniem. |
| `justify` | `"start"` | `start`, `center` vai `end`: kur novietojas bērni, ja neviens no tiem neaug un tie neaizpilda kolonnu. |

Katram bērnam ir divas stila norādes, ko nolasa izkārtojums:

| Norāde | Noklusējums | Kas tā ir |
|---|---|---|
| `basis` | `0` | Rindas, ko bērns pieprasa; tās piešķir vispirms, pēc kārtas. |
| `grow` | `1` | Tā svars atlikušajā, kad katrs `basis` ir piešķirts; `0` patur to pie tā `basis`. |

Paslēpts bērns nesaņem ne vietu, ne atstarpi, tāpēc tā paslēpšana aizver robu. Bērns, kam rindu nav palicis, tiek saspiests līdz nullei, nevis saspiež tos, kas ir pirms tā.

## Skatīt arī

- [`VerticalLayout` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md#izkārtojumi)
