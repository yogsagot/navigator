<!-- source: 36b89890519f -->
# MaskedField

Надпис і [MaskedLine](masked-line.md) поруч: цифри на фіксованих місцях і нічого іншого. Форма [Field](field.md),
але без кнопки історії.

![Поле з маскою в діалозі, що містить час](../../en/widgets/shots/masked-field.svg)

## У розмітці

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

`value` в обидва боки сягає рядка всередині (`field.entry.value`).

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `value` | `""` | Текст у рядку (псевдонім `entry.value`). |
| `label_text` | `""` | Надпис з однією ділянкою `~A~`. |
| `label_width` | `12` | Скільки стовпців займає надпис перед початком рядка. |
| `mask` | `""` | Форма: `9` -- місце для цифри, будь-що інше -- літерал. |
| `base` | `10` | Які цифри приймає місце, від `0` до `base - 1`. |
| `page_keys` | `True` | Чи PgUp і PgDn змінюють рядок на десять, чи передаються назовні. |
| `key` | `""` | Що редагує поле, за назвою, для сторінки, яка заповнює й збирає свої поля. |

Його частини мають ідентифікатори: `caption` (`Label`) і `entry` (`MaskedLine`).

## Клавіші

Alt+літера переводить клавіатуру в рядок; усі інші клавіші належать [MaskedLine](masked-line.md).

## Див. також

- [`MaskedField` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
