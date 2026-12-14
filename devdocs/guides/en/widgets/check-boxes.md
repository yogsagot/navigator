# CheckBoxes

A column of independent on/off boxes: Turbo Vision's `TCheckBoxes`. Its `value` is one number, a bit per item, so
three boxes ticked first and last read `0b101`. A [Cluster](cluster.md), as [RadioButtons](radio-buttons.md) are.

![Three check boxes in a dialog, the first and the last ticked, the middle one mixed](shots/check-boxes.svg)

## In markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog

#: How to copy.
CopyOptions(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Copy"

    CheckBoxes:
        id: options
        x: 2
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"]
        tooltips: ["Keep the files' modes and owners", "", "Read each file back after writing it"]
```

Seed the ticks from Python, as a number: `dialog.options.value = 0b101`.

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=40, modal_height=10)
    CheckBoxes(parent=dialog, x=2, y=2, width=36, height=3,
               items=["Copy ~a~ccess rights", "Follow ~l~inks", "~V~erify the copy"],
               value=0b101, mixed=0b010)
    return dialog
```

Read it back by bit or by caption:

```python
from navml.widgets.dialog.check_boxes import CheckBoxes

options = CheckBoxes(items=["Copy ~a~ccess rights", "Follow ~l~inks"], value=0b01)
assert options.chosen(0) and not options.chosen(1)
assert options.checked == ("Copy access rights",)
```

`mixed` shows a box as `[?]`, neither on nor off: one dialog over several things that disagree. Such a bit is off
in `value`. A press moves it to on; a bit in `tristate` can come back to `[?]` again.

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `[]` | The captions, each with an optional `~A~` letter. |
| `value` | `0` | The ticked boxes, bit *i* for item *i*. |
| `mixed` | `0` | The boxes shown `[?]`. |
| `tristate` | `0` | The boxes a press may bring back to `[?]`. |
| `sel` | `0` | The item the keyboard is on; moving it ticks nothing. |
| `enable_mask` | `-1` | The items that can be changed, a bit each; a cleared bit greys the item. |
| `tooltips` | `[]` | Each item's tooltip, in step with `items`. |
| `checked` | | The ticked captions without their `~` marks (read only). |

More rows than `height` holds go on in another column. The marks follow the application's `--marks` (`[X]`,
`[■]`...), or the style property `look`.

## Keys

| Key | What it does |
|---|---|
| Up, Down, Home, End | Move between the items |
| Left, Right | The next column, when there are several |
| Space | Tick or untick the item |
| Alt+letter, letter | Tick or untick the item whose caption marks it |

A click ticks the item under the pointer.

## See also

- [`CheckBoxes` in the reference](../../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes)
- [RadioButtons](radio-buttons.md), [Cluster](cluster.md), [GroupBox](group-box.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
