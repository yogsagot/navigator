<!-- source: 36b89890519f -->
# MaskedField

Eine Beschriftung und eine [MaskedLine](masked-line.md) nebeneinander: Ziffern an festen Stellen und sonst nichts. Die
Form eines [Field](field.md), ohne die Verlaufsschaltfläche.

![Ein maskiertes Feld in einem Dialog, das eine Uhrzeit enthält](../../en/widgets/shots/masked-field.svg)

## In Markup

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

`value` erreicht die Zeile darin (`field.entry.value`) in beide Richtungen.

## Eigenschaften

| Eigenschaft | Standard | Bedeutung |
|---|---|---|
| `value` | `""` | Der Text in der Zeile (ein Alias für `entry.value`). |
| `label_text` | `""` | Die Beschriftung, mit einem `~A~`-Abschnitt. |
| `label_width` | `12` | Die Spalten, die die Beschriftung einnimmt, bevor die Zeile beginnt. |
| `mask` | `""` | Die Form: `9` ist der Platz einer Ziffer, alles andere ein festes Zeichen. |
| `base` | `10` | Welche Ziffern eine Stelle annimmt, `0` bis `base - 1`. |
| `page_keys` | `True` | Ob PgUp und PgDn die Zeile um zehn weiterzählen oder nach außen weitergereicht werden. |
| `key` | `""` | Was das Feld bearbeitet, nach Namen, für eine Seite, die ihre Felder vorbelegt und einsammelt. |

Seine Teile haben ids: `caption` (das `Label`) und `entry` (die `MaskedLine`).

## Tasten

Alt+Buchstabe bringt die Tastatur in die Zeile; alle anderen Tasten gehören der [MaskedLine](masked-line.md).

## Siehe auch

- [`MaskedField` in der Bibliotheksreferenz](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialoge und Steuerelemente](../09-dialogs-and-controls.md)
