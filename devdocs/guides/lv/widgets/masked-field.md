<!-- source: 36b89890519f -->
# MaskedField

Paraksts un [MaskedLine](masked-line.md) blakus viens otram: cipari fiksētās vietās un nekas cits. [Field](field.md)
forma bez vēstures pogas.

![Maskēts lauks dialogā ar laiku](../../en/widgets/shots/masked-field.svg)

## Iezīmēšanā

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

`value` sasniedz rindu iekšpusē (`field.entry.value`) abos virzienos.

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `value` | `""` | Teksts rindā (`entry.value` aizstājvārds). |
| `label_text` | `""` | Paraksts ar vienu `~A~` posmu. |
| `label_width` | `12` | Kolonnas, ko aizņem paraksts, pirms sākas rinda. |
| `mask` | `""` | Forma: `9` ir cipara vieta, viss pārējais ir literālis. |
| `base` | `10` | Kurus ciparus vieta pieņem, no `0` līdz `base - 1`. |
| `page_keys` | `True` | Vai PgUp un PgDn maina rindu par desmit, vai nodod tālāk uz āru. |
| `key` | `""` | Ko lauks rediģē, pēc nosaukuma, lapai, kas iestata un savāc savus laukus. |

Tā daļām ir id: `caption` (`Label`) un `entry` (`MaskedLine`).

## Taustiņi

Alt+burts novieto tastatūru rindā; visi pārējie taustiņi ir [MaskedLine](masked-line.md) taustiņi.

## Skatīt arī

- [`MaskedField` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialogi un vadīklas](../09-dialogs-and-controls.md)
