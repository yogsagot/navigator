# ChoiceLine

A line that is chosen into, never typed into: its text can only come from a fixed list, which the `▐↓▌` button
beside it drops. It looks and takes the focus like an [InputLine](input-line.md), so a typo cannot happen. Most
dialogs use it through [ChoiceField](choice-field.md), which adds the caption and the button.

![A choice line holding "root", with its drop button](shots/choice-line.svg)

## In markup

The list belongs to the button, a `History` given `choices` and linked to the line:

```nml
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label

#: Give a file to another user.
OwnerDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Owner"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~O~wner"
        link: owner

    ChoiceLine:
        id: owner
        x: 11
        y: 2
        width: 24

    History:
        x: 35
        y: 2
        width: 3
        height: 1
        link: owner
        choices: ["root", "daemon", "www-data", "nobody"]
```

## In Python

<!-- shot: 46x10 -->
```python
from navml.widgets.dialog.choice_line import ChoiceLine
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=40, modal_height=8)
    owner = ChoiceLine(parent=dialog, x=11, y=2, width=24, value="root")
    History(parent=dialog, x=35, y=2, width=3, height=1, link=owner,
            choices=["root", "daemon", "www-data", "nobody"])
    Label(parent=dialog, x=2, y=2, width=8, text="~O~wner", link=owner)
    return dialog
```

`owner.drop()` drops the list from code; `owner.value` is the choice.

## Properties

`ChoiceLine` adds no property to [InputLine](input-line.md)'s: `value` is the text, one of the button's `choices`
or what it was seeded with. The list is the linked `History`'s `choices`.

## Keys

| Key | What it does |
|---|---|
| Any key but these below, Enter included | Drop the list; a printable key also starts its search, so `ro` lands on `root` |
| Tab, Shift+Tab, Esc, Alt+letter | Left to the dialog |
| Up, Down | Left to the dialog |

A click drops the list too; a paste is refused. In the dropped list, Enter or a double click takes the entry and Esc
leaves the line as it was.

## See also

- [`ChoiceLine` in the reference](../../../reference/navml/widgets/dialog/choice_line/choice_line.md#choiceline)
- [ChoiceField](choice-field.md), [HistoryList](history-list.md), [DropDown](drop-down.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
