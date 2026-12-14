<!-- source: c5561b764015 -->
# HorizontalLayout

Kinder nebeneinander, von links nach rechts, jedes so hoch wie das Layout. Das Layout berechnet die Breite jedes
Kindes, deshalb nehmen seine Kinder kein `x`, `width` oder `anchors`: Jedes fordert Platz mit den Style-Hinweisen
`basis` und `grow` an. Ein Layout zeichnet selbst nichts.

![Eine Suchzeile: eine Beschriftung, eine Eingabezeile, die den Rest nimmt, und eine Schaltfläche](../../en/widgets/shots/horizontal-layout.svg)

## In Markup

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

Ziehen Sie den Dialog breiter, wächst nur die Eingabezeile. Ein Kind, das nichts angibt, hat `grow: 1` und teilt
den verbleibenden Platz gleichmäßig mit seinen Geschwistern. Eine Stylesheet-Regel legt es für eine ganze Klasse auf
einmal fest: `Dialog Button { basis: 10; grow: 0 }`.

Jedes Kind ist so hoch wie das Layout. Die Zeile ist eine Zelle hoch, deshalb ist die Schaltfläche `flat`, denn der
Schatten einer Schaltfläche braucht eine zweite Zeile.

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

Bei einem bereits gebauten Widget fügt `merge_style({"basis": 10, "grow": 0})` die Hinweise zu dem hinzu, was es
schon hat.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `spacing` | `0` | Leere Zellen zwischen zwei sichtbaren Kindern. |
| `justify` | `"start"` | `start`, `center` oder `end`: wo die Kinder sitzen, wenn keines wächst und sie die Zeile nicht füllen. |

Jedes Kind trägt zwei Style-Hinweise, die das Layout liest:

| Hinweis | Standard | Bedeutung |
|---|---|---|
| `basis` | `0` | Die Zellen, die das Kind anfordert; sie werden zuerst und der Reihe nach gewährt. |
| `grow` | `1` | Sein Gewicht am Rest, sobald jede Basis gewährt ist; `0` hält es bei seiner Basis. |

Ein verborgenes Kind bekommt weder Platz noch Abstand. Ein Kind neu zu stylen oder zu verbergen ordnet die übrigen
neu an.

## Siehe auch

- [`HorizontalLayout` in der Bibliotheksreferenz](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md#layouts)
