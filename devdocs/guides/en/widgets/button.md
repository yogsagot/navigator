# Button

A pressable box with a centred caption and a half-block shadow: Turbo Vision's `TButton` as DOS Navigator draws it.
`►` and `◄` mark the button Enter would press. Pressed, it asks for its `command`, or emits a click.

![A dialog with a Browse button beside a field, above OK and Cancel](shots/button.svg)

## In markup

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Pick a directory to copy into.
TargetDialog(Dialog):
    modal_width: 50
    modal_height: 10
    title: "Copy"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~T~o"
        label_width: 4

    Button:
        id: browse
        x: 2
        y: 4
        width: 14
        height: 2
        text: "~B~rowse..."
        on_click: root.close("browse")
```

A button is two rows high (its face and its shadow) and one column wider than its face. `on_click:` is a one-line
handler; with no line, a click on a child with an `id` reaches the Python half as `on_<id>_click`:

```python
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class TargetDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.target.value = "/srv/backup/"
        return True
```

## In Python

<!-- shot: 56x12 -->
```python
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Copy", modal_width=50, modal_height=10)
    target = Field(parent=dialog, x=2, y=2, width=46, label_text="~T~o", label_width=4)
    target.value = "/srv/backup/"
    Button("~B~rowse...", parent=dialog, x=2, y=4, width=14, height=2)
    return dialog
```

A button that runs a command instead of emitting a click takes it as `command=`: a command class or instance, asked
for as a key or a menu item would ask.

## Properties

| Property | Default | What it is |
|---|---|---|
| `text` | `""` | The caption, with one `~A~` run marking the letter that presses it. |
| `default` | `False` | Whether Enter presses this button from anywhere in the dialog. One per dialog. |
| `command` | `None` | A command class or instance to ask for when pressed; `None` emits a click instead. |
| `flat` | `False` | Drawn without the shadow, the face filling the rectangle: a small one-row button beside a line. |
| `down` | `False` | Whether it is drawn pressed: held under the mouse or under Space. |

## Events and keys

| Event | When |
|---|---|
| `ClickEvent` (`on_click`) | Pressed by Enter, Space, its Alt+letter or a click, and it has no `command` |

| Key | What it does |
|---|---|
| Enter, Space | Press it; Space clicks when it is let go |
| Alt+letter | Take the keyboard and press, from anywhere in the dialog |
| Left, Up, Right, Down | The keyboard to the neighbouring button of the row |

A click comes when the mouse button is released over it. Its tooltip names the keys that press it.

## See also

- [`Button` in the reference](../../../reference/navml/widgets/dialog/button/button.md#button)
- [ButtonRow](button-row.md), [Dialog](dialog.md)
- [Dialogs and controls](../09-dialogs-and-controls.md), [Events, commands and keys](../05-events-commands-keys.md)
