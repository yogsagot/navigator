<!-- source: 2238d4e7a151 -->
# TimeField

Надпис, ред, съдържащ час, и бутонът `▐↓▌`, който разгъва циферблат за избор на час: [Field](field.md), чийто бутон
за история е [TimeButton](time-button.md). Редът е [MaskedLine](masked-line.md) с цифри на местата, които
`time_format` им отрежда.

![Поле за час, съдържащо 09:30:00, в диалогов прозорец](../../en/widgets/shots/time-field.svg)

## В маркирането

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

Както [DateField](date-field.md), `TimeField` няма собствена височина: напишете `height: 1`. `value` е текстът на
реда в изписването на `time_format`; задайте го, след като полето е изградено.

12-часов формат (`%I:%M %p`) се чете и пише с `am`/`pm`; формат без `%S` изпуска секундите и от циферблата.

## В Python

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

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `label_text` | `""` | Надписът, с една последователност `~A~`. |
| `label_width` | `12` | Колко колони заема надписът, преди да започне редът. |
| `time_format` | `"%H:%M:%S"` | Как редът изписва час, с директивите на `strftime`. |
| `value` | `""` | Текстът в реда (псевдоним на `value` на неговия `MaskedLine`). |

Дъщерните му уиджети имат id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) и `picker`
([TimeButton](time-button.md)).

## Клавиши

| Клавиш | Какво прави |
|---|---|
| цифри | Въвеждат се върху местата, които форматът им отрежда |
| Up, Down | Променят часа с позицията под текстовия курсор, като се превърта в кръг през денонощието |
| Alt+Down | Разгъва циферблата |
| Alt+буква | Отбелязаната буква на надписа фокусира реда |

Стъпките се пренасят като при часовник: `23:59:30` плюс една минута е `00:00:30`.

## Вижте също

- [`TimeField` в справочника на библиотеката](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
