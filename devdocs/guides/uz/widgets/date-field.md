<!-- source: 9a294b3f4fbf -->
# DateField

Sarlavha, sana saqlaydigan satr va sanani tanlash uchun taqvimni ochadigan `▐↓▌` tugmasi: [Field](field.md),
uning tarix tugmasi esa [DateButton](date-button.md). Satr -- bu `date_format` belgilagan oʻrinlarda raqamlar
turadigan [MaskedLine](masked-line.md).

![Muloqot oynasidagi 15-03-2026 sanasini saqlayotgan sana maydoni](../../en/widgets/shots/date-field.svg)

## Belgilashda

```nml
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog

#: Ask when a task is due.
DueDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Due date"

    DateField:
        id: due
        x: 2
        y: 2
        width: 26
        height: 1
        label_text: "~D~ue on"
        label_width: 10
        date_format: "%d-%m-%Y"
```

[Field](field.md) dan farqli oʻlaroq, `DateField` ning oʻz balandligi yoʻq: `height: 1` deb yozing. `value` -- satrdagi
matn, `date_format` dagi yozilishda. Uni Python dan boshlangʻich qiymat bilan toʻldiring
(`dialog.due.value = "15-03-2026"`) va xuddi shu yoʻl bilan oʻqing; `datetime.datetime.strptime(value, format)` uni
sanaga aylantiradi.

## Python da

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.date_field import DateField
from navml.widgets.dialog.dialog import Dialog


def example() -> Dialog:
    dialog = Dialog(title="Due date", modal_width=40, modal_height=8)
    due = DateField(parent=dialog, x=2, y=2, width=26, height=1, label_text="~D~ue on", label_width=10,
                    date_format="%d-%m-%Y")
    due.value = "15-03-2026"    # an alias of the line's value: set once the field is built
    return dialog
```

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `label_text` | `""` | Bitta `~A~` boʻlagi bor sarlavha. |
| `label_width` | `12` | Satr boshlanishidan oldin sarlavha nechta ustun egallashi. |
| `date_format` | `"%d-%m-%Y"` | Satr sanani qanday yozishi, `strftime` direktivalarida. |
| `value` | `""` | Satrdagi matn (uning `MaskedLine` idagi `value` ning taxallusi). |

Uning bola vidjetlarida id lar bor: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) va
`picker` ([DateButton](date-button.md)).

## Tugmalar

| Tugma | Nima qiladi |
|---|---|
| raqamlar | Format belgilagan oʻrinlar ustiga teriladi |
| Up, Down | Sanani karet ostidagi oʻrin boʻyicha oʻzgartiradi: bir yoki oʻn kun, bir yoki oʻn oy, bir yildan ming yilgacha |
| Alt+Down | Taqvimni ochadi |
| Alt+harf | Sarlavhaning belgilangan harfi satrga fokus beradi |

Oʻzgartirish taqvimdagidek oʻtkaziladi: `31-10-2026` ga bir kun qoʻshilsa, `01-11-2026` boʻladi.

## Shuningdek qarang

- [`DateField` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
