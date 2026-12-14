<!-- source: 36b89890519f -->
# MaskedField

Надпись и [MaskedLine](masked-line.md) рядом: цифры на фиксированных местах, и больше ничего. Устроен как
[Field](field.md), но без кнопки истории.

![Поле с маской в диалоге, содержащее время](../../en/widgets/shots/masked-field.svg)

## В разметке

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

## На Python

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

`value` доходит до строки внутри (`field.entry.value`) в обе стороны.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `value` | `""` | Текст в строке (псевдоним `entry.value`). |
| `label_text` | `""` | Надпись с одним фрагментом `~A~`. |
| `label_width` | `12` | Столбцы, которые занимает надпись до начала строки. |
| `mask` | `""` | Форма: `9` -- место для цифры, всё остальное -- литерал. |
| `base` | `10` | Какие цифры принимает место, от `0` до `base - 1`. |
| `page_keys` | `True` | Изменяют ли PgUp и PgDn строку на десять или передаются наружу. |
| `key` | `""` | Что поле редактирует, по имени, для страницы, которая заполняет и собирает свои поля. |

У его частей есть id: `caption` (`Label`) и `entry` (`MaskedLine`).

## Клавиши

Alt+буква переводит клавиатуру в строку; все остальные клавиши -- те же, что у [MaskedLine](masked-line.md).

## См. также

- [`MaskedField` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/masked_field/masked_field.md#maskedfield)
- [MaskedLine](masked-line.md), [Field](field.md), [DateField](date-field.md), [TimeField](time-field.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
