# Control

The base of everything a dialog can put the keyboard into: Turbo Vision's focusable view. A `Control` is a
[Widget](widget.md) that takes focus unless it is disabled, answers its `~X~` letter, and takes its declared
properties as constructor keywords. Subclass it for a control the library does not have.

![A dialog with a quantity stepper, built on Control, and an OK button](shots/control.svg)

## In markup

A control's markup half declares what it holds; how it paints and what keys do is the hand-written half's
(`stepper.py` beside `stepper.nml`):

```nml
from navml.widgets.dialog.control import Control

#: A number changed with the arrows, between two bounds.
Stepper(Control):
    class default_height: 1

    #: The caption, with its ~letter~.
    property text: ""
    property value: 1
    property minimum: 0
    property maximum: 99
```

Placed in a dialog it is like any control: `Stepper:` with `text: "~Q~uantity"`, `value: 3`, and the dialog's Tab
order, its letter and `disabled` work at once.

## In Python

<!-- shot: 40x10 -->
```python
from navkit.events import KeyEvent
from navkit.reactive import reactive
from navkit.screen import Surface
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.control import Control
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import draw_caption


class Stepper(Control):
    """A number changed with the arrows, between two bounds."""

    text: str = reactive("")
    value: int = reactive(1)
    minimum: int = reactive(0)
    maximum: int = reactive(99)

    parts = ("shortcut", "value")
    default_height = 1

    def render(self, surface: Surface) -> None:
        surface.fill(0, 0, self.width, self.height, " ", self.style)
        used = draw_caption(surface, 0, 0, self.text, self.style, self.part_style("shortcut"))
        surface.draw_text(used + 1, 0, f" ◄ {self.value:>2} ► ", self.part_style("value"))

    async def on_key(self, event: KeyEvent) -> bool:
        if self.inert:
            return False
        if event.key in ("left", "-"):
            self.value = max(self.minimum, self.value - 1)
        elif event.key in ("right", "plus"):
            self.value = min(self.maximum, self.value + 1)
        else:
            return False
        return True


def example() -> Dialog:
    dialog = Dialog(title="Order", buttons="none", modal_width=34, modal_height=8)
    Stepper(parent=dialog, x=3, y=2, width=24, text="~Q~uantity", value=3, maximum=10)
    Button("~O~K", parent=dialog, x=11, y=4, width=10, height=2, default=True)
    return dialog
```

`take_declared` is what lets `Stepper(value=3)` work: every reactive the class declares is a keyword. The dialog's
first control takes the keyboard, so the picture shows the stepper focused.

A sheet styles it by its class name, its parts and states (the theme's own variables keep it in the dialog's look):

```nss
Stepper                  { fg: $dialog-label-normal-fg; bg: $dialog-label-normal-bg }
Stepper::shortcut        { fg: $dialog-label-shortcut-fg }
Stepper::value           { fg: $dialog-input-normal-fg; bg: $dialog-input-normal-bg }
Stepper:focused::value   { fg: $dialog-input-selected-fg; bg: $dialog-input-selected-bg }
```

## What it adds to Widget

| Name | What it is |
|---|---|
| `accepts_focus` | Class attribute: whether it would take the keyboard if enabled. `False` for a [Label](label.md). |
| `disabled` | Takes it out of the Tab order and greys it; `inert` is true while it or an ancestor is disabled. |
| `can_focus` | Bound to `accepts_focus and not inert`: read it, do not assign it. |
| `key` | What it edits, by name, for a page that seeds and collects its controls by it. |
| `shortcut` | Computed: the `~letter~` of its `text`, lower case, or `""`. |
| `shortcut_match(letter)` | Whether the letter reaches it now. |
| `activate(letter)` | What the letter does: focusing, unless a subclass says more (a button presses). |
| `on_mouse_click` | Focuses on a left press, and claims nothing: call it first from an override. |

`parse_shortcut("~O~K")` gives `("OK", 0, "o")`; `shortcut_runs` and `draw_caption` paint a caption with its letter
highlighted in one call.

## See also

- [`Control` in the reference](../../../reference/navml/widgets/dialog/control/control.md#control)
- [Cluster](cluster.md), the control behind check boxes and radio buttons
- [Widget](widget.md), and [Dialogs](../09-dialogs-and-controls.md)
