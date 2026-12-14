# Label

A caption that belongs to the control beside it: Turbo Vision's `TLabel`. Its marked letter, or a click on it,
puts the keyboard in the control its `link` names, and it lights up while that control has the keyboard.

![Two labels beside two input lines in a dialog](shots/label.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a user and a host.
LoginDialog(Dialog):
    modal_width: 40
    modal_height: 10
    title: "Log in"

    Label:
        x: 2
        y: 2
        width: 8
        text: "~U~ser"
        link: user

    InputLine:
        id: user
        x: 11
        y: 2
        anchors:
            right: 2

    Label:
        x: 2
        y: 4
        width: 8
        text: "~H~ost"
        link: host

    InputLine:
        id: host
        x: 11
        y: 4
        anchors:
            right: 2
```

`link` takes an `id` from the same document. A caption and its line side by side is common enough to have a widget
of its own: [Field](field.md).

## In Python

<!-- shot: 46x12 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Log in", modal_width=40, modal_height=10)
    user = InputLine(parent=dialog, x=11, y=2, width=27, value="juris")
    host = InputLine(parent=dialog, x=11, y=4, width=27)
    Label(parent=dialog, x=2, y=2, width=8, text="~U~ser", link=user)
    Label(parent=dialog, x=2, y=4, width=8, text="~H~ost", link=host)
    return dialog
```

## Properties

| Property | Default | What it is |
|---|---|---|
| `text` | `""` | The caption, with one `~A~` run marking the letter that reaches it. |
| `align` | `"left"` | `left`, `center` or `right`. |
| `link` | `None` | The control this caption belongs to; in markup, an `id` from the same document. |

## Keys

| Key | What it does |
|---|---|
| Alt+letter | Puts the keyboard in the linked control, the letter being the one `~` marks |

A click on the label does the same. The label itself never takes the keyboard.

## See also

- [`Label` in the reference](../../../reference/navml/widgets/dialog/label/label.md#label)
- [Field](field.md), [StaticText](static-text.md), [InputLine](input-line.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
