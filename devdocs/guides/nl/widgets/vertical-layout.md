<!-- source: 61af99a2ba22 -->
# VerticalLayout

Kinderen onder elkaar, van boven naar beneden, elk zo breed als de lay-out. De lay-out berekent de hoogte van elk kind, dus de kinderen krijgen geen `y`, `height` of `anchors`: elk vraagt om ruimte met de stijlhints `basis` en `grow`. Een lay-out tekent zelf niets.

![Een kolom invoerregels met labels, met onderaan een rij knoppen](../../en/widgets/shots/vertical-layout.svg)

## In opmaak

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

Elk kind heeft een vaste basis en `grow: 0`, behalve het lege label, dat neemt wat over is: maak het dialoogvenster hoger en de knoppen blijven onderaan. Een lay-out binnen een lay-out is hoe een vak uit rijen en kolommen wordt opgebouwd.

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

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `spacing` | `0` | Lege rijen tussen twee zichtbare kinderen. |
| `justify` | `"start"` | `start`, `center` of `end`: waar de kinderen staan wanneer geen van hen groeit en ze de kolom niet vullen. |

Elk kind draagt twee stijlhints, die de lay-out leest:

| Hint | Standaard | Wat het is |
|---|---|---|
| `basis` | `0` | De rijen waar het kind om vraagt, als eerste toegekend, op volgorde. |
| `grow` | `1` | Het gewicht ervan in wat over is nadat elke basis is toegekend; `0` houdt het op zijn basis. |

Een verborgen kind krijgt geen ruimte en geen tussenruimte, dus een kind verbergen sluit het gat. Een kind dat geen rijen overhoudt wordt op nul begrensd in plaats van de kinderen ervoor samen te drukken.

## Zie ook

- [`VerticalLayout` in de bibliotheekreferentie](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md#lay-outs)
