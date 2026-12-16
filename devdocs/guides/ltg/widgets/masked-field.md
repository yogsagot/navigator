<!-- source: 36b89890519f -->
# MaskedField

Paraksts i [MaskedLine](masked-line.md) vīns blokus ūtram: cipari nūteiktuos vītuos i nikas cyts. [Field](field.md)
forma, tikai bez vāsturis pogys.

![Maskāts lauks dialogā ar laiku](../../en/widgets/shots/masked-field.svg)

## Īzeimēšonā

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

## Python kodā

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

`value` sasnīdz īkšejū rindu (`field.entry.value`) obejuos virzīnuos.

## Eipašeibys

| Eipašeiba | Nūklusiejums | Kas tys ir |
|---|---|---|
| `value` | `""` | Teksts rindā (`entry.value` aliass). |
| `label_text` | `""` | Paraksts ar vīnu `~A~` atzeimi. |
| `label_width` | `12` | Kolonys, kurys aizjam paraksts, pyrma suocās rinda. |
| `mask` | `""` | Forma: `9` ir cipara vīta, vyss cyts ir burtiski. |
| `base` | `10` | Kaidus ciparus pījam vīta, nu `0` da `base - 1`. |
| `page_keys` | `True` | Voi PgUp i PgDn maina rindu par desmit, voi palaiž tuos tuoluok uz uorpusi. |
| `key` | `""` | Kū lauks redigej, piec vuorda, lopai, kura sovim laukim dūd vierteibys i jūs savuoc. |

Juo daļom ir id: `caption` (`Label`) i `entry` (`MaskedLine`).

## Tausteni

Alt+burts īlik tastaturu rindā; vysi cyti tausteni ir [MaskedLine](masked-line.md) tausteni.

## Verīs ari

- [`MaskedField` bibliotekys rūkysgruomotā](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogi i vadeiklys](../09-dialogs-and-controls.md)
