<!-- source: 2238d4e7a151 -->
# TimeField

Надпись, строка со временем и кнопка `▐↓▌`, которая выбрасывает циферблат для выбора времени: [Field](field.md), у
которого кнопка истории -- [TimeButton](time-button.md). Строка -- это [MaskedLine](masked-line.md) с цифрами на
местах, которые задаёт `time_format`.

![Поле времени со значением 09:30:00 в диалоге](../../en/widgets/shots/time-field.svg)

## В разметке

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField

#: Ask when the alarm rings.
AlarmDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Alarm"

    TimeField:
        id: rings
        x: 2
        y: 2
        width: 24
        height: 1
        label_text: "~R~ings at"
        label_width: 10
        time_format: "%H:%M:%S"
```

Как и у [DateField](date-field.md), у `TimeField` нет собственной высоты: пишите `height: 1`. `value` -- текст
строки в написании `time_format`; задавайте его, когда поле уже построено.

12-часовой формат (`%I:%M %p`) читается и пишется с `am`/`pm`; формат без `%S` убирает секунды и с циферблата.

## На Python

<!-- shot: 44x10 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.time_field import TimeField


def example() -> Dialog:
    dialog = Dialog(title="Alarm", modal_width=40, modal_height=8)
    rings = TimeField(parent=dialog, x=2, y=2, width=24, height=1, label_text="~R~ings at", label_width=10,
                      time_format="%H:%M:%S")
    rings.value = "09:30:00"    # an alias of the line's value: set once the field is built
    return dialog
```

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `label_text` | `""` | Надпись с одним участком `~A~`. |
| `label_width` | `12` | Сколько столбцов занимает надпись перед началом строки. |
| `time_format` | `"%H:%M:%S"` | Как строка записывает время, в директивах `strftime`. |
| `value` | `""` | Текст в строке (псевдоним `value` её `MaskedLine`). |

У его потомков есть id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и `picker`
([TimeButton](time-button.md)).

## Клавиши

| Клавиша | Что делает |
|---|---|
| цифры | Вводятся поверх мест, которые им отводит формат |
| Up, Down | Изменить время на единицу позиции под кареткой, по кругу суток |
| Alt+Down | Выбросить циферблат |
| Alt+буква | Отмеченная буква надписи передаёт фокус строке |

Изменение переносится, как на часах: `23:59:30` плюс минута -- это `00:00:30`.

## См. также

- [`TimeField` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
