<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` покрај линијата за датум и `Calendar` што го спушта: `TCalendarView` на Turbo Vision со курсор што избира.
Копчето ја чита својата линија според `date_format`, се отвора на тој ден (или на денешниот) и го запишува избраниот
ден назад со истото пишување. [DateField](date-field.md) е натпис, линија и ова копче во едно.

![Линија за датум со спуштен календар, на март 2026](../../en/widgets/shots/date-button.svg)

## Во јазикот за означување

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

`link` ја именува линијата што копчето ја чита и ја пополнува. Alt+Down во линијата го спушта календарот, исто како
клик на копчето.

## Во Python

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

`button.open()` го спушта календарот од код; го враќа `Calendar`, или `None` кога линијата не може да прими датум.

## Календарот

Календарот прикажува еден месец: месецот и годината меѓу две стрелки во горниот ред, имињата на деновите во седмицата,
шест седмици, а под нив денот под курсорот напишан според `date_format` -- она што изборот ќе го запише. Седмиците
почнуваат во понеделник (`first_weekday`, или `CalendarView.default_first_weekday` за секој календар). Клик на месецот
или на годината спушта листа од нив. `CalendarView` е истата мрежа без рамката, за посебен прозорец.

| Својство на `CalendarView` | Основно | Што е |
|---|---|---|
| `day` | `2000-01-01` | Денот под курсорот; прикажаниот месец е неговиот месец. |
| `first_weekday` | `0` | Денот во седмицата на првата колона: 0 е понеделник, 6 е недела. |
| `date_format` | `""` | Како редот под седмиците го пишува денот; ако е празно, таков ред нема. |
| `system` | `"gregorian"` | Календарот во кој е мрежата, клуч од `navml.calendars.SYSTEMS`. |
| `label` | `""` | Календарот во кој редот под седмиците го пишува денот. |
| `compact` | `False` | Само седмиците што ги има месецот, со напишаниот ред веднаш под нив. |

## Својства

| Својство | Основно | Што е |
|---|---|---|
| `link` | `None` | Линијата што копчето ја чита и ја пополнува. |
| `date_format` | `"%d-%m-%Y"` | Како линијата пишува датум, со директивите на `strftime`. |

## Тастери

Во линијата:

| Тастер | Што прави |
|---|---|
| Alt+Down | Го спушта календарот |
| Up, Down | Го менува датумот за местото под курсорот за текст |

Во календарот:

| Тастер | Што прави |
|---|---|
| Left, Right, Up, Down | Ден, седмица |
| PgUp, PgDn | Месец |
| Ctrl+PgUp, Ctrl+PgDn | Година |
| Home, End | Првиот и последниот ден од месецот |
| T | Денес |
| M, Y | Ја спушта листата на месеци или години |
| Tab, Shift+Tab | Меѓу деновите, месецот и годината |
| Enter, Space | Го избира денот: тој оди во линијата |
| Esc | Затвора, оставајќи ја линијата како што била |

Клик на ден го избира; клик на стрелка, или тркалцето на глушецот, го менува месецот.

## Видете исто така

- [`DateButton` во референцата за библиотеката](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Дијалози и контроли](../09-dialogs-and-controls.md)
