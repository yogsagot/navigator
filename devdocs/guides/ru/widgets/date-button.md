<!-- source: 2d50aa797923 -->
# DateButton

Кнопка `▐↓▌` рядом со строкой даты и раскрываемый ею `Calendar`: `TCalendarView` из Turbo Vision с курсором, которым
выбирают. Кнопка читает свою строку по `date_format`, открывается на этом дне (или на сегодняшнем) и записывает
выбранный день обратно в том же написании. [DateField](date-field.md) — это подпись, строка и эта кнопка в одном.

![Строка даты с раскрытым календарём на марте 2026 года](../../en/widgets/shots/date-button.svg)

## В разметке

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

`link` называет строку, которую кнопка читает и заполняет. Alt+Down в строке раскрывает календарь, как и щелчок по
кнопке.

## На Python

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

`button.open()` раскрывает календарь из кода; он возвращает `Calendar` или `None`, когда в строку нельзя записать дату.

## Calendar

Календарь показывает месяц: месяц и год между двумя стрелками в верхней строке, названия дней недели, шесть недель, а
под ними день под курсором, записанный по `date_format`, — то, что запишет выбор. Недели начинаются с понедельника
(`first_weekday` или `CalendarView.default_first_weekday` для всех календарей). Щелчок по месяцу или году раскрывает их
список. `CalendarView` — та же сетка без рамки, для собственного окна.

| Свойство `CalendarView` | По умолчанию | Что это |
|---|---|---|
| `day` | `2000-01-01` | День под курсором; показан его месяц. |
| `first_weekday` | `0` | День недели первого столбца: 0 — понедельник, 6 — воскресенье. |
| `date_format` | `""` | Как строка под неделями записывает день; если пусто, такой строки нет. |
| `system` | `"gregorian"` | Календарь, в котором построена сетка, ключ из `navml.calendars.SYSTEMS`. |
| `label` | `""` | Календарь, в котором строка под неделями записывает день. |
| `compact` | `False` | Только те недели, что есть в месяце, и строка с записью дня сразу под ними. |

## Свойства

| Свойство | По умолчанию | Что это |
|---|---|---|
| `link` | `None` | Строка, которую кнопка читает и заполняет. |
| `date_format` | `"%d-%m-%Y"` | Как строка записывает дату, директивами `strftime`. |

## Клавиши

В строке:

| Клавиша | Что делает |
|---|---|
| Alt+Down | Раскрыть календарь |
| Up, Down | Изменить дату на единицу разряда под кареткой |

В календаре:

| Клавиша | Что делает |
|---|---|
| Left, Right, Up, Down | На день, на неделю |
| PgUp, PgDn | На месяц |
| Ctrl+PgUp, Ctrl+PgDn | На год |
| Home, End | Первый и последний день месяца |
| T | Сегодня |
| M, Y | Раскрыть список месяцев или лет |
| Tab, Shift+Tab | Между днями, месяцем и годом |
| Enter, Space | Выбрать день: он записывается в строку |
| Esc | Закрыть, оставив строку как была |

Щелчок по дню выбирает его; щелчок по стрелке или колесо мыши листает месяц.

## См. также

- [`DateButton` в справочнике по библиотеке](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Диалоги и элементы управления](../09-dialogs-and-controls.md)
