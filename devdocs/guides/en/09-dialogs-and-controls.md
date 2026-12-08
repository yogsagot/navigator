# Dialogs and controls

A dialog is a [`Dialog`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialog): a framed, centred, modal box with
a row of buttons and an answer. This page builds one, runs it and reads what it answers.

## A dialog in markup

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

#: Find files by name.
FindDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Find files"
    help_topic: "find.md"

    Field:
        id: mask
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~M~ask"
        label_width: 8
        history_id: "find_mask"

    CheckBoxes:
        id: options
        y: 4
        height: 2
        anchors:
            left: 2
            right: 2
        items: ["~C~ase sensitive", "~H~idden files"]

    Label:
        x: 2
        y: 7
        width: 12
        text: "~W~here"
        link: where

    RadioButtons:
        id: where
        x: 14
        y: 7
        height: 1
        anchors:
            right: 2
        items: ["~H~ere", "~E~verywhere"]
```

```python
# find_dialog.py
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class FindDialog(Dialog):
    def accept(self) -> Any:
        """What OK answers: the mask, the two options and where to look."""
        return (
            self.mask.value,
            bool(self.options.value & 1),
            bool(self.options.value & 2),
            ("here", "everywhere")[self.where.value],
        )
```

- `modal_width`/`modal_height` size the box; the base centres it.
- With no `buttons:` line the dialog shows OK and Cancel, at the bottom.
- Tab runs through the controls in tree order, the dialog's own buttons last. Alt+letter reaches the control whose
  caption marks that letter with `~`.

## Controls

| Control | What it holds |
|---|---|
| [`StaticText`](../../reference/navml/widgets/dialog/static_text/static_text.md#statictext) | `text`, wrapped with `wrap: True`; never focused |
| [`Label`](../../reference/navml/widgets/dialog/label/label.md#label) | a caption whose `~X~` letter focuses its `link` |
| [`InputLine`](../../reference/navml/widgets/dialog/input_line/input_line.md#inputline) | one line of text, `value`; `password: True` shows `*` |
| [`Field`](../../reference/navml/widgets/dialog/field/field.md#field) | a `Label`, an `InputLine` and an optional history button in a row; `value`, `label_text`, `label_width`, `history_id` |
| [`CheckBoxes`](../../reference/navml/widgets/dialog/check_boxes/check_boxes.md#checkboxes) | `items`; `value` is a bit set, bit *i* for item *i* |
| [`RadioButtons`](../../reference/navml/widgets/dialog/radio_buttons/radio_buttons.md#radiobuttons) | `items`; `value` is the index chosen |
| [`Button`](../../reference/navml/widgets/dialog/button/button.md#button) | `text`, `default`, `command`; emits `ClickEvent` |
| [`ListViewer`](../../reference/navml/widgets/dialog/list_viewer/list_viewer.md#listviewer) | `items` and a `cursor` |

One-row controls (`Label`, `InputLine`, `Field`, `StaticText`) are one row high by default; do not write `height: 1`
under them.

### History

`history_id` on a `Field` adds a `▐↓▌` button that drops the lines typed into fields of that id before. OK records
the line; Cancel does not. Ids are plain strings shared across dialogs:

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

GotoDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Go to"

    Field:
        id: target
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~D~irectory"
        label_width: 11
        history_id: "goto"
```

A fixed list instead of a history: set the field's `choices` from Python (`self.target.choices = ["/", "/tmp"]`).

## Buttons

`buttons:` picks the row the dialog shows:

| `buttons` | Row | Answers |
|---|---|---|
| `"ok"` | OK | `accept()` |
| `"ok-cancel"` (default) | OK, Cancel | `accept()`, `None` |
| `"ok-cancel-help"` | OK, Cancel, Help | as above |
| `"yes-no"` | Yes, No | `True`, `False`; Esc `None` |
| `"yes-no-cancel"` | Yes, No, Cancel | `True`, `False`, `None` |
| `"none"` | nothing | whatever the dialog's own buttons say |

Other buttons: say `buttons: "none"`, put your own in a
[`ButtonRow`](../../reference/navml/widgets/dialog/button_row/button_row.md#buttonrow) and list them in `buttons_row`, so
they come last in the tab order.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.button_row import ButtonRow
from navml.widgets.dialog.commands import Help
from navml.widgets.dialog.dialog import Dialog

OverwriteQuery(Dialog):
    modal_width: 46
    modal_height: 8
    title: "File exists"
    prompt: "Overwrite the file?"
    buttons: "none"
    buttons_row: (overwrite, skip, cancel_all, helper)

    ButtonRow:
        anchors:
            left: 0
            right: 0
            bottom: 2

        Button:
            id: overwrite
            text: "~O~verwrite"
            default: True
            on_click: root.close("overwrite")

        Button:
            id: skip
            text: "~S~kip"
            on_click: root.close("skip")

        Button:
            id: cancel_all
            text: "Cancel"
            on_click: root.close(None)

        Button:
            id: helper
            text: "Help"
            command: Help
```

- `default: True` is the button Enter presses wherever the focus is.
- `command:` makes the button ask for a command, as its key would, instead of emitting a click.
- `prompt` is the message above the buttons; it shows only while it is not empty.

## Running a dialog

[`Dialog.execute()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogexecute) shows the dialog and returns
its answer when it closes. **A handler starts it and returns; it never awaits it**, because the handler holds the loop
that would paint the dialog. `execute()` raises if you try.

