<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` до реда за час и `TimePicker`, който той разгъва: малък циферблат с часовете, минутите и секундите един до
друг и със стрелка над и под всеки. Бутонът чете реда си по `time_format`, отваря се на този час (или на текущия) и
записва избрания час обратно в същия запис. [TimeField](time-field.md) е надпис, ред и този бутон в едно.

![Ред за час с разгънат избирач на 09:30:00](../../en/widgets/shots/time-button.svg)

## В маркирането

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton

#: A time line and its picker, laid out by hand.
MeetingDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Meeting"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~B~egins at"
        link: hour

    MaskedLine:
        id: hour
        x: 13
        y: 2
        width: 10
        mask: mask_for("%H:%M:%S")

    TimeButton:
        id: picker
        x: 23
        y: 2
        width: 3
        height: 1
        link: hour
        time_format: "%H:%M:%S"
```

`link` посочва реда, който бутонът чете и попълва. Alt+Down в реда разгъва избирача, както и щракване върху бутона.

## В Python

<!-- shot: 44x14 -->
```python
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for
from navml.widgets.dialog.time_button import TimeButton


def example() -> Dialog:
    dialog = Dialog(title="Meeting", modal_width=40, modal_height=8)
    hour = MaskedLine(parent=dialog, x=13, y=2, width=10, mask=mask_for("%H:%M:%S"), value="09:30:00")
    Label(parent=dialog, x=2, y=2, width=10, text="~B~egins at", link=hour)
    TimeButton(parent=dialog, x=23, y=2, width=3, height=1, link=hour, time_format="%H:%M:%S")
    return dialog
```

`button.open()` разгъва избирача от кода; връща `TimePicker` или `None`, когато редът не може да приеме час.

## TimePicker

| Свойство на `TimePicker` | По подразбиране | Какво е |
|---|---|---|
| `values` | `(0, 0, 0)` | Часовете, минутите и секундите, винаги в 24-часов формат. |
| `column` | `0` | Кое от тях променят клавишите: 0, 1 или 2. |
| `seconds` | `True` | Дали секундите се показват и променят. |
| `twelve` | `False` | Дали часът се показва от 1 до 12, с колона `am`/`pm` накрая. |

Бутонът задава `seconds` и `twelve` според формата си: `%S` показва секундите, `%p` колоната `am`/`pm`.

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `link` | `None` | Редът, който бутонът чете и попълва. |
| `time_format` | `"%H:%M:%S"` | Как редът записва час, с директивите на `strftime`. |

## Клавиши

В реда:

| Клавиш | Какво прави |
|---|---|
| Alt+Down | Разгъва избирача |
| Up, Down | Променя часа с една единица в позицията под текстовия курсор |

В избирача:

| Клавиш | Какво прави |
|---|---|
| Left, Right, Tab, Shift+Tab | Избира часовете, минутите или секундите |
| Up, Down | Променя избраното с единица, с преминаване от края към началото |
| PgUp, PgDn | Променя го с десет |
| две цифри | Задават го и преминават към следващото |
| N | Сега |
| A, P | Преди или след обяд, при 12-часов циферблат |
| Enter | Избира: часът отива в реда |
| Esc | Затваря, като оставя реда какъвто е бил |

Щракване върху число го избира, щракване върху `▲` или `▼` го променя, а колелцето на мишката над число променя
него.

## Вижте също

- [`TimeButton` в справочника на библиотеката](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
