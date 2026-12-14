<!-- source: 36b89890519f -->
# MaskedField

En rubrik och en [MaskedLine](masked-line.md) sida vid sida: siffror på fasta platser, och ingenting annat. Samma
form som [Field](field.md), utan historikknappen.

![Ett maskerat fält i en dialogruta som håller en tid](../../en/widgets/shots/masked-field.svg)

## I märkspråket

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

## I Python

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

`value` når raden inuti (`field.entry.value`) åt båda hållen.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `value` | `""` | Texten i raden (ett alias för `entry.value`). |
| `label_text` | `""` | Rubriken, med en `~A~`-sekvens. |
| `label_width` | `12` | Kolumnerna rubriken tar innan raden börjar. |
| `mask` | `""` | Formen: `9` är en siffras plats, allt annat ett literalt tecken. |
| `base` | `10` | Vilka siffror en plats tar emot, `0` till `base - 1`. |
| `page_keys` | `True` | Om PgUp och PgDn stegar raden med tio, eller skickas vidare utåt. |
| `key` | `""` | Vad fältet redigerar, efter namn, för en sida som ger sina fält startvärden och samlar in dem. |

Dess delar har id:n: `caption` (`Label`) och `entry` (`MaskedLine`).

## Tangenter

Alt+bokstav flyttar tangentbordet till raden; alla andra tangenter hör till [MaskedLine](masked-line.md).

## Se även

- [`MaskedField` i biblioteksreferensen](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
