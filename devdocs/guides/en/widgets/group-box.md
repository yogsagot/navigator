# GroupBox

A titled single frame round related controls, as DOS Navigator's System Information drew its boxes: Turbo Vision's
framed view with a label on its top line. It never takes the keyboard; the controls inside it do.

![A group box titled Options round two check boxes](shots/group-box.svg)

## In markup

The children are placed in the box's own coordinates; the frame takes the outer row and column on each side, so the
first free cell is `x: 1`, `y: 1`.

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox

#: Choose how to search.
SearchDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Search"

    GroupBox:
        x: 2
        y: 2
        height: 4
        anchors:
            right: 2
        title: "~O~ptions"

        CheckBoxes:
            id: options
            x: 1
            y: 1
            height: 2
            anchors:
                right: 1
            items: ["~C~ase sensitive", "~W~hole words"]
```

## In Python

<!-- shot: 44x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.group_box import GroupBox


def example() -> Dialog:
    dialog = Dialog(title="Search", modal_width=40, modal_height=10)
    box = GroupBox(parent=dialog, x=2, y=2, width=36, height=4, title="~O~ptions")
    CheckBoxes(parent=box, x=1, y=1, width=34, height=2, items=["~C~ase sensitive", "~W~hole words"])
    return dialog
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `title` | `""` | The caption on the top edge, two cells in, with a blank either side; a `~A~` run is drawn in the shortcut colour. Empty: no caption. |

| Style property | Default | What it is |
|---|---|---|
| `border` | `single` | The frame's characters: one of the box charsets (`single`, `double`...). |

Its parts are `title` and `shortcut`, for a stylesheet to colour the caption and its marked letter.

## See also

- [`GroupBox` in the reference](../../../reference/navml/widgets/dialog/group_box/group_box.md#groupbox)
- [Dialog](dialog.md), [CheckBoxes](check-boxes.md), [RadioButtons](radio-buttons.md)
- [Stylesheets](../06-stylesheets.md)
