# GridLayout

Children in equal cells, a fixed number of columns wide, filled row by row. It paints nothing itself: it only places
its children, so it is shown here holding a keypad of buttons in a dialog.

![A dialog with nine buttons in a three-by-three grid](shots/grid-layout.svg)

## In markup

The children take no `x`, `y` or size: the layout gives every one a cell. The layout itself is placed like any
other child of the dialog.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout

#: A keypad.
KeypadDialog(Dialog):
    modal_width: 34
    modal_height: 14
    title: "Keypad"
    buttons: "ok"

    GridLayout:
        id: keys
        x: 2
        y: 2
        width: 30
        height: 8
        columns: 3
        spacing: 1

        Button:
            text: "~7~"
        Button:
            text: "~8~"
        Button:
            text: "~9~"
        Button:
            text: "~4~"
        Button:
            text: "~5~"
        Button:
            text: "~6~"
        Button:
            text: "~1~"
        Button:
            text: "~2~"
        Button:
            text: "~3~"
```

## In Python

<!-- shot: 40x16 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.layout.grid_layout import GridLayout


def example() -> Dialog:
    dialog = Dialog(title="Keypad", buttons="ok", modal_width=34, modal_height=14)
    keys = GridLayout(parent=dialog, x=2, y=2, width=30, height=8, columns=3, spacing=1)
    for digit in "789456123":
        Button(f"~{digit}~", parent=keys)
    return dialog
```

A child added later (`keys.add(...)`) or one hidden (`button.visible = False`) re-arranges the rest: a hidden child
gets no cell.

## Properties

| Property | Default | What it is |
|---|---|---|
| `columns` | `1` | How many cells to a row. There are as many rows as the visible children need. |
| `spacing` | `0` | Empty cells between two columns, and between two rows. |

Every column is as wide as every other and every row as tall; the cells the division leaves over go to the last
columns and rows. There are no spans and no per-column sizes, and the children's `basis` and `grow` hints are
ignored.

## See also

- [`GridLayout` in the reference](../../../reference/navml/widgets/layout/grid_layout/grid_layout.md#gridlayout)
- [HorizontalLayout](horizontal-layout.md), [VerticalLayout](vertical-layout.md), [DockLayout](dock-layout.md),
  [StackLayout](stack-layout.md)
- [Dialogs and controls](../09-dialogs-and-controls.md#layouts)
