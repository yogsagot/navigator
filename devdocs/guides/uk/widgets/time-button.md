<!-- source: 5f9aca1879be -->
# TimeButton

Кнопка `▐↓▌` поруч із рядком часу й `TimePicker`, який вона розгортає: маленький циферблат із годинами, хвилинами й секундами поруч і стрілкою над і під кожним значенням. Кнопка читає свій рядок за `time_format`, відкривається на цьому часі (або на поточному) і записує вибраний час назад у тому самому написанні. [TimeField](time-field.md) — це надпис, рядок і ця кнопка разом.

![Рядок часу з розгорнутим вибором часу на 09:30:00](../../en/widgets/shots/time-button.svg)

## У розмітці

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

`link` називає рядок, який кнопка читає й заповнює. Alt+Down у рядку розгортає вибір часу, як і клацання кнопки.

## У Python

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

`button.open()` розгортає вибір часу з коду; повертає `TimePicker` або `None`, коли рядок не може прийняти час.

## TimePicker

| Властивість `TimePicker` | Типово | Що це |
|---|---|---|
| `values` | `(0, 0, 0)` | Години, хвилини й секунди, завжди у 24-годинному форматі. |
| `column` | `0` | Яке з них змінюють клавіші: 0, 1 або 2. |
| `seconds` | `True` | Чи показуються й змінюються секунди. |
| `twelve` | `False` | Чи показується година від 1 до 12, з колонкою `am`/`pm` останньою. |

Кнопка задає `seconds` і `twelve` за своїм форматом: `%S` показує секунди, `%p` — колонку `am`/`pm`.

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `link` | `None` | Рядок, який кнопка читає й заповнює. |
| `time_format` | `"%H:%M:%S"` | Як рядок записує час, директивами `strftime`. |

## Клавіші

У рядку:

| Клавіша | Що робить |
|---|---|
| Alt+Down | Розгорнути вибір часу |
| Up, Down | Змінити час на одиницю позиції під курсором введення |

У виборі часу:

| Клавіша | Що робить |
|---|---|
| Left, Right, Tab, Shift+Tab | Вибрати години, хвилини або секунди |
| Up, Down | Змінити вибране на одиницю, по колу |
| PgUp, PgDn | Змінити його на десять |
| дві цифри | Задати його й перейти до наступного |
| N | Зараз |
| A, P | До або після полудня, на 12-годинному циферблаті |
| Enter | Вибрати: час потрапляє в рядок |
| Esc | Закрити, залишивши рядок як був |

Клацання числа вибирає його, клацання `▲` чи `▼` змінює його, а коліщатко над числом змінює саме це число.

## Див. також

- [`TimeButton` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
