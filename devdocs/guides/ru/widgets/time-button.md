<!-- source: 5f9aca1879be -->
# TimeButton

Кнопка `▐↓▌` рядом со строкой времени и раскрываемый ею `TimePicker`: маленький циферблат с часами, минутами и
секундами рядом и стрелкой над и под каждым из них. Кнопка читает свою строку по `time_format`, открывается на этом
времени (или на текущем) и записывает выбранное время обратно в том же написании. [TimeField](time-field.md) — это
подпись, строка и эта кнопка в одном.

![Строка времени с раскрытым выбором времени на 09:30:00](../../en/widgets/shots/time-button.svg)

## В разметке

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

`link` называет строку, которую кнопка читает и заполняет. Alt+Down в строке раскрывает выбор времени, как и щелчок по
кнопке.

## На Python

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

`button.open()` раскрывает выбор времени из кода; он возвращает `TimePicker` или `None`, когда в строку нельзя записать
время.

## TimePicker

| Свойство `TimePicker` | По умолчанию | Что это |
|---|---|---|
| `values` | `(0, 0, 0)` | Часы, минуты и секунды, всегда в 24-часовом формате. |
| `column` | `0` | Что из них изменяют клавиши: 0, 1 или 2. |
| `seconds` | `True` | Показываются и изменяются ли секунды. |
| `twelve` | `False` | Показываются ли часы от 1 до 12, со столбцом `am`/`pm` последним. |

Кнопка задаёт `seconds` и `twelve` по своему формату: `%S` показывает секунды, `%p` — столбец `am`/`pm`.

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `link` | `None` | Строка, которую кнопка читает и заполняет. |
| `time_format` | `"%H:%M:%S"` | Как строка записывает время, директивами `strftime`. |

## Клавиши

В строке:

| Клавиша | Что делает |
|---|---|
| Alt+Down | Раскрыть выбор времени |
| Up, Down | Изменить время на единицу разряда под кареткой |

В выборе времени:

| Клавиша | Что делает |
|---|---|
| Left, Right, Tab, Shift+Tab | Выбрать часы, минуты или секунды |
| Up, Down | Изменить выбранное на единицу, по кругу |
| PgUp, PgDn | Изменить на десять |
| две цифры | Задать значение и перейти к следующему |
| N | Сейчас |
| A, P | До полудня или после, на 12-часовом циферблате |
| Enter | Выбрать: время записывается в строку |
| Esc | Закрыть, оставив строку как была |

Щелчок по числу выбирает его, щелчок по `▲` или `▼` изменяет его, а колесо мыши над числом изменяет именно его.

## См. также

- [`TimeButton` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
