# MaskedField

A caption and a [MaskedLine](masked-line.md) side by side: digits in fixed places, and nothing else.
[Field](field.md)'s shape, without the history button.

![A masked field in a dialog holding a time](shots/masked-field.svg)

## In markup

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField

#: When to start.
StartDialog(Dialog):
    modal_width: 36
    modal_height: 9
    title: "Start"

    MaskedField:
        id: when
        y: 2
        anchors:
            left: 2
            right: 2
        label_text: "~A~t"
        label_width: 6
        mask: "99:99"
```

## In Python

<!-- shot: 42x11 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.masked_field import MaskedField


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=36, modal_height=9)
    when = MaskedField(parent=dialog, x=2, y=2, width=13, label_text="~A~t", label_width=6, mask="99:99")
    when.value = "23:59"
    return dialog
```

`value` reaches the line inside (`field.entry.value`) both ways.

## Properties

| Property | Default | What it is |
|---|---|---|
| `value` | `""` | The text in the line (an alias of `entry.value`). |
| `label_text` | `""` | The caption, with one `~A~` run. |
| `label_width` | `12` | The columns the caption takes before the line begins. |
| `mask` | `""` | The shape: `9` a digit's place, anything else a literal. |
| `base` | `10` | Which digits a place takes, `0` to `base - 1`. |
| `page_keys` | `True` | Whether PgUp and PgDn step the line by ten, or pass on outward. |
| `key` | `""` | What the field edits, by name, for a page that seeds and collects its fields. |

Its parts have ids: `caption` (the `Label`) and `entry` (the `MaskedLine`).

## Keys

Alt+letter puts the keyboard in the line; every other key is the [MaskedLine](masked-line.md)'s.

## See also

- [`MaskedField` in the reference](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogs and controls](../09-dialogs-and-controls.md)
