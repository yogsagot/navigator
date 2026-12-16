<!-- source: 5f9aca1879be -->
# TimeButton

`▐↓▌` побач з радком часу і `TimePicker`, які ён разгортвае: маленькі цыферблат з гадзінамі, хвілінамі і секундамі
побач і стрэлкай над і пад кожным лікам. Кнопка чытае свой радок паводле `time_format`, адкрываецца на гэтым часе (або
на бягучым) і запісвае выбраны час назад у тым самым напісанні. [TimeField](time-field.md) — гэта подпіс, радок і
гэтая кнопка разам.

![Радок часу з разгорнутым выбаршчыкам часу на 09:30:00](../../en/widgets/shots/time-button.svg)

## У разметцы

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

`link` называе радок, які кнопка чытае і запаўняе. Alt+Down у радку разгортвае выбаршчык, як і пстрычка па кнопцы.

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

`button.open()` разгортвае выбаршчык з кода; ён вяртае `TimePicker` або `None`, калі радок не можа прыняць час.

## TimePicker

| Уласцівасць `TimePicker` | Па змаўчанні | Што гэта |
|---|---|---|
| `values` | `(0, 0, 0)` | Гадзіны, хвіліны і секунды, заўсёды ў 24-гадзінным фармаце. |
| `column` | `0` | Які з іх мяняюць клавішы: 0, 1 або 2. |
| `seconds` | `True` | Ці паказваюцца і мяняюцца секунды. |
| `twelve` | `False` | Ці паказваецца гадзіна ад 1 да 12, з апошнім слупком `am`/`pm`. |

Кнопка задае `seconds` і `twelve` паводле свайго фармату: `%S` паказвае секунды, `%p` — слупок `am`/`pm`.

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `link` | `None` | Радок, які кнопка чытае і запаўняе. |
| `time_format` | `"%H:%M:%S"` | Як радок запісвае час, дырэктывамі `strftime`. |

## Клавішы

У радку:

| Клавіша | Што яна робіць |
|---|---|
| Alt+Down | Разгарнуць выбаршчык |
| Up, Down | Змяніць час на адзінку ў пазіцыі пад тэкставым курсорам |

У выбаршчыку:

| Клавіша | Што яна робіць |
|---|---|
| Left, Right, Tab, Shift+Tab | Выбраць гадзіны, хвіліны або секунды |
| Up, Down | Змяніць выбранае на адзінку, па крузе |
| PgUp, PgDn | Змяніць яго на дзесяць |
| дзве лічбы | Задаць яго і перайсці да наступнага |
| N | Цяпер |
| A, P | Да поўдня або пасля поўдня, на 12-гадзінным цыферблаце |
| Enter | Выбраць: час трапляе ў радок |
| Esc | Закрыць, пакінуўшы радок такім, які ён быў |

Пстрычка па ліку выбірае яго, пстрычка па `▲` або `▼` змяняе яго, а кола мышы над лікам змяняе гэты лік.

## Глядзіце таксама

- [`TimeButton` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
