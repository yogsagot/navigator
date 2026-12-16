<!-- source: 2238d4e7a151 -->
# TimeField

Подпіс, радок з часам і кнопка `▐↓▌`, якая разгортвае цыферблат, каб выбраць час з яго: [Field](field.md), кнопка гісторыі якога — [TimeButton](time-button.md). Радок — гэта [MaskedLine](masked-line.md) з лічбамі ў тых месцах, якія ім адводзіць `time_format`.

![Поле часу з 09:30:00 у дыялогу](../../en/widgets/shots/time-field.svg)

## У разметцы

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

Як і [DateField](date-field.md), `TimeField` не мае ўласнай вышыні: пішыце `height: 1`. `value` — тэкст радка ў напісанні `time_format`; задайце яго, калі поле ўжо пабудаванае.

12-гадзінны фармат (`%I:%M %p`) чытаецца і пішацца з `am`/`pm`; фармат без `%S` прыбірае секунды і з цыферблата.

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

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `label_text` | `""` | Подпіс з адной пазнакай `~A~`. |
| `label_width` | `12` | Колькі слупкоў займае подпіс да пачатку радка. |
| `time_format` | `"%H:%M:%S"` | Як радок запісвае час, у дырэктывах `strftime`. |
| `value` | `""` | Тэкст у радку (псеўданім `value` яго `MaskedLine`). |

Яго даччыныя віджэты маюць id: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) і `picker` ([TimeButton](time-button.md)).

## Клавішы

| Клавіша | Што яна робіць |
|---|---|
| Лічбы | Уводзяцца паверх месцаў, якія ім адводзіць фармат |
| Up, Down | Змяніць час на адзінку разраду пад тэкставым курсорам, па крузе праз суткі |
| Alt+Down | Разгарнуць цыферблат |
| Alt+літара | Пазначаная літара подпісу перадае фокус радку |

Змяненне пераносіць разрады, як гадзіннік: `23:59:30` плюс хвіліна — гэта `00:00:30`.

## Глядзіце таксама

- [`TimeField` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
