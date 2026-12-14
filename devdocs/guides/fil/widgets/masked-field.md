<!-- source: 36b89890519f -->
# MaskedField

Caption at isang [MaskedLine](masked-line.md), magkatabi: mga digit sa nakapirming mga puwesto, at wala nang iba. Ang
hugis ng [Field](field.md), walang button ng kasaysayan.

![Masked field sa isang dialog box na may hawak na oras](../../en/widgets/shots/masked-field.svg)

## Sa markup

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

## Sa Python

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

Naaabot ng `value` ang linya sa loob (`field.entry.value`) sa parehong direksyon.

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `value` | `""` | Ang teksto sa linya (alias ng `entry.value`). |
| `label_text` | `""` | Ang caption, may isang `~A~` na bahagi. |
| `label_width` | `12` | Ang mga column na kinukuha ng caption bago magsimula ang linya. |
| `mask` | `""` | Ang hugis: ang `9` ay puwesto ng digit, literal ang anumang iba. |
| `base` | `10` | Kung aling mga digit ang tinatanggap ng puwesto, `0` hanggang `base - 1`. |
| `page_keys` | `True` | Kung inihahakbang ng PgUp at PgDn ang linya nang sampu-sampu, o ipinapasa palabas. |
| `key` | `""` | Ang ine-edit ng field, ayon sa pangalan, para sa pahinang nagbibigay ng panimulang value at kumukolekta ng mga field nito. |

May mga id ang mga bahagi nito: `caption` (ang `Label`) at `entry` (ang `MaskedLine`).

## Mga key

Inilalagay ng Alt+titik ang keyboard sa linya; sa [MaskedLine](masked-line.md) ang bawat iba pang key.

## Tingnan din

- [`MaskedField` sa sanggunian ng library](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
