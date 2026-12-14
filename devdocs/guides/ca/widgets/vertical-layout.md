<!-- source: 61af99a2ba22 -->
# VerticalLayout

Fills l'un sota l'altre, de dalt a baix, cadascun tan ample com la disposició. La disposició calcula l'alçada de cada
fill, de manera que els fills no prenen `y`, `height` ni `anchors`: cadascun demana espai amb les indicacions d'estil
`basis` i `grow`. Una disposició no pinta res per si mateixa.

![Una columna de línies d'entrada amb etiqueta i una fila de botons al peu](../../en/widgets/shots/vertical-layout.svg)

## En marcatge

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

Cada fill té una base fixa i `grow: 0` excepte l'etiqueta buida, que ocupa el que queda: feu el quadre de diàleg més
alt i els botons es queden al peu. Una disposició dins d'una altra és la manera de construir un quadre a partir de
files i columnes.

## En Python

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

## Propietats

| Propietat | Per defecte | Què és |
|---|---|---|
| `spacing` | `0` | Files buides entre dos fills visibles. |
| `justify` | `"start"` | `start`, `center` o `end`: on se situen els fills quan cap no creix i no omplen la columna. |

Cada fill porta dues indicacions d'estil, que llegeix la disposició:

| Indicació | Per defecte | Què és |
|---|---|---|
| `basis` | `0` | Les files que demana el fill, concedides primer, per ordre. |
| `grow` | `1` | El seu pes en el que queda un cop concedides totes les bases; `0` el manté a la seva base. |

Un fill amagat no rep espai ni separació, de manera que amagar-ne un tanca el buit. Un fill que es queda sense files
es redueix a cap en lloc d'esprémer els que té al davant.

## Vegeu també

- [`VerticalLayout` a la referència de la biblioteca](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Quadres de diàleg i controls](../09-dialogs-and-controls.md#disposicions)
