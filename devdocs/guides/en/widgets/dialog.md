# Dialog

A framed, centred, modal box with a row of buttons and an answer: Turbo Vision's `TDialog`. Every other control in
this showroom usually lives in one. A dialog is a [Modal](modal.md) with buttons.

![A dialog asking whether to erase a file, with Yes and No](shots/dialog.svg)

## In markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText

#: Ask before erasing a file.
EraseDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Erase"
    buttons: "yes-no"
    help_topic: "file-operations.md#erase"

    StaticText:
        x: 2
        y: 2
        anchors:
            right: 2
        text: "Erase readme.txt?"

    CheckBoxes:
        id: options
        x: 2
        y: 4
        height: 1
        anchors:
            right: 2
        items: ["~W~ipe the contents first"]
```

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.static_text import StaticText


def example() -> Dialog:
    dialog = Dialog(title="Erase", buttons="yes-no", modal_width=44, modal_height=10)
    StaticText(parent=dialog, x=2, y=2, width=40, text="Erase readme.txt?")
    CheckBoxes(parent=dialog, x=2, y=4, width=40, height=1, items=["~W~ipe the contents first"])
    return dialog
```

## Running it and reading the answer

`execute(app)` shows the dialog and answers when it closes. A handler never awaits it: it starts a task that does,
or the frame loop deadlocks.

```python
from navkit.widget import Widget
from navml.widgets.dialog.dialog import Dialog


class Files(Widget):
    async def on_erase(self, event) -> bool:
        self.spawn(self._erase())            # start it; do not await it here
        return True

    async def _erase(self) -> None:
        dialog = Dialog(title="Erase", prompt="Erase readme.txt?", buttons="yes-no")
        if await dialog.execute(self.application):
            ...                              # Yes
```

What it answers depends on the button row; OK answers whatever `accept()` returns:

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class RenameDialog(Dialog):
    def valid(self) -> bool:
        return bool(self.name.value.strip())    # False keeps the dialog open

    def accept(self) -> Any:
        return self.name.value.strip()          # what OK answers
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `title` | `""` | The caption on the top edge. |
| `buttons` | `"ok-cancel"` | The row: `ok`, `ok-cancel`, `ok-cancel-help`, `yes-no`, `yes-no-cancel` or `none`. |
| `prompt` | `""` | A line of text above the buttons. |
| `modal_width`, `modal_height` | `50`, `10` | The size it asks for; it is centred. |
| `first_focus` | `None` | The control the keyboard goes to first. |
| `help_topic` | `""` | What F1 shows while the keyboard is in here. |
| `closable` | `True` | Whether the `[■]` corner is painted and closes it. |
| `close_on_outside_click` | `False` | Whether a click outside cancels it, as Esc does. |
| `buttons_row` | its own | The dialog's own buttons, last in the tab order; list your own with `buttons: "none"`. |

| Answer | Row |
|---|---|
| `accept()` / `None` | OK / Cancel or Esc |
| `True` / `False` / `None` | Yes / No / Cancel or Esc |

## Keys

| Key | What it does |
|---|---|
| Tab, Shift+Tab | The next or previous control; the dialog's buttons come last |
| Alt+letter | The control whose caption marks that letter with `~` |
| Enter | The default button (OK, Yes) |
| Esc | Cancel: the dialog answers `None` |

## See also

- [`Dialog` in the reference](../../../reference/navml/widgets/dialog/dialog/dialog.md#dialog)
- [Modal](modal.md), [ButtonRow](button-row.md), [GroupBox](group-box.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
