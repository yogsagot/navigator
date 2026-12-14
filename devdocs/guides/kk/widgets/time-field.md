<!-- source: 2238d4e7a151 -->
# TimeField

Жазу, уақыт жазылған жол және уақытты таңдайтын сағат бетін ашатын `▐↓▌` батырмасы: бұл [Field](field.md),
оның тарих батырмасы -- [TimeButton](time-button.md). Жол -- цифрлары `time_format` берген орындарда
тұратын [MaskedLine](masked-line.md).

![Диалог терезесінде 09:30:00 уақыты жазылған уақыт өрісі](../../en/widgets/shots/time-field.svg)

## Белгілеуде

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

[DateField](date-field.md) сияқты `TimeField`-тің де өз биіктігі жоқ: `height: 1` деп жазыңыз. `value` -- жолдың
`time_format` жазылуындағы мәтіні; оны өріс құрылғаннан кейін орнатыңыз.

12 сағаттық пішім (`%I:%M %p`) `am`/`pm` арқылы оқылады және жазылады; `%S` жоқ пішім секундтарды сағат бетінен де
алып тастайды.

## Python-да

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

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `label_text` | `""` | Бір `~A~` бөлігі бар жазу. |
| `label_width` | `12` | Жол басталғанға дейін жазу алатын бағандар саны. |
| `time_format` | `"%H:%M:%S"` | Жол уақытты қалай жазады, `strftime` директиваларымен. |
| `value` | `""` | Жолдағы мәтін (оның `MaskedLine` виджетінің `value` мәнінің бүркеншік атауы). |

Оның еншілес виджеттерінде id бар: `caption` ([Label](label.md)), `entry` ([MaskedLine](masked-line.md)) және
`picker` ([TimeButton](time-button.md)).

## Пернелер

| Перне | Не істейді |
|---|---|
| цифрлар | Пішім берген орындардың үстіне теріледі |
| Up, Down | Уақытты мәтін меңзері астындағы орын бойынша қадаммен өзгерту, тәуліктің басына оралып |
| Alt+Down | Сағат бетін ашу |
| Alt+әріп | Жазудың белгіленген әрпі жолды фокустайды |

Қадам сағаттағыдай келесі разрядқа ауысады: `23:59:30` қосу бір минут -- `00:00:30`.

## Сондай-ақ қараңыз

- [`TimeField` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/time_field/time_field.md#timefield)
- [TimeButton](time-button.md), [DateField](date-field.md), [MaskedField](masked-field.md), [Field](field.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
