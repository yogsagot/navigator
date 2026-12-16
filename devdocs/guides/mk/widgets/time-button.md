<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` покрај линијата за време и `TimePicker` што го спушта: мал часовник со часовите, минутите и секундите еден до
друг и со стрелка над и под секој. Копчето ја чита својата линија според `time_format`, се отвора на тоа време (или
на сегашното) и го запишува избраното време назад со истото пишување. [TimeField](time-field.md) е натпис, линија и
ова копче во едно.

![Линија за време со спуштен избирач на 09:30:00](../../en/widgets/shots/time-button.svg)

## Во јазикот за означување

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

`link` ја именува линијата што копчето ја чита и ја пополнува. Alt+Down во линијата го спушта избирачот, исто како
клик на копчето.

## Во Python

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

`button.open()` го спушта избирачот од код; го враќа `TimePicker`, или `None` кога линијата не може да прими време.

## TimePicker

| Својство на `TimePicker` | Основно | Што е |
|---|---|---|
| `values` | `(0, 0, 0)` | Часовите, минутите и секундите, секогаш во 24-часовен формат. |
| `column` | `0` | Кое од нив го менуваат тастерите: 0, 1 или 2. |
| `seconds` | `True` | Дали секундите се прикажуваат и менуваат. |
| `twelve` | `False` | Дали часот се прикажува од 1 до 12, со колона `am`/`pm` на крајот. |

Копчето ги поставува `seconds` и `twelve` според својот формат: `%S` ги прикажува секундите, `%p` колоната `am`/`pm`.

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `link` | `None` | Линијата што копчето ја чита и ја пополнува. |
| `time_format` | `"%H:%M:%S"` | Како линијата пишува време, со директивите на `strftime`. |

## Тастери

Во линијата:

| Тастер | Што прави |
|---|---|
| Alt+Down | Го спушта избирачот |
| Up, Down | Го менува времето за местото под курсорот за текст |

Во избирачот:

| Тастер | Што прави |
|---|---|
| Left, Right, Tab, Shift+Tab | Ги избира часовите, минутите или секундите |
| Up, Down | Го менува избраното за еден, со враќање на почетокот |
| PgUp, PgDn | Го менува за десет |
| две цифри | Го поставуваат и преминуваат на следното |
| N | Сега |
| A, P | Претпладне или попладне, на 12-часовен часовник |
| Enter | Избира: времето оди во линијата |
| Esc | Затвора, оставајќи ја линијата како што била |

Клик на број го избира, клик на `▲` или `▼` го менува, а тркалцето на глушецот над број го менува тој број.

## Видете исто така

- [`TimeButton` во референцата за библиотеката](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
