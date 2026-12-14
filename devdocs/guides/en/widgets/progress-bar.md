# ProgressBar

A bar that fills as work gets done: `value` out of `total`, drawn with DOS Navigator's gauge characters, `█` for
the part done and `▒` for the rest. It is as long as whatever places it says; the percentage or a count beside it
is yours to write.

![A dialog copying files, its bar two fifths full and 40% under it](shots/progress-bar.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar

#: How far a copy has got.
CopyProgress(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Copying"
    buttons: "none"

    #: Bytes copied so far, and how many there are.
    property done: 0
    property size: 0

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        text: "readme.txt"

    ProgressBar:
        id: bar
        y: 4
        anchors:
            left: 2
            right: 2
        value: root.done
        total: root.size

    StaticText:
        y: 5
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "%d%%" % bar.percent
```

Bind `value` and `total` to whatever counts the work; the bar repaints whenever either changes.

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.progress_bar import ProgressBar


def example() -> Dialog:
    dialog = Dialog(title="Copying", buttons="none", modal_width=40, modal_height=8)
    StaticText(parent=dialog, x=2, y=2, width=36, text="readme.txt")
    bar = ProgressBar(parent=dialog, x=2, y=4, width=36)
    bar.total = 2_000_000                     # its own values are assigned, not passed
    bar.value = 800_000                       # from the worker's progress, as it goes
    StaticText(parent=dialog, x=2, y=5, width=36, align="center", text=f"{bar.percent}%")
    return dialog
```

Work done on a thread reports into plain fields; copy them into `value` on the loop (a timer, or a posted event),
never from the thread itself.

## Properties

| Property | Default | What it is |
|---|---|---|
| `value` | `0` | How far the work has got. |
| `total` | `0` | How far it goes. `0` or less is work with nothing in it, shown as done. |
| `fraction` | computed | How much is done, from 0 to 1. |
| `percent` | computed | Whole percent, rounded down: 100 only when finished. |

| Style property | Default | What it is |
|---|---|---|
| `chars` | `dos` | The characters: `dos` (`█▒`) or `ascii` (`#.`). |
| `::done` part | the widget's style | The part done, for a sheet to colour apart from the rest. |

Its height defaults to one row. With no `tooltip` of its own, resting the mouse on it shows exactly how much is
done, of how much, and what is left.

## See also

- [`ProgressBar` in the reference](../../../reference/navml/widgets/progress_bar/progress_bar.md#progressbar)
- [Spinner](spinner.md) for work whose end cannot be told
- [The event loop](../02-event-loop.md) for reporting from a thread
