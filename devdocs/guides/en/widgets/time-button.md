# TimeButton

The `▐↓▌` beside a time line, and the `TimePicker` it drops: a small clock face with the hours, minutes and seconds
side by side and an arrow over and under each. The button reads its line by `time_format`, opens on that time (or
now), and writes the time chosen back in the same spelling. A [TimeField](time-field.md) is a caption, a line and
this button in one.

![A time line with its picker dropped on 09:30:00](shots/time-button.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` names the line the button reads and fills. Alt+Down in the line drops the picker, as a click on the button
does.

## In Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` drops the picker from code; it answers the `TimePicker`, or `None` when the line cannot take a time.

## The TimePicker

| `TimePicker` property | Default | What it is |
|---|---|---|
| `values` | `(0, 0, 0)` | The hours, minutes and seconds, always 24-hour. |
| `column` | `0` | Which of them the keys step: 0, 1 or 2. |
| `seconds` | `True` | Whether the seconds are shown and stepped. |
| `twelve` | `False` | Whether the hour is shown 1 to 12, with an `am`/`pm` column last. |

The button sets `seconds` and `twelve` from its format: `%S` shows the seconds, `%p` the `am`/`pm` column.

## Properties

| Property | Default | What it is |
|---|---|---|
| `link` | `None` | The line the button reads and fills. |
| `time_format` | `"%H:%M:%S"` | How the line spells a time, in `strftime`'s directives. |

## Keys

In the line:

| Key | What it does |
|---|---|
| Alt+Down | Drop the picker |
| Up, Down | Step the time by the place under the caret |

In the picker:

| Key | What it does |
|---|---|
| Left, Right, Tab, Shift+Tab | Pick the hours, minutes or seconds |
| Up, Down | Step the one picked by one, wrapping round |
| PgUp, PgDn | Step it by ten |
| two digits | Set it, and go on to the next |
| N | Now |
| A, P | Morning or afternoon, on a 12-hour face |
| Enter | Choose: the time goes into the line |
| Esc | Close, leaving the line as it was |

A click on a number picks it, a click on the `▲` or `▼` steps it, and the wheel over a number steps that one.

## See also

- [`TimeButton` in the reference](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
