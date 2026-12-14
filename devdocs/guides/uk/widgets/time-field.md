<!-- source: 2238d4e7a151 -->
# TimeField

Надпис, рядок із часом і кнопка `▐↓▌`, що розгортає циферблат для вибору часу: [Field](field.md), кнопка історії
якого -- [TimeButton](time-button.md). Рядок -- це [MaskedLine](masked-line.md) з цифрами в позиціях, які задає
`time_format`.

![Поле часу зі значенням 09:30:00 у діалозі](../../en/widgets/shots/time-field.svg)

## У розмітці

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

Як і [DateField](date-field.md), `TimeField` не має власної висоти: напишіть `height: 1`. `value` -- текст рядка в
написанні `time_format`; задайте його, коли поле вже побудовано.

12-годинний формат (`%I:%M %p`) читається й записується з `am`/`pm`; формат без `%S` прибирає секунди й із
циферблата.

## У Python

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

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `label_text` | `""` | Надпис з однією позначкою `~A~`. |
| `label_width` | `12` | Скільки стовпців займає надпис перед початком рядка. |
| `time_format` | `"%H:%M:%S"` | Як рядок записує час, директивами `strftime`. |
| `value` | `""` | Текст у рядку (псевдонім `value` його `MaskedLine`). |

Його дочірні віджети мають id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) і `picker`
([TimeButton](time-button.md)).

## Клавіші

| Клавіша | Що робить |
|---|---|
| цифри | Набираються поверх позицій, які їм дає формат |
| Up, Down | Змінити час на одиницю позиції під курсором введення, по колу в межах доби |
| Alt+Down | Розгорнути циферблат |
| Alt+літера | Позначена літера надпису передає фокус рядку |

Зміна переноситься, як на годиннику: `23:59:30` плюс хвилина -- це `00:00:30`.

## Див. також

- [`TimeField` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
