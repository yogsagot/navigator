<!-- source: c5561b764015 -->
# HorizontalLayout

Barn sida vid sida, från vänster till höger, vart och ett lika högt som layouten. Layouten räknar ut varje barns
bredd, så dess barn tar inget `x`, `width` eller `anchors`: vart och ett ber om utrymme med stiltipsen `basis` och
`grow`. En layout ritar ingenting själv.

![En sökrad: en etikett, en inmatningsrad som tar resten och en knapp](../../en/widgets/shots/horizontal-layout.svg)

## I märkspråket

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout

#: A search row: the label and the button keep their size, the input line takes the rest.
SearchDialog(Dialog):
    modal_width: 50
    modal_height: 9
    title: "Search"
    buttons: "ok-cancel"

    HorizontalLayout:
        x: 2
        y: 2
        height: 1
        spacing: 1
        anchors:
            right: 2

        Label:
            text: "~F~ind"
            link: pattern
            style:
                basis: 5
                grow: 0

        InputLine:
            id: pattern

        Button:
            text: "~N~ext"
            flat: True
            style:
                basis: 10
                grow: 0
```

Dra ut dialogrutan så växer bara inmatningsraden. Ett barn som inte säger något har `grow: 1` och delar det som är
kvar lika med sina syskon. En regel i en formatmall säger det för en hel klass på en gång:
`Dialog Button { basis: 10; grow: 0 }`.

Varje barn är lika högt som layouten. Raden är en rad hög, så knappen är `flat`, eftersom en knapps skugga behöver en
andra rad.

## I Python

<!-- shot: 56x11 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label
from navml.widgets.layout.horizontal_layout import HorizontalLayout


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=50, modal_height=9)
    row = HorizontalLayout(parent=dialog, x=2, y=2, width=46, height=1, spacing=1)
    pattern = InputLine(value="*.py")
    Label(parent=row, text="~F~ind", link=pattern, inline_style={"basis": 5, "grow": 0})
    row.add(pattern)
    Button("~N~ext", parent=row, flat=True, inline_style={"basis": 10, "grow": 0})
    return dialog
```

På en widget som redan är byggd lägger `merge_style({"basis": 10, "grow": 0})` till tipsen till det den har.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `spacing` | `0` | Tomma celler mellan två synliga barn. |
| `justify` | `"start"` | `start`, `center` eller `end`: var barnen hamnar när inget av dem växer och de inte fyller raden. |

Varje barn bär två stiltips, som layouten läser:

| Tips | Standard | Vad det är |
|---|---|---|
| `basis` | `0` | Cellerna som barnet ber om, beviljade först, i ordning. |
| `grow` | `1` | Dess vikt i det som är kvar när varje basis är beviljad; `0` håller det vid sin basis. |

Ett dolt barn får varken utrymme eller mellanrum. Att ge ett barn en ny stil eller dölja det ordnar om resten.

## Se även

- [`HorizontalLayout` i biblioteksreferensen](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md#layouter)
