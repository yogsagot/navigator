<!-- source: 2d50aa797923 -->
# DateButton

Кнопка `▐↓▌` поруч із рядком дати й `Calendar`, який вона розгортає: `TCalendarView` з Turbo Vision з курсором, що вибирає. Кнопка читає свій рядок за `date_format`, відкривається на цьому дні (або на сьогоднішньому) і записує вибраний день назад у тому самому написанні. [DateField](date-field.md) — це надпис, рядок і ця кнопка разом.

![Рядок дати з розгорнутим календарем на березні 2026 року](../../en/widgets/shots/date-button.svg)

## У розмітці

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

`link` називає рядок, який кнопка читає й заповнює. Alt+Down у рядку розгортає календар, як і клацання кнопки.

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

`button.open()` розгортає календар із коду; повертає `Calendar` або `None`, коли рядок не може прийняти дату.

## Календар

Календар показує місяць: місяць і рік між двома стрілками у верхньому рядку, назви днів тижня, шість тижнів, а під ними день під курсором, записаний у `date_format`, — те, що запише вибір. Тижні починаються з понеділка (`first_weekday` або `CalendarView.default_first_weekday` для всіх календарів). Клацання місяця чи року розгортає їх список. `CalendarView` — та сама сітка без рамки, для окремого вікна.

| Властивість `CalendarView` | Типово | Що це |
|---|---|---|
| `day` | `2000-01-01` | День під курсором; показаний місяць — його місяць. |
| `first_weekday` | `0` | День тижня першої колонки: 0 — понеділок, 6 — неділя. |
| `date_format` | `""` | Як рядок під тижнями записує день; якщо порожньо, такого рядка немає. |
| `system` | `"gregorian"` | Календар сітки, ключ `navml.calendars.SYSTEMS`. |
| `label` | `""` | Календар, у якому рядок під тижнями записує день. |
| `compact` | `False` | Лише ті тижні, які має місяць, і записаний рядок одразу під ними. |

## Властивості

| Властивість | Типово | Що це |
|---|---|---|
| `link` | `None` | Рядок, який кнопка читає й заповнює. |
| `date_format` | `"%d-%m-%Y"` | Як рядок записує дату, директивами `strftime`. |

## Клавіші

У рядку:

| Клавіша | Що робить |
|---|---|
| Alt+Down | Розгорнути календар |
| Up, Down | Змінити дату на одиницю позиції під курсором введення |

У календарі:

| Клавіша | Що робить |
|---|---|
| Left, Right, Up, Down | На день, на тиждень |
| PgUp, PgDn | На місяць |
| Ctrl+PgUp, Ctrl+PgDn | На рік |
| Home, End | Перший і останній день місяця |
| T | Сьогодні |
| M, Y | Розгорнути список місяців або років |
| Tab, Shift+Tab | Між днями, місяцем і роком |
| Enter, Space | Вибрати день: він потрапляє в рядок |
| Esc | Закрити, залишивши рядок як був |

Клацання дня вибирає його; клацання стрілки або коліщатко гортає місяць.

## Див. також

- [`DateButton` у довіднику бібліотеки](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Діалоги та елементи керування](../09-dialogs-and-controls.md)
