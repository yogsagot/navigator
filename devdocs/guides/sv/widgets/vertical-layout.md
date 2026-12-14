<!-- source: 61af99a2ba22 -->
# VerticalLayout

Barn under varandra, uppifrån och ned, vart och ett lika brett som layouten. Layouten räknar ut varje barns höjd, så
dess barn tar inget `y`, `height` eller `anchors`: vart och ett ber om utrymme med stiltipsen `basis` och `grow`. En
layout ritar ingenting själv.

![En kolumn av inmatningsrader med etiketter och en rad knappar längst ned](../../en/widgets/shots/vertical-layout.svg)

## I märkspråket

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

Varje barn har en fast basis och `grow: 0` utom den tomma etiketten, som tar det som är kvar: gör dialogrutan högre
så stannar knapparna längst ned. En layout inuti en layout är hur en ruta byggs av rader och kolumner.

## I Python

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

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `spacing` | `0` | Tomma rader mellan två synliga barn. |
| `justify` | `"start"` | `start`, `center` eller `end`: var barnen hamnar när inget av dem växer och de inte fyller kolumnen. |

Varje barn bär två stiltips, som layouten läser:

| Tips | Standard | Vad det är |
|---|---|---|
| `basis` | `0` | Raderna som barnet ber om, beviljade först, i ordning. |
| `grow` | `1` | Dess vikt i det som är kvar när varje basis är beviljad; `0` håller det vid sin basis. |

Ett dolt barn får varken utrymme eller mellanrum, så att dölja ett sluter luckan. Ett barn som blir utan rader
begränsas till inga i stället för att trycka ihop dem före det.

## Se även

- [`VerticalLayout` i biblioteksreferensen](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md#layouter)
