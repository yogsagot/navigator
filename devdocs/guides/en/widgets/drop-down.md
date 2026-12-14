# DropDown

The box a button drops over a dialog's line: framed, casting a shadow, laid over the dialog as a modal, and taken
down again by Esc, by a choice or by a click past it. It is not a widget you place but the base the library's three
drop-downs share -- [HistoryList](history-list.md) (a list), the [DateButton](date-button.md)'s `Calendar` (a
month) and the [TimeButton](time-button.md)'s `TimePicker` (a clock face) -- and the base of one of your own.

![A choice field with its list of users dropped over the dialog](shots/drop-down.svg)

## In markup

A drop-down is never declared: the button that drops it is. Here a [ChoiceField](choice-field.md)'s `▐↓▌` drops a
`HistoryList` of its `choices`:

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 11
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody", "backup"]
```

## In Python

<!-- shot: 46x13 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=11)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=36, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody", "backup"]
    owner.value = "www-data"
    dialog.owner = owner
    return dialog
```

`dialog.owner.entry.drop()` drops it from code, as a key or a click on the line does.

## A drop-down of your own

Mix `DropDown` in after the view it is, place it with `pin_rect` in screen coordinates and hand it to the
application's `overlay`. `close()` takes it down:

```python
from navkit.widget import Widget
from navml.widgets.dialog.drop_down import DropDown
from navml.widgets.dialog.list_viewer import ListViewer


class ColourList(ListViewer, DropDown):
    """The sixteen colour names, dropped under a line; Enter puts one in it."""

    def __init__(self, line: Widget, **kwargs) -> None:
        super().__init__(**kwargs)
        self.line = line

    async def choose(self) -> bool:
        if self.selected is not None:
            self.line.value = self.selected
        self.close()
        return True


def drop_colours(line: Widget) -> None:
    box = ColourList(line, items=["black", "blue", "green", "cyan"])
    x, y = line.offset()
    box.pin_rect(x + line.x - 1, y + line.y + 1, line.width + 2, 6)
    line.application.overlay(box)
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `close_on_outside_click` | `True` | Whether a click outside closes it, as Esc does. |
| `shadow` | `True` | Casts a window's shadow (a class attribute). |

It is modal from the start: the keyboard stays in it until it closes.

## Keys

| Key | What it does |
|---|---|
| Esc | Close it, choosing nothing |
| Enter, double click | Choose (the view's own `choose()`) |

The view's own keys come first: a `HistoryList` moves with the arrows and searches as you type.

## See also

- [`DropDown` in the reference](../../../reference/navml/widgets/dialog/drop_down/drop_down.md#dropdown)
- [HistoryList](history-list.md), [ChoiceField](choice-field.md), [DateButton](date-button.md),
  [TimeButton](time-button.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
