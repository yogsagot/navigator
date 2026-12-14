<!-- source: 61af99a2ba22 -->
# VerticalLayout

Copii unul sub altul, de sus în jos, fiecare la fel de lat ca aranjarea (layout). Aranjarea calculează înălțimea
fiecărui copil, așa că copiii ei nu primesc `y`, `height` sau `anchors`: fiecare cere spațiu prin indicațiile de stil
`basis` și `grow`. O aranjare nu desenează nimic ea însăși.

![O coloană de linii de introducere cu etichete și un rând de butoane la bază](../../en/widgets/shots/vertical-layout.svg)

## În marcaj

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

Fiecare copil are un `basis` fix și `grow: 0`, în afară de eticheta goală, care ia ce rămâne: faceți caseta de dialog
mai înaltă, iar butoanele rămân la bază. O aranjare în interiorul unei aranjări este felul în care se construiește o
casetă din rânduri și coloane.

## În Python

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

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `spacing` | `0` | Rândurile goale dintre doi copii vizibili. |
| `justify` | `"start"` | `start`, `center` sau `end`: unde stau copiii când niciunul nu crește și nu umplu coloana. |

Fiecare copil poartă două indicații de stil, citite de aranjare:

| Indicație | Implicit | Ce este |
|---|---|---|
| `basis` | `0` | Rândurile pe care le cere copilul, acordate primele, în ordine. |
| `grow` | `1` | Ponderea lui în ce rămâne după ce fiecare `basis` a fost acordat; `0` îl ține la `basis`. |

Un copil ascuns nu primește nici spațiu, nici spațiere, așa că ascunderea unuia închide golul. Un copil rămas fără
rânduri este limitat la zero rânduri în loc să îi strângă pe cei dinaintea lui.

## Vedeți și

- [`VerticalLayout` în referința bibliotecii](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md#aranjări)
