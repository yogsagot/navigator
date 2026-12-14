<!-- source: 9a294b3f4fbf -->
# DateField

Надпись, строка с датой и кнопка `▐↓▌`, которая раскрывает календарь, чтобы выбрать дату из него: это
[Field](field.md), у которого кнопка истории -- [DateButton](date-button.md). Строка -- это
[MaskedLine](masked-line.md) с цифрами в тех позициях, которые им отводит `date_format`.

![Поле даты со значением 15-03-2026 в диалоге](../../en/widgets/shots/date-field.svg)

## В разметке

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

В отличие от [Field](field.md), у `DateField` нет собственной высоты: пишите `height: 1`. `value` -- это текст
строки в написании `date_format`. Задайте его из Python (`dialog.due.value = "15-03-2026"`) и читайте обратно так же;
`datetime.datetime.strptime(value, format)` превращает его в дату.

## На Python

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

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `label_text` | `""` | Надпись с одним фрагментом `~A~`. |
| `label_width` | `12` | Сколько столбцов занимает надпись до начала строки. |
| `date_format` | `"%d-%m-%Y"` | Как строка записывает дату, в директивах `strftime`. |
| `value` | `""` | Текст в строке (псевдоним `value` её `MaskedLine`). |

У её дочерних элементов есть id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и `picker`
([DateButton](date-button.md)).

## Клавиши

| Клавиша | Что делает |
|---|---|
| цифры | Вводятся поверх позиций, которые им отводит формат |
| Up, Down | Изменяют дату на шаг позиции под кареткой: день или десять, месяц или десять, год -- вплоть до тысячи |
| Alt+Down | Раскрывает календарь |
| Alt+буква | Отмеченная буква надписи переводит фокус на строку |

Шаг переносится, как в календаре: `31-10-2026` плюс день -- это `01-11-2026`.

## См. также

- [`DateField` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/date_field/date_field.md#datefield)
- [DateButton](date-button.md), [TimeField](time-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
