# Spinner

One cell that turns while work goes on: for work whose end cannot be told, so that a box saying *Reading file* does
not look like a hung program. It moves on by itself, every `interval` milliseconds, while it is on the screen.

![A box reading a file, a spinner turning beside its message](shots/spinner.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner

#: Work of unknown length.
ReadingBox(Dialog):
    modal_width: 34
    modal_height: 5
    title: ""
    buttons: "none"

    Spinner:
        id: spinner
        x: 9
        y: 2
        width: 1
        height: 1

    StaticText:
        x: 11
        y: 2
        width: 20
        text: "Reading file"
```

## In Python

<!-- shot: 40x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.spinner import Spinner


def example() -> Dialog:
    dialog = Dialog(title="", buttons="none", modal_width=34, modal_height=5)
    Spinner(parent=dialog, x=9, y=2, width=1, height=1)
    StaticText(parent=dialog, x=11, y=2, width=20, text="Reading file")
    return dialog
```

It starts turning when it is mounted and stops when it is removed: nothing to start or stop by hand. Set `interval`
to `0` to stand it still, or hide it (`visible`) once the work is done.

## Properties

| Property | Default | What it is |
|---|---|---|
| `interval` | `100` | Milliseconds between frames; `0` or less stands it still. |
| `frame` | `0` | Which frame is showing; it counts up for ever, the cell shows it modulo the set's length. |

| Style property | Default | What it is |
|---|---|---|
| `frames` | `auto` | The characters it turns through: `auto` and `dos` (`▌▀▐▄`), `braille` (`⠋⠙⠹…`) or `ascii`. |

Its own values are assigned after construction (`spinner.interval = 0`), not passed as keywords.

## See also

- [`Spinner` in the reference](../../../reference/navml/widgets/spinner/spinner.md#spinner)
- [ProgressBar](progress-bar.md) for work whose length is known
- [Timer](timer.md), which runs on the same clock
