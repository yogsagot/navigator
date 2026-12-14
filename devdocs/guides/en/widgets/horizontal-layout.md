# HorizontalLayout

Children side by side, left to right, each as tall as the layout. The layout works out every child's width, so its
children take no `x`, `width` or `anchors`: each asks for room with the style hints `basis` and `grow`. A layout
paints nothing itself.

![A search row: a label, an input line that takes the rest, and a button](shots/horizontal-layout.svg)

## In markup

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

Stretch the dialog and only the input line grows. A child that says nothing has `grow: 1` and shares what is left
equally with its siblings. A stylesheet rule says it for a whole class at once: `Dialog Button { basis: 10; grow: 0 }`.

Every child is as tall as the layout. The row is one high, so the button is `flat`, because a button's shadow needs a
second row.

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

On a widget that is already built, `merge_style({"basis": 10, "grow": 0})` adds the hints to what it has.

## Properties

| Property | Default | What it is |
|---|---|---|
| `spacing` | `0` | Empty cells between two visible children. |
| `justify` | `"start"` | `start`, `center` or `end`: where the children sit when none of them grows and they do not fill the row. |

Each child carries two style hints, read by the layout:

| Hint | Default | What it is |
|---|---|---|
| `basis` | `0` | The cells the child asks for, granted first, in order. |
| `grow` | `1` | Its weight in what is left once every basis is granted; `0` keeps it at its basis. |

A hidden child gets no room and no spacing. Restyling or hiding a child arranges the rest again.

## See also

- [`HorizontalLayout` in the reference](../../../reference/navml/widgets/layout/horizontal_layout/horizontal_layout.md#horizontallayout)
- [VerticalLayout](vertical-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [Field](field.md)
- [Dialogs and controls](../09-dialogs-and-controls.md#layouts)
