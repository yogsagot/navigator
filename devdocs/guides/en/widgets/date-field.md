# DateField

A caption, a line holding a date and the `▐↓▌` button that drops a calendar to pick one from: a
[Field](field.md) whose history button is a [DateButton](date-button.md). The line is a
[MaskedLine](masked-line.md) with digits in the places `date_format` gives them.

![A date field holding 15-03-2026 in a dialog](shots/date-field.svg)

## In markup

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

Unlike a [Field](field.md), a `DateField` has no height of its own: write `height: 1`. `value` is the line's text, in `date_format`'s spelling. Seed it from Python (`dialog.due.value = "15-03-2026"`)
and read it back the same way; `datetime.datetime.strptime(value, format)` turns it into a date.

## In Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `label_text` | `""` | The caption, with one `~A~` run. |
| `label_width` | `12` | How many columns the caption takes before the line begins. |
| `date_format` | `"%d-%m-%Y"` | How the line spells a date, in `strftime`'s directives. |
| `value` | `""` | The text in the line (an alias of its `MaskedLine`'s `value`). |

Its children have ids: `caption` (the [Label](label.md)), `entry` (the [MaskedLine](masked-line.md)) and `picker`
(the [DateButton](date-button.md)).

## Keys

| Key | What it does |
|---|---|
| digits | Typed over the places the format gives them |
| Up, Down | Step the date by the place under the caret: a day or ten, a month or ten, a year to a thousand |
| Alt+Down | Drop the calendar |
| Alt+letter | The caption's marked letter focuses the line |

Stepping carries as a calendar does: `31-10-2026` and a day is `01-11-2026`.

## See also

- [`DateField` in the reference](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
