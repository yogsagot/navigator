<!-- source: 36b89890519f -->
# MaskedField

Надпис и [MaskedLine](masked-line.md) един до друг: цифри на фиксирани места и нищо друго. Формата на
[Field](field.md), без бутона за история.

![Поле с маска в диалогов прозорец, съдържащо час](../../en/widgets/shots/masked-field.svg)

## В маркирането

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

## В Python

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

`value` стига до реда вътре (`field.entry.value`) и в двете посоки.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `value` | `""` | Текстът в реда (псевдоним на `entry.value`). |
| `label_text` | `""` | Надписът, с една поредица `~A~`. |
| `label_width` | `12` | Колоните, които заема надписът преди началото на реда. |
| `mask` | `""` | Формата: `9` е място за цифра, всичко друго е буквален знак. |
| `base` | `10` | Кои цифри приема едно място, от `0` до `base - 1`. |
| `page_keys` | `True` | Дали PgUp и PgDn променят реда със стъпка десет, или се предават навън. |
| `key` | `""` | Какво редактира полето, по име, за страница, която задава началните стойности на полетата си и ги събира. |

Частите му имат идентификатори: `caption` (`Label`) и `entry` (`MaskedLine`).

## Клавиши

Alt+буква премества клавиатурата в реда; всеки друг клавиш е на [MaskedLine](masked-line.md).

## Вижте също

- [`MaskedField` в справочника на библиотеката](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
