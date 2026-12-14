# ButtonRow

A dialog's own row of buttons: every button one width, two cells apart, centred. A [HorizontalLayout](horizontal-layout.md)
that places the buttons a dialog would otherwise place by hand.

![A dialog with its own row of three buttons: Replace, Skip and Cancel](shots/button-row.svg)

## In markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask what to do with a file that is already there.
OverwriteDialog(Dialog):
    modal_width: 50
    modal_height: 8
    title: "Copy"
    buttons: "none"
    buttons_row: (replace, skip, abandon)

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "readme.txt is already there."

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2
        Button:
            id: replace
            text: "~R~eplace"
            default: True
            on_click: root.close("replace")
        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")
        Button:
            id: abandon
            text: "Cancel"
            on_click: root.close(None)
```

`buttons: "none"` drops the dialog's own OK and Cancel; `buttons_row` lists these instead, so they come last in the
tab order as the dialog's own would.

## In Python

<!-- shot: 56x10 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Copy", buttons="none", modal_width=50, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=46, text="readme.txt is already there.")
    row = ButtonRow(parent=dialog, x=0, y=4, width=50)
    Button("~R~eplace", parent=row, default=True)
    Button("~S~kip", parent=row)
    Button("Cancel", parent=row)
    return dialog
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `button_width` | `11` | The cells each button gets (nine of face and markers, one of shadow, one of air); `0` sizes each by its caption. |
| `spacing` | `2` | The cells between two buttons. |
| `justify` | `"center"` | Where the row stands; nothing grows, so the buttons stay centred. |

The row is two rows high unless it says otherwise. A child's own `basis` (and `grow`) in its `style:` wins over
`button_width`, and a hidden button gives up its slot so the rest stay centred.

## See also

- [`ButtonRow` in the reference](../../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow)
- [Button](button.md), [Dialog](dialog.md), [HorizontalLayout](horizontal-layout.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
