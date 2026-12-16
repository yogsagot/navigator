<!-- source: 36b89890519f -->
# MaskedField

Sernavek û [MaskedLine](masked-line.md)-ek kêlek bi kêlek: reqem li cihên sabît, û tiştekî din na. Şêweya [Field](field.md)-ê, bê bişkojka dîrokê.

![Qadeke bi mask di diyalogekê de ku demekê digire](../../en/widgets/shots/masked-field.svg)

## Di nîşankirinê de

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

## Di Python-ê de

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

`value` bi her du alîyan digihêje rêza di hundir de (`field.entry.value`).

## Taybetmendî

| Taybetmendî | Pêşdanasîn | Çi ye |
|---|---|---|
| `value` | `""` | Nivîsa di rêzê de (nasnaveke `entry.value`). |
| `label_text` | `""` | Sernav, bi yek beşa `~A~`. |
| `label_width` | `12` | Stûnên ku sernav digire berî ku rêz dest pê bike. |
| `mask` | `""` | Şêwe: `9` cihê reqemekê, her tiştê din tîpeke rasterast (literal). |
| `base` | `10` | Cihek kîjan reqeman digire, ji `0` heta `base - 1`. |
| `page_keys` | `True` | Gelo PgUp û PgDn rêzê deh bi deh diguherînin, an ber bi derve derbas dikin. |
| `key` | `""` | Qad bi navê çi diguherîne, ji bo rûpelekê ku qadên xwe bi cih dike û berhev dike. |

Beşên wê id hene: `caption` (`Label`) û `entry` (`MaskedLine`).

## Bişkojk

Alt+tîp klavyeyê dixe rêzê; hemû bişkojkên din yên [MaskedLine](masked-line.md)-ê ne.

## Binêre jî

- [`MaskedField` di referansa pirtûkxaneyê de](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Diyalog û kontrol](../09-dialogs-and-controls.md)
