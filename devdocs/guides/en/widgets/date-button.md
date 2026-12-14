# DateButton

The `▐↓▌` beside a date line, and the `Calendar` it drops: Turbo Vision's `TCalendarView` with a cursor that
chooses. The button reads its line by `date_format`, opens on that day (or today), and writes the day chosen back in
the same spelling. A [DateField](date-field.md) is a caption, a line and this button in one.

![A date line with its calendar dropped, on March 2026](shots/date-button.svg)

## In markup

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` names the line the button reads and fills. Alt+Down in the line drops the calendar, as a click on the button
does.

## In Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` drops the calendar from code; it answers the `Calendar`, or `None` when the line cannot take a date.

## The Calendar

The calendar shows a month: the month and year between two arrows on the top row, the weekday names, six weeks, and
under them the day under the cursor spelled in `date_format` -- what choosing will write. Weeks start on Monday
(`first_weekday`, or `CalendarView.default_first_weekday` for every calendar). A click on the month or the year
drops a list of them. `CalendarView` is the same grid without the frame, for a window of its own.

| `CalendarView` property | Default | What it is |
|---|---|---|
| `day` | `2000-01-01` | The day under the cursor; the month shown is its month. |
| `first_weekday` | `0` | The first column's weekday: 0 is Monday, 6 is Sunday. |
| `date_format` | `""` | How the row under the weeks spells the day; empty, no such row. |
| `system` | `"gregorian"` | The calendar the grid is in, a key of `navml.calendars.SYSTEMS`. |
| `label` | `""` | The calendar the row under the weeks spells the day in. |
| `compact` | `False` | Only the weeks the month has, the spelled row right under them. |

## Properties

| Property | Default | What it is |
|---|---|---|
| `link` | `None` | The line the button reads and fills. |
| `date_format` | `"%d-%m-%Y"` | How the line spells a date, in `strftime`'s directives. |

## Keys

In the line:

| Key | What it does |
|---|---|
| Alt+Down | Drop the calendar |
| Up, Down | Step the date by the place under the caret |

In the calendar:

| Key | What it does |
|---|---|
| Left, Right, Up, Down | A day, a week |
| PgUp, PgDn | A month |
| Ctrl+PgUp, Ctrl+PgDn | A year |
| Home, End | The month's first and last day |
| T | Today |
| M, Y | Drop the list of months or years |
| Tab, Shift+Tab | Between the days, the month and the year |
| Enter, Space | Choose the day: it goes into the line |
| Esc | Close, leaving the line as it was |

A click on a day chooses it; a click on an arrow, or the wheel, turns the month.

## See also

- [`DateButton` in the reference](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
