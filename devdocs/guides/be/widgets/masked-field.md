<!-- source: 36b89890519f -->
# MaskedField

Подпіс і [MaskedLine](masked-line.md) побач: лічбы ў фіксаваных месцах і больш нічога. Форма [Field](field.md),
толькі без кнопкі гісторыі.

![Поле з маскай у дыялогу, у якім час](../../en/widgets/shots/masked-field.svg)

## У разметцы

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

## У Python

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

`value` у абодва бакі даходзіць да радка ўнутры (`field.entry.value`).

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `value` | `""` | Тэкст у радку (псеўданім `entry.value`). |
| `label_text` | `""` | Подпіс з адным фрагментам `~A~`. |
| `label_width` | `12` | Колькі слупкоў займае подпіс да пачатку радка. |
| `mask` | `""` | Форма: `9` — месца для лічбы, усё іншае — літарал. |
| `base` | `10` | Якія лічбы прымае месца, ад `0` да `base - 1`. |
| `page_keys` | `True` | Ці змяняюць PgUp і PgDn радок на крок у дзесяць, ці перадаюць клавішы вонкі. |
| `key` | `""` | Што поле рэдагуе, па імені, для старонкі, якая задае і збірае значэнні сваіх палёў. |

Яго часткі маюць ідэнтыфікатары: `caption` (`Label`) і `entry` (`MaskedLine`).

## Клавішы

Alt+літара перадае клавіятуру радку; усе астатнія клавішы — клавішы [MaskedLine](masked-line.md).

## Глядзіце таксама

- [`MaskedField` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
