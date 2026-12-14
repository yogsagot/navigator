# Timer

An invisible widget that raises a `TimerEvent` every `interval` milliseconds, for whatever it sits in to handle as
`on_timer`. It paints nothing and takes no room: put it in a tree and it ticks while it is mounted.

![A dialog saying it closes in 10 seconds, its text kept up by a timer](shots/timer.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer

#: Says it is closing, and counts down to it.
ClosingSoon(Dialog):
    modal_width: 36
    modal_height: 8
    title: "Update"
    buttons: "ok"

    #: Seconds before it goes.
    property left: 10

    StaticText:
        y: 2
        anchors:
            left: 2
            right: 2
        align: "center"
        text: "Closing in %d seconds" % root.left

    Timer:
        interval: 1000
        on_timer: root.left = max(0, root.left - 1)
```

The timer changes a property, and the text bound to it follows. An `on_timer:` line in markup is a statement run on
each tick; to name a method instead, give the timer an `id` and write `on_<id>_timer` in the hand-written half.

## In Python

<!-- shot: 42x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText
from navml.widgets.timer import Timer


class ClosingSoon(Dialog):
    def __init__(self, seconds: int = 10, **kwargs):
        super().__init__(title="Update", buttons="ok", modal_width=36, modal_height=8, **kwargs)
        self.left = seconds
        self.line = StaticText(parent=self, x=2, y=2, width=32, align="center")
        self.timer = Timer(parent=self)
        self.show()

    def show(self) -> None:
        self.line.text = f"Closing in {self.left} seconds"

    async def on_timer(self, event) -> bool:
        self.left = max(0, self.left - 1)
        self.show()
        return True


def example() -> ClosingSoon:
    return ClosingSoon()
```

A `TimerEvent` goes outwards from the timer like any emitted event, so the nearest widget with `on_timer` gets it;
return `True` to say it is handled. A tick is delivered through the event queue, so the handler runs in a batch like
a key's, and what it changes is painted in the next frame.

## Properties

| Property | Default | What it is |
|---|---|---|
| `interval` | `1000` | Milliseconds between events. `0` or less stops it; a change starts the count again. |

| Event | Handler | Carries |
|---|---|---|
| `TimerEvent` | `on_timer` | Nothing. |

It counts only while mounted: from when it joins a live tree, or from when the application starts for a tree mounted
before, until it is removed. Putting it back starts a fresh count. Its clock is the application's
`call_every`; use that directly for a repeat that needs no widget.

## See also

- [`Timer` in the reference](../../../reference/navml/widgets/timer/timer.md#timer)
- [Spinner](spinner.md), which turns on the same clock
- [Events, commands and keys](../05-events-commands-keys.md) for how an emitted event travels
