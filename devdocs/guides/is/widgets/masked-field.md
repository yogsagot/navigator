<!-- source: 36b89890519f -->
# MaskedField

Yfirskrift og [MaskedLine](masked-line.md) hlið við hlið: tölustafir á föstum stöðum og ekkert annað. Lögun [Field](field.md), án ferilshnappsins.

![Grímureitur í svarglugga sem geymir tíma](../../en/widgets/shots/masked-field.svg)

## Í ívafi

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

## Í Python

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

`value` nær í línuna innan í (`field.entry.value`) í báðar áttir.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `value` | `""` | Textinn í línunni (samnefni fyrir `entry.value`). |
| `label_text` | `""` | Yfirskriftin, með einni `~A~`-runu. |
| `label_width` | `12` | Dálkarnir sem yfirskriftin tekur áður en línan byrjar. |
| `mask` | `""` | Lögunin: `9` er staður fyrir tölustaf, allt annað er bókstaflegt tákn. |
| `base` | `10` | Hvaða tölustafi staður tekur við, `0` til `base - 1`. |
| `page_keys` | `True` | Hvort PgUp og PgDn færa línuna um tíu, eða senda lykilinn áfram út á við. |
| `key` | `""` | Það sem reiturinn breytir, eftir nafni, fyrir síðu sem gefur reitum sínum upphafsgildi og safnar þeim saman. |

Hlutar hans hafa auðkenni: `caption` (`Label`) og `entry` (`MaskedLine`).

## Lyklar

Alt+stafur setur lyklaborðið í línuna; allir aðrir lyklar tilheyra [MaskedLine](masked-line.md).

## Sjá einnig

- [`MaskedField` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Svargluggar og stýringar](../09-dialogs-and-controls.md)
