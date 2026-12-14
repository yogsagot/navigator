<!-- source: 36b89890519f -->
# MaskedField

En tekst og en [MaskedLine](masked-line.md) side om side: cifre på faste pladser og intet andet.
[Field](field.md)'s form, uden historikknappen.

![Et maskeret felt i en dialogboks med et klokkeslæt](../../en/widgets/shots/masked-field.svg)

## I markup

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

`value` når linjen indeni (`field.entry.value`) begge veje.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `value` | `""` | Teksten i linjen (et alias for `entry.value`). |
| `label_text` | `""` | Teksten, med ét `~A~`-afsnit. |
| `label_width` | `12` | De kolonner, teksten optager, før linjen begynder. |
| `mask` | `""` | Formen: `9` er et ciffers plads, alt andet et fast tegn. |
| `base` | `10` | Hvilke cifre en plads tager imod, `0` til `base - 1`. |
| `page_keys` | `True` | Om PgUp og PgDn flytter linjen med ti eller sender tasten videre udad. |
| `key` | `""` | Hvad feltet redigerer, ved navn, til en side, der sætter og indsamler sine felters værdier. |

Dens dele har id'er: `caption` (`Label`) og `entry` (`MaskedLine`).

## Taster

Alt+bogstav sætter tastaturet i linjen; alle andre taster er [MaskedLine](masked-line.md)'s.

## Se også

- [`MaskedField` i biblioteksreferencen](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogbokse og kontrolelementer](../09-dialogs-and-controls.md)
