<!-- source: 36b89890519f -->
# MaskedField

Ýazgy we [MaskedLine](masked-line.md) ýanaşyk: belli ýerlerde sanlar, başga hiç zat. [Field](field.md)-yň şekli, taryh düwmesiz.

![Dialog penjiresinde wagt saklaýan maskaly meýdan](../../en/widgets/shots/masked-field.svg)

## Belgilemede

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

## Python-da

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

`value` içindäki setire (`field.entry.value`) iki tarapa-da ýetýär.

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `value` | `""` | Setirdäki tekst (`entry.value`-nyň lakamy). |
| `label_text` | `""` | Bir `~A~` bölekli ýazgy. |
| `label_width` | `12` | Setir başlamazdan öň ýazgynyň eýeleýän sütünleri. |
| `mask` | `""` | Şekil: `9` sanyň ýeri, beýleki islendik zat üýtgemeýän nyşan. |
| `base` | `10` | Bir ýeriň kabul edýän sanlary, `0`-dan `base - 1`-e çenli. |
| `page_keys` | `True` | PgUp we PgDn setiri on ädim üýtgedýärmi ýa-da daşaryk geçirilýärmi. |
| `key` | `""` | Öz meýdanlaryna başlangyç baha berýän we olary ýygnaýan sahypa üçin meýdanyň ady boýunça redaktirleýän zady. |

Onuň bölekleriniň id-leri bar: `caption` (`Label`) we `entry` (`MaskedLine`).

## Düwmeler

Alt+harp klawiaturany setire geçirýär; beýleki düwmeleriň hemmesi [MaskedLine](masked-line.md)-yňkydyr.

## Şeýle hem serediň

- [`MaskedField` kitaphana salgylanmasynda](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Dialog penjireleri we dolandyryş elementleri](../09-dialogs-and-controls.md)
