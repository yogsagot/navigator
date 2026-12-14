# Field

A caption and the line it names, side by side, with an optional `▐↓▌` button that drops the lines typed before:
a [Label](label.md), an [InputLine](input-line.md) and a [History](history-list.md) button in a row. The way most
dialogs ask for one line of text.

![Two fields in a dialog, the first with a history button](shots/field.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Connect to a server.
ConnectDialog(Dialog):
    modal_width: 50
    modal_height: 11
    title: "Connect"

    Field:
        id: host
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~H~ost"
        label_width: 8
        history_id: "connect_host"

    Field:
        id: user
        y: 4
        anchors:
            left: 2
            right: 2
        label_text: "~U~ser"
        label_width: 8
```

A field is one row high; do not write `height: 1`. Lines typed into fields of one `history_id` are offered by all of
them; OK records the line, Cancel does not.

## In Python

<!-- shot: 56x13 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field


def example() -> Dialog:
    dialog = Dialog(title="Connect", modal_width=50, modal_height=11)
    host = Field(parent=dialog, x=2, y=2, width=46, label_text="~H~ost", label_width=8,
                 history_id="connect_host")
    host.value = "example.org"
    user = Field(parent=dialog, x=2, y=4, width=46, label_text="~U~ser", label_width=8)
    user.choices = ["root", "juris"]          # a fixed list instead of a history
    return dialog
```

`value` reaches the line inside (`field.entry.value`) both ways; read it from `accept()`.

## Properties

| Property | Default | What it is |
|---|---|---|
| `value` | `""` | The text in the line (an alias of `entry.value`). |
| `label_text` | `""` | The caption, with one `~A~` run. |
| `label_width` | `12` | The columns the caption takes before the line begins. |
| `history_id` | `""` | The history the line remembers into; naming one shows the `▐↓▌` button, which takes three columns. |
| `choices` | `[]` | A fixed list the button drops instead of a history. |
| `key` | `""` | What the field edits, by name, for a page that seeds and collects its fields. |

Its parts have ids: `caption` (the `Label`), `entry` (the `InputLine`) and `history` (the button).

## Keys

| Key | What it does |
|---|---|
| Alt+letter | Puts the keyboard in the line, the letter being the one the caption marks |
| Down | Drops the history or the choices |

Every other key is the [InputLine](input-line.md)'s.

## See also

- [`Field` in the reference](../../../reference/navml/widgets/dialog/field/field.md#field)
- [InputLine](input-line.md), [Label](label.md), [HistoryList](history-list.md), [MaskedField](masked-field.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
