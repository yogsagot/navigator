# Modal

A fixed, centred, framed box that holds all input until it closes: the frame, title and close icon every
[Dialog](dialog.md) has, without the buttons and the answer. Use it for a box that shows something and is taken down
by code, such as a "please wait"; use a `Dialog` for anything that asks.

![A modal box saying it is reading a directory](shots/modal.svg)

## In markup

```nml
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText

#: Shown while a long read runs; taken down by code.
WaitBox(Modal):
    modal_width: 40
    modal_height: 6
    title: "Please wait"
    closable: False

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Reading /usr/share..."
```

The size is bound to `modal_width` and `modal_height`, and the box is centred: set those, never `width` and
`height`, or the box is stretched to the whole screen when it is shown.

## In Python

<!-- shot: 50x10 -->
```python
from navml.widgets.dialog.modal import Modal
from navml.widgets.dialog.static_text import StaticText


def example() -> Modal:
    box = Modal(title="Please wait", modal_width=40, modal_height=6, closable=False)
    StaticText(parent=box, x=2, y=2, width=36, text="Reading /usr/share...")
    return box
```

A modal has no `execute()`: put it up with the application's `overlay()` and take it down with `close()`. Keys and
clicks outside it reach nothing while it is up, and the focus goes back where it was when it closes.

```python
from navkit.widget import Widget
from navml.widgets.dialog.modal import Modal


class Reader(Widget):
    async def on_read(self, event) -> bool:
        self.wait = self.application.overlay(Modal(title="Please wait", modal_width=40, modal_height=6))
        self.spawn(self._read())
        return True

    async def _read(self) -> None:
        ...                      # the long work, on a thread
        self.wait.close()        # take the box down
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `title` | `""` | Centred on the top edge, a space either side. |
| `modal_width`, `modal_height` | `50`, `10` | The size it asks for; it is centred. |
| `closable` | `True` | Whether the `[■]` corner is painted and a click on it closes the box. |
| `first_focus` | `None` | The control the keyboard goes to first, or the first in the tab order. |
| `help_topic` | `""` | What F1 shows while the keyboard is in here. |

Style properties: `border` (`double` by default) and the parts `::title` and `::icon`. A modal casts a shadow.

## Keys

| Key | What it does |
|---|---|
| Alt+letter | Activates the control whose caption marks that letter with `~` |

Tab and Esc are a [Dialog](dialog.md)'s; a bare modal leaves them to its controls.

## See also

- [`Modal` in the reference](../../../reference/navml/widgets/dialog/modal/modal.md#modal)
- [Dialog](dialog.md), [Window](window.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
