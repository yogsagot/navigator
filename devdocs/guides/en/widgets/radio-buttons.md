# RadioButtons

A column of choices of which exactly one is taken: Turbo Vision's `TRadioButtons`. Its `value` is the index of the
one taken. A [Cluster](cluster.md), as [CheckBoxes](check-boxes.md) are.

![Three radio buttons in a dialog, the second one taken](shots/radio-buttons.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: How to sort.
SortDialog(Dialog):
    modal_width: 36
    modal_height: 10
    title: "Sort"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~ort by"
        link: order

    RadioButtons:
        id: order
        x: 13
        y: 2
        height: 3
        anchors:
            right: 2
        items: ["~N~ame", "Si~z~e", "~D~ate"]
```

## In Python

<!-- shot: 42x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons


def example() -> Dialog:
    dialog = Dialog(title="Sort", modal_width=36, modal_height=10)
    order = RadioButtons(parent=dialog, x=13, y=2, width=21, height=3,
                         items=["~N~ame", "Si~z~e", "~D~ate"], value=1)
    Label(parent=dialog, x=2, y=2, width=10, text="~S~ort by", link=order)
    return dialog
```

Read the answer as an index or as its caption:

```python
from navml.widgets.dialog.radio_buttons import RadioButtons

order = RadioButtons(items=["~N~ame", "Si~z~e", "~D~ate"], value=2)
assert order.value == 2 and order.choice == "Date"
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `items` | `[]` | The captions, each with an optional `~A~` letter. |
| `value` | `0` | The index of the item taken. |
| `sel` | `0` | The item the keyboard is on; here moving it takes the item too. |
| `enable_mask` | `-1` | The items that can be taken, a bit each; a cleared bit greys the item. |
| `tooltips` | `[]` | Each item's tooltip, in step with `items`. |
| `choice` | | The caption taken, without its `~` mark (read only). |

More rows than `height` holds go on in another column.

## Keys

| Key | What it does |
|---|---|
| Up, Down, Home, End | Move, and take the item moved to |
| Left, Right | The next column, when there are several |
| Space | Take the item |
| Alt+letter, letter | Take the item whose caption marks it |

A click takes the item under the pointer.

## See also

- [`RadioButtons` in the reference](../../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons)
- [CheckBoxes](check-boxes.md), [ChoiceField](choice-field.md), [Cluster](cluster.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
