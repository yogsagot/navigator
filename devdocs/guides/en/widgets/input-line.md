# InputLine

One line of editable text with a caret: Turbo Vision's `TInputLine`. Usually it sits in a dialog, often inside a
[Field](field.md), which adds a caption and a history button.

![An input line in a dialog, holding "readme.txt"](shots/input-line.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask for a new name.
RenameDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Rename"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~N~ew name"
        link: new_name

    InputLine:
        id: new_name
        x: 13
        y: 2
        anchors:
            right: 2
        max_length: 255
```

`value` is seeded, never bound: the widget assigns it at every keystroke. Give a starting text from Python
(`dialog.new_name.value = "readme.txt"`) or as a constructor keyword.

## In Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    dialog = Dialog(title="Rename", modal_width=40, modal_height=8)
    name = InputLine(parent=dialog, x=13, y=2, width=25, value="readme.txt", max_length=255)
    Label(parent=dialog, x=2, y=2, width=10, text="~N~ew name", link=name)
    return dialog
```

Read the text back from `accept()` or after the dialog answers: `name.value`.

## Properties

| Property | Default | What it is |
|---|---|---|
| `value` | `""` | The text. Seeded, never bound. |
| `max_length` | `0` | The longest text it accepts; `0` for no limit. |
| `password` | `False` | Shows every character as `*` and copies nothing of it. |

## Keys

| Key | What it does |
|---|---|
| Left, Right, Home, End | Move the caret; Ctrl+Left/Right by words; with Shift, select |
| Backspace, Delete | Delete a character, or the selection |
| Ctrl+Insert, Ctrl+C | Copy the selection |
| Shift+Insert, Ctrl+V | Paste |
| Down | Drop the history, when the line has one |

A press puts the caret under the pointer, a drag selects and a double click selects a word.

## See also

- [`InputLine` in the reference](../../../reference/navml/widgets/dialog/input_line/input_line.md#inputline)
- [Field](field.md), [MaskedLine](masked-line.md), [HexLine](hex-line.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
