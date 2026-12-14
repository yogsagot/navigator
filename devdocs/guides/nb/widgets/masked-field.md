<!-- source: 36b89890519f -->
# MaskedField

En tekst og en [MaskedLine](masked-line.md) side ved side: sifre på faste plasser, og ingenting annet. Formen til et
[Field](field.md), uten historikknappen.

![Et maskert felt i en dialogboks som holder et klokkeslett](../../en/widgets/shots/masked-field.svg)

## I markering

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

`value` når linjen inni (`field.entry.value`) begge veier.

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `value` | `""` | Teksten i linjen (et alias for `entry.value`). |
| `label_text` | `""` | Teksten, med én `~A~`-markering. |
| `label_width` | `12` | Kolonnene teksten tar før linjen begynner. |
| `mask` | `""` | Formen: `9` er plassen til et siffer, alt annet en bokstavelig verdi. |
| `base` | `10` | Hvilke sifre en plass tar, `0` til `base - 1`. |
| `page_keys` | `True` | Om PgUp og PgDn endrer linjen med ti, eller sendes videre utover. |
| `key` | `""` | Det feltet redigerer, ved navn, for en side som gir feltene sine startverdier og samler dem inn. |

Delene har id-er: `caption` (`Label`) og `entry` (`MaskedLine`).

## Taster

Alt+bokstav setter tastaturet i linjen; alle andre taster er [MaskedLine](masked-line.md) sine.

## Se også

- [`MaskedField` i bibliotekreferansen](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogbokser og kontroller](../09-dialogs-and-controls.md)
