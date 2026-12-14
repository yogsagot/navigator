# MaskedLine

A line whose digits have fixed places: a date, a time, a file mode. The separators are part of the line and cannot
be typed over; only a digit goes in, at a place for one. An [InputLine](input-line.md) underneath, so it sits where
one would.

![Two masked lines in a dialog: a date and an octal file mode](shots/masked-line.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine

#: Set a file's date and mode.
StampDialog(Dialog):
    modal_width: 36
    modal_height: 11
    title: "Stamp"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~D~ate"
        link: date

    MaskedLine:
        id: date
        x: 11
        y: 2
        width: 12
        mask: "99-99-9999"

    Label:
        x: 2
        y: 4
        width: 8
        text: "~M~ode"
        link: mode

    MaskedLine:
        id: mode
        x: 11
        y: 4
        width: 6
        mask: "9999"
        base: 8
```

`mask` is the shape: `9` is a place for a digit, `A` a place for the `a` or `p` of a 12-hour time's `am`/`pm`, and
anything else is painted as itself and stepped over. `mask_for("%d-%m-%Y")` (in the same module) derives one from a
`strftime` format.

## In Python

<!-- shot: 42x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine


def example() -> Dialog:
    dialog = Dialog(title="Stamp", modal_width=36, modal_height=11)
    date = MaskedLine(parent=dialog, x=11, y=2, width=12, mask="99-99-9999", value="31-12-1999")
    mode = MaskedLine(parent=dialog, x=11, y=4, width=6, mask="9999", base=8, value="0644")
    Label(parent=dialog, x=2, y=2, width=8, text="~D~ate", link=date)
    Label(parent=dialog, x=2, y=4, width=8, text="~M~ode", link=mode)
    return dialog
```

`value` is the whole text, separators included. An empty line stays empty until a digit goes in; after that a blank
place is a space, so check `value` before reading it as a date.

## Properties

| Property | Default | What it is |
|---|---|---|
| `mask` | `""` | The shape: `9` a digit's place, `A` an `am`/`pm` place, anything else a literal. |
| `base` | `10` | Which digits a place takes, `0` to `base - 1`; eight for a file mode. |
| `page_keys` | `True` | Whether PgUp and PgDn step the place by ten; off, they pass on outward. |
| `value` | `""` | The text, as [InputLine](input-line.md)'s. |

## Keys

| Key | What it does |
|---|---|
| A digit | Overwrites the place under the caret; the caret goes on to the next |
| `a`, `p` | Sets the `am`/`pm` place, wherever the caret is |
| Left, Right, Home, End | Move between the places |
| Up, Down | Step the number under the caret by the place's value, carrying and wrapping |
| PgUp, PgDn | Step by ten times that |
| Delete, Backspace | Blank the place under the caret; Backspace then steps back |
| Alt+Down | Drops its button's picker, in a [DateField](date-field.md) or a [TimeField](time-field.md) |

Every other key is refused, letters and pastes included, apart from the dialog's own.

## See also

- [`MaskedLine` in the reference](../../../reference/navml/widgets/dialog/masked_line/masked_line.md#maskedline)
- [MaskedField](masked-field.md), [DateField](date-field.md), [TimeField](time-field.md), [InputLine](input-line.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
