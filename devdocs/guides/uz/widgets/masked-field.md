<!-- source: 36b89890519f -->
# MaskedField

Yonma-yon turgan sarlavha va [MaskedLine](masked-line.md): qatʼiy oʻrinlardagi raqamlar va boshqa hech narsa.
[Field](field.md) ning shakli, tarix tugmasisiz.

![Muloqot oynasidagi vaqtni saqlayotgan niqobli maydon](../../en/widgets/shots/masked-field.svg)

## Belgilashda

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

## Python da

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

`value` ichkaridagi satrga (`field.entry.value`) ikki yoʻnalishda ham yetib boradi.

## Xususiyatlar

| Xususiyat | Standart | Nima u |
|---|---|---|
| `value` | `""` | Satrdagi matn (`entry.value` ning taxallusi). |
| `label_text` | `""` | Bitta `~A~` boʻlagi bor sarlavha. |
| `label_width` | `12` | Satr boshlanishidan oldin sarlavha egallaydigan ustunlar. |
| `mask` | `""` | Shakl: `9` -- raqam oʻrni, qolgan har qanday belgi -- oʻzgarmas belgi. |
| `base` | `10` | Oʻrin qaysi raqamlarni qabul qilishi, `0` dan `base - 1` gacha. |
| `page_keys` | `True` | PgUp va PgDn satrni oʻnga oʻzgartiradimi yoki tashqariga uzatiladimi. |
| `key` | `""` | Maydonlarini toʻldirib, keyin yigʻib oladigan sahifa uchun maydon nomi boʻyicha nimani tahrirlashi. |

Uning qismlarida id lar bor: `caption` (`Label`) va `entry` (`MaskedLine`).

## Tugmalar

Alt+harf klaviaturani satrga qoʻyadi; qolgan har bir tugma [MaskedLine](masked-line.md) niki.

## Shuningdek qarang

- [`MaskedField` kutubxona maʼlumotnomasida](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Muloqot oynalari va boshqaruv elementlari](../09-dialogs-and-controls.md)
