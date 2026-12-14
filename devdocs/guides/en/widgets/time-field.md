# TimeField

A caption, a line holding a time and the `▐↓▌` button that drops a clock face to pick one from: a
[Field](field.md) whose history button is a [TimeButton](time-button.md). The line is a
[MaskedLine](masked-line.md) with digits in the places `time_format` gives them.

![A time field holding 09:30:00 in a dialog](shots/time-field.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Like a [DateField](date-field.md), a `TimeField` has no height of its own: write `height: 1`. `value` is the line's
text in `time_format`'s spelling; set it once the field is built.

A 12-hour format (`%I:%M %p`) is read and written with `am`/`pm`; a format without `%S` leaves seconds out of the
face too.

## In Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `label_text` | `""` | The caption, with one `~A~` run. |
| `label_width` | `12` | How many columns the caption takes before the line begins. |
| `time_format` | `"%H:%M:%S"` | How the line spells a time, in `strftime`'s directives. |
| `value` | `""` | The text in the line (an alias of its `MaskedLine`'s `value`). |

Its children have ids: `caption` (the [Label](label.md)), `entry` (the [MaskedLine](masked-line.md)) and `picker`
(the [TimeButton](time-button.md)).

## Keys

| Key | What it does |
|---|---|
| digits | Typed over the places the format gives them |
| Up, Down | Step the time by the place under the caret, wrapping round the day |
| Alt+Down | Drop the clock face |
| Alt+letter | The caption's marked letter focuses the line |

Stepping carries as a clock does: `23:59:30` and a minute is `00:00:30`.

## See also

- [`TimeField` in the reference](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
