# VerticalLayout

Children one under another, top to bottom, each as wide as the layout. The layout works out every child's height,
so its children take no `y`, `height` or `anchors`: each asks for room with the style hints `basis` and `grow`. A
layout paints nothing itself.

![A column of labelled input lines with a row of buttons at its foot](shots/vertical-layout.svg)

## In markup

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

Every child has a fixed basis and `grow: 0` except the empty label, which takes what is left: make the dialog taller
and the buttons stay at the foot. A layout inside a layout is how a box is built from rows and columns.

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

## Properties

| Property | Default | What it is |
|---|---|---|
| `spacing` | `0` | Empty rows between two visible children. |
| `justify` | `"start"` | `start`, `center` or `end`: where the children sit when none of them grows and they do not fill the column. |

Each child carries two style hints, read by the layout:

| Hint | Default | What it is |
|---|---|---|
| `basis` | `0` | The rows the child asks for, granted first, in order. |
| `grow` | `1` | Its weight in what is left once every basis is granted; `0` keeps it at its basis. |

A hidden child gets no room and no spacing, so hiding one closes the gap. A child left with no rows is clamped to
none rather than squeezing the ones before it.

## See also

- [`VerticalLayout` in the reference](../../../reference/navml/widgets/layout/vertical_layout/vertical_layout.md#verticallayout)
- [HorizontalLayout](horizontal-layout.md), [GridLayout](grid-layout.md), [DockLayout](dock-layout.md), [StackLayout](stack-layout.md)
- [Dialogs and controls](../09-dialogs-and-controls.md#layouts)
