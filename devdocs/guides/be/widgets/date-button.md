<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` побач з радком даты і `Calendar`, які ён разгортвае: `TCalendarView` з Turbo Vision з курсорам, які выбірае.
Кнопка чытае свой радок паводле `date_format`, адкрываецца на гэтым дні (або на сённяшнім) і запісвае выбраны дзень
назад у тым самым напісанні. [DateField](date-field.md) — гэта подпіс, радок і гэтая кнопка разам.

![Радок даты з разгорнутым календаром на сакавіку 2026 года](../../en/widgets/shots/date-button.svg)

## У разметцы

```nml
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for

#: A date line and its calendar, laid out by hand.
StartDialog(Dialog):
    modal_width: 40
    modal_height: 8
    title: "Start"

    Label:
        x: 2
        y: 2
        width: 10
        text: "~S~tarts on"
        link: day

    MaskedLine:
        id: day
        x: 13
        y: 2
        width: 12
        mask: mask_for("%d-%m-%Y")

    DateButton:
        id: picker
        x: 25
        y: 2
        width: 3
        height: 1
        link: day
        date_format: "%d-%m-%Y"
```

`link` называе радок, які кнопка чытае і запаўняе. Alt+Down у радку разгортвае каляндар, як і пстрычка па кнопцы.

## У Python

<!-- shot: 44x22 -->
```python
from navml.widgets.dialog.date_button import DateButton
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.masked_line import MaskedLine, mask_for


def example() -> Dialog:
    dialog = Dialog(title="Start", modal_width=40, modal_height=8)
    day = MaskedLine(parent=dialog, x=13, y=2, width=12, mask=mask_for("%d-%m-%Y"), value="15-03-2026")
    Label(parent=dialog, x=2, y=2, width=10, text="~S~tarts on", link=day)
    DateButton(parent=dialog, x=25, y=2, width=3, height=1, link=day, date_format="%d-%m-%Y")
    return dialog
```

`button.open()` разгортвае каляндар з кода; ён вяртае `Calendar` або `None`, калі радок не можа прыняць дату.

## Каляндар

Каляндар паказвае месяц: месяц і год паміж дзвюма стрэлкамі ў верхнім радку, назвы дзён тыдня, шэсць тыдняў, а пад
імі — дзень пад курсорам, запісаны паводле `date_format`, — тое, што будзе запісана пры выбары. Тыдні пачынаюцца з
панядзелка (`first_weekday` або `CalendarView.default_first_weekday` для ўсіх календароў). Пстрычка па месяцы або
годзе разгортвае іх спіс. `CalendarView` — тая самая сетка без рамкі, для асобнага акна.

| Уласцівасць `CalendarView` | Па змаўчанні | Што гэта |
|---|---|---|
| `day` | `2000-01-01` | Дзень пад курсорам; паказваецца месяц гэтага дня. |
| `first_weekday` | `0` | Дзень тыдня першага слупка: 0 — панядзелак, 6 — нядзеля. |
| `date_format` | `""` | Як радок пад тыднямі запісвае дзень; калі пуста, такога радка няма. |
| `system` | `"gregorian"` | Каляндар, у якім пабудавана сетка, ключ `navml.calendars.SYSTEMS`. |
| `label` | `""` | Каляндар, у якім радок пад тыднямі запісвае дзень. |
| `compact` | `False` | Толькі тыя тыдні, якія ёсць у месяцы, і радок з датай адразу пад імі. |

## Уласцівасці

| Уласцівасць | Па змаўчанні | Што гэта |
|---|---|---|
| `link` | `None` | Радок, які кнопка чытае і запаўняе. |
| `date_format` | `"%d-%m-%Y"` | Як радок запісвае дату, дырэктывамі `strftime`. |

## Клавішы

У радку:

| Клавіша | Што яна робіць |
|---|---|
| Alt+Down | Разгарнуць каляндар |
| Up, Down | Змяніць дату на адзінку ў пазіцыі пад тэкставым курсорам |

У календары:

| Клавіша | Што яна робіць |
|---|---|
| Left, Right, Up, Down | На дзень, на тыдзень |
| PgUp, PgDn | На месяц |
| Ctrl+PgUp, Ctrl+PgDn | На год |
| Home, End | Першы і апошні дзень месяца |
| T | Сёння |
| M, Y | Разгарнуць спіс месяцаў або гадоў |
| Tab, Shift+Tab | Паміж днямі, месяцам і годам |
| Enter, Space | Выбраць дзень: ён трапляе ў радок |
| Esc | Закрыць, пакінуўшы радок такім, які ён быў |

Пстрычка па дні выбірае яго; пстрычка па стрэлцы або кола мышы гартае месяц.

## Глядзіце таксама

- [`DateButton` у даведніку па бібліятэцы](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Дыялогі і элементы кіравання](../09-dialogs-and-controls.md)
