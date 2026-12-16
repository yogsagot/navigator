<!-- source: 36b89890519f -->
# MaskedField

Մակագրություն և [MaskedLine](masked-line.md)՝ կողք կողքի. թվանշաններ՝ հաստատուն տեղերում, և ուրիշ ոչինչ։ [Field](field.md)-ի ձևը՝ առանց պատմության կոճակի։

![Դիմակով դաշտ երկխոսության պատուհանում՝ ժամով](../../en/widgets/shots/masked-field.svg)

## Նշագրման մեջ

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

## Python-ում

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

`value` հատկությունը երկու ուղղությամբ էլ հասնում է ներսի տողին (`field.entry.value`)։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `value` | `""` | Տողի տեքստը (`entry.value`-ի այլանունը)։ |
| `label_text` | `""` | Մակագրությունը՝ մեկ `~A~` հատվածով։ |
| `label_width` | `12` | Սյունակները, որոնք մակագրությունը զբաղեցնում է տողի սկսվելուց առաջ։ |
| `mask` | `""` | Ձևը. `9`-ը թվանշանի տեղ է, մնացած ամեն ինչը՝ բառացի նիշ։ |
| `base` | `10` | Որ թվանշաններն է ընդունում տեղը՝ `0`-ից մինչև `base - 1`։ |
| `page_keys` | `True` | Արդյոք PgUp-ը և PgDn-ը տողը փոխում են տասով, թե փոխանցվում են դեպի դուրս։ |
| `key` | `""` | Ինչ է խմբագրում դաշտը՝ անունով, այն էջի համար, որը լրացնում և հավաքում է իր դաշտերը։ |

Նրա մասերն ունեն id-ներ. `caption` (`Label`-ը) և `entry` (`MaskedLine`-ը)։

## Ստեղներ

Alt+տառը ստեղնաշարը դնում է տողում. մնացած բոլոր ստեղները [MaskedLine](masked-line.md)-ինն են։

## Տե՛ս նաև

- [`MaskedField` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
