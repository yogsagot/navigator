# ChoiceField

A caption, a [ChoiceLine](choice-line.md) and the `▐↓▌` button that drops its choices, in one row: a
[Field](field.md) whose value can only be one of a fixed list. Markup alone, a `HorizontalLayout` of three.

![Two choice fields in a dialog, owner "root" and group "staff"](shots/choice-field.svg)

## In markup

```nml
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog

#: Give a file to another user and group.
OwnerDialog(Dialog):
    modal_width: 44
    modal_height: 10
    title: "Owner"

    ChoiceField:
        id: owner
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~O~wner"
        label_width: 8
        choices: ["root", "daemon", "www-data", "nobody"]

    ChoiceField:
        id: group
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~G~roup"
        label_width: 8
        choices: ["root", "staff", "users"]
```

## In Python

<!-- shot: 50x12 -->
```python
from navml.widgets.dialog.choice_field import ChoiceField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Owner", modal_width=44, modal_height=10)
    owner = ChoiceField(parent=dialog, x=2, y=2, width=40, label_text="~O~wner", label_width=8)
    owner.choices = ["root", "daemon", "www-data", "nobody"]
    owner.value = "root"
    group = ChoiceField(parent=dialog, x=2, y=4, width=40, label_text="~G~roup", label_width=8)
    group.choices = ["root", "staff", "users"]
    group.value = "staff"
    return dialog
```

`value` and `choices` are aliases of the line's and the button's, so a caller never reaches inside:
`dialog.owner.value`. An alias reaches its target only once the field has built its children, so set them after
constructing it, not as constructor keywords.

## Properties

| Property | Default | What it is |
|---|---|---|
| `label_text` | `""` | The caption, with one `~A~` letter that focuses the line. |
| `label_width` | `12` | The columns the caption takes before the line. |
| `value` | `""` | The text in the line: one of `choices`, or what it was seeded with. |
| `choices` | `[]` | What the button drops. |
| `key` | `""` | What it edits, by name, for a page that seeds and collects its fields. |

It is one row high; do not write `height: 1` under it. The children are `caption`, `entry` and `history`.

## Keys

As [ChoiceLine](choice-line.md)'s: every key but Tab, Shift+Tab, Esc, Up, Down and Alt+letter drops the list, a
printable one searching it. Alt and the caption's letter put the keyboard in the line.

## See also

- [`ChoiceField` in the reference](../../../reference/navml/widgets/dialog/choice_field/choice_field.md#choicefield)
- [ChoiceLine](choice-line.md), [Field](field.md), [DropDown](drop-down.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
