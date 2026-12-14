<!-- source: 36b89890519f -->
# MaskedField

Egy felirat és egy [MaskedLine](masked-line.md) egymás mellett: számjegyek rögzített helyeken, és semmi más. A
[Field](field.md) alakja, előzménygomb nélkül.

![Maszkolt mező egy párbeszédablakban, benne egy időponttal](../../en/widgets/shots/masked-field.svg)

## A jelölőnyelvben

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

## Pythonban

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

A `value` mindkét irányban a benne lévő sort éri el (`field.entry.value`).

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `value` | `""` | A sor szövege (az `entry.value` álneve). |
| `label_text` | `""` | A felirat, egy `~A~` szakasszal. |
| `label_width` | `12` | Az oszlopok, amelyeket a felirat a sor kezdete előtt elfoglal. |
| `mask` | `""` | Az alak: a `9` egy számjegy helye, minden más szó szerinti karakter. |
| `base` | `10` | Milyen számjegyeket fogad el egy hely, `0`-tól `base - 1`-ig. |
| `page_keys` | `True` | A PgUp és a PgDn tízzel lépteti-e a sort, vagy kifelé továbbadja őket. |
| `key` | `""` | Amit a mező szerkeszt, név szerint, egy olyan oldal számára, amely kezdőértéket ad a mezőinek és összegyűjti őket. |

Részeinek azonosítója van: `caption` (a `Label`) és `entry` (a `MaskedLine`).

## Billentyűk

Az Alt+betű a billentyűzetet a sorba viszi; minden más billentyű a [MaskedLine](masked-line.md)-é.

## Lásd még

- [`MaskedField` a könyvtári referenciában](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Párbeszédablakok és vezérlőelemek](../09-dialogs-and-controls.md)
