<!-- source: c5561b764015 -->
# HorizontalLayout

Kinderen naast elkaar, van links naar rechts, elk zo hoog als de lay-out. De lay-out berekent de breedte van elk kind, dus de kinderen krijgen geen `x`, `width` of `anchors`: elk vraagt om ruimte met de stijlhints `basis` en `grow`. Een lay-out tekent zelf niets.

![Een zoekrij: een label, een invoerregel die de rest neemt, en een knop](../../en/widgets/shots/horizontal-layout.svg)

## In opmaak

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

Rek het dialoogvenster uit en alleen de invoerregel groeit. Een kind dat niets zegt heeft `grow: 1` en deelt wat over is gelijk met zijn broers en zussen. Een stylesheetregel zegt het in één keer voor een hele klasse: `Dialog Button { basis: 10; grow: 0 }`.

Elk kind is zo hoog als de lay-out. De rij is één hoog, dus de knop is `flat`, want de schaduw van een knop heeft een tweede rij nodig.

## In Python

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

Op een widget die al gebouwd is voegt `merge_style({"basis": 10, "grow": 0})` de hints toe aan wat hij al heeft.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `spacing` | `0` | Lege cellen tussen twee zichtbare kinderen. |
| `justify` | `"start"` | `start`, `center` of `end`: waar de kinderen staan wanneer geen van hen groeit en ze de rij niet vullen. |

Elk kind draagt twee stijlhints, die de lay-out leest:

| Hint | Standaard | Wat het is |
|---|---|---|
| `basis` | `0` | De cellen waar het kind om vraagt, als eerste toegekend, op volgorde. |
| `grow` | `1` | Het gewicht ervan in wat over is nadat elke basis is toegekend; `0` houdt het op zijn basis. |

Een verborgen kind krijgt geen ruimte en geen tussenruimte. Een kind een andere stijl geven of verbergen schikt de rest opnieuw.

## Zie ook

- [`HorizontalLayout` in de bibliotheekreferentie](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialoogvensters en besturingselementen](../09-dialogs-and-controls.md#lay-outs)
