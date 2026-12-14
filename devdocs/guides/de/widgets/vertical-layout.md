<!-- source: 61af99a2ba22 -->
# VerticalLayout

Kinder untereinander, von oben nach unten, jedes so breit wie das Layout. Das Layout berechnet die Höhe jedes
Kindes, deshalb nehmen seine Kinder kein `y`, `height` oder `anchors`: Jedes fordert Platz mit den Style-Hinweisen
`basis` und `grow` an. Ein Layout zeichnet selbst nichts.

![Eine Spalte beschrifteter Eingabezeilen mit einer Reihe von Schaltflächen am Fuß](../../en/widgets/shots/vertical-layout.svg)

## In Markup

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

Jedes Kind hat eine feste Basis und `grow: 0`, außer dem leeren Label, das den Rest nimmt: Machen Sie den Dialog
höher, bleiben die Schaltflächen am Fuß. Ein Layout in einem Layout ist die Art, wie ein Feld aus Zeilen und Spalten
gebaut wird.

## In Python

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

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `spacing` | `0` | Leere Zeilen zwischen zwei sichtbaren Kindern. |
| `justify` | `"start"` | `start`, `center` oder `end`: wo die Kinder sitzen, wenn keines wächst und sie die Spalte nicht füllen. |

Jedes Kind trägt zwei Style-Hinweise, die das Layout liest:

| Hinweis | Standard | Bedeutung |
|---|---|---|
| `basis` | `0` | Die Zeilen, die das Kind anfordert; sie werden zuerst und der Reihe nach gewährt. |
| `grow` | `1` | Sein Gewicht am Rest, sobald jede Basis gewährt ist; `0` hält es bei seiner Basis. |

Ein verborgenes Kind bekommt weder Platz noch Abstand, sodass das Verbergen eines Kindes die Lücke schließt. Ein
Kind, für das keine Zeilen übrig bleiben, wird auf null begrenzt, statt die vor ihm zusammenzudrücken.

## Siehe auch

- [`VerticalLayout` in der Bibliotheksreferenz](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md#layouts)