```python
from navkit.commands import Command
from navkit.widget import Widget


class FindFiles(Command):
    title = "Find"


class Browser(Widget):
    async def on_find_files(self, event: FindFiles) -> bool:
        self.spawn(self.find())          # start it; do not await it here
        return True

    async def find(self) -> None:
        from mypackage.find_dialog import FindDialog

        answer = await FindDialog().execute(self.application)
        if answer is None:               # Cancel, Esc or the close icon
            return
        mask, case, hidden, where = answer
        ...
```

A message box needs no document of its own:

```python
from navkit.i18n import tr
from navml.widgets import Dialog


async def confirm_delete(app, name: str) -> bool:
    answer = await Dialog(
        title=tr("Delete"),
        prompt=tr("Delete {name}?").format(name=name),
        buttons="yes-no",
    ).execute(app)
    return answer is True
```

## A dialog built in Python, run headless

The same works with no markup at all. Children of a dialog keep the geometry they are given:

<!-- test -->
```python
from navkit.application import Application
from navkit.events import KeyEvent
from navkit.widget import Widget
from navml.widgets import CheckBoxes, Dialog, Field
from navigator.testing import FakeTerminal, Until, run_app


class AskName(Dialog):
    def __init__(self, **kwargs) -> None:
        super().__init__(title="Name", modal_width=40, modal_height=9, **kwargs)
        self.name_field = Field(parent=self, x=2, y=2, width=36, label_text="~N~ame", label_width=6)
        self.upper = CheckBoxes(parent=self, x=2, y=4, width=36, height=1, items=["~U~pper case"])

    def accept(self):
        text = self.name_field.value
        return text.upper() if self.upper.value & 1 else text


answers = []


async def ask(app: Application) -> None:
    answers.append(await AskName().execute(app))


app = Application(Widget(), terminal=FakeTerminal(60, 16))
run_app(app, [
    lambda app: app.spawn(ask(app)),
    *[KeyEvent(key=c, char=c) for c in "ada"],
    KeyEvent(key="u", alt=True),        # Alt+U ticks "Upper case"
    KeyEvent(key="enter"),              # the default button: OK
    Until(lambda app: answers),
])
assert answers == ["ADA"]
```

## Validation

[`valid()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogvalid) is asked before OK closes the dialog.
Return False to keep it up with what the user typed; say why yourself.

```python
from typing import Any

from navml.widgets.dialog.dialog import Dialog


class PortDialog(Dialog):
    def valid(self) -> bool:
        text = self.port.value.strip()
        if text.isdigit() and 0 < int(text) < 65536:
            return True
        self.prompt = "A port is a number from 1 to 65535."
        self.port.entry.focus()
        return False

    def accept(self) -> Any:
        return int(self.port.value)
```

Asking before a dismissal (Esc, the close icon, a click outside) is
[`must_ask()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogmust_ask) and
[`ask_to_close()`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogask_to_close), the same pair a window has
(see [Windows and menus](10-windows-and-menus.md#asking-before-closing)).

From Python, [`close(result)`](../../reference/navml/widgets/dialog/dialog/dialog.md#dialogclose) closes a dialog with
that answer.

## Four rules

- **A handler starts a dialog; it does not wait for one.** `self.spawn(self.work())`, then `await dialog.execute()`
  inside `work`.
- **A dialog's geometry is bound.** Set `modal_width`/`modal_height`, never `width`/`height`: a literal size is
  overwritten to full screen when the dialog is shown, and assigning over the base's binding raises.
- **A derived dialog's controls come after its base's buttons in the tree.** `Dialog` moves its own buttons to the end
  of the tab order; a dialog with its own buttons lists them in `buttons_row`.
- **Effects go in `mounted()`, not `__init__`**, since a dialog is removed when it closes and that disposes them.

## Layouts

A layout places its children; they take no `x`/`y`/`anchors`. Each child asks for room with style hints: `basis`
(cells), `grow` (share of what is left, 1 by default).

```nml
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.layout.horizontal_layout import HorizontalLayout

TwoLists(HorizontalLayout):
    spacing: 1

    ListViewer:
        id: left
        style:
            basis: 20
            grow: 0

    ListViewer:
        id: right
```

`HorizontalLayout`, `VerticalLayout`, `GridLayout`, `DockLayout` and `StackLayout` live in `navml/widgets/layout/`.
