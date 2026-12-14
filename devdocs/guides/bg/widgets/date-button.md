<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` до реда за дата и `Calendar`, който той разгъва: `TCalendarView` на Turbo Vision с курсор, който избира.
Бутонът чете реда си по `date_format`, отваря се на този ден (или на днешния) и записва избрания ден обратно в същия
запис. [DateField](date-field.md) е надпис, ред и този бутон в едно.

![Ред за дата с разгънат календар, на март 2026](../../en/widgets/shots/date-button.svg)

## В маркирането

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

`link` посочва реда, който бутонът чете и попълва. Alt+Down в реда разгъва календара, както и щракване върху бутона.

## В Python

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

`button.open()` разгъва календара от кода; връща `Calendar` или `None`, когато редът не може да приеме дата.

## Календарът

Календарът показва месец: месеца и годината между две стрелки на горния ред, имената на дните от седмицата, шест
седмици и под тях деня под курсора, записан по `date_format` -- онова, което изборът ще запише. Седмиците започват в
понеделник (`first_weekday` или `CalendarView.default_first_weekday` за всеки календар). Щракване върху месеца или
годината разгъва списък с тях. `CalendarView` е същата решетка без рамката, за собствен прозорец.

| Свойство на `CalendarView` | По подразбиране | Какво е |
|---|---|---|
| `day` | `2000-01-01` | Денят под курсора; показаният месец е неговият месец. |
| `first_weekday` | `0` | Денят от седмицата на първата колона: 0 е понеделник, 6 е неделя. |
| `date_format` | `""` | Как редът под седмиците записва деня; при празно такъв ред няма. |
| `system` | `"gregorian"` | Календарът, в който е решетката, ключ от `navml.calendars.SYSTEMS`. |
| `label` | `""` | Календарът, в който редът под седмиците записва деня. |
| `compact` | `False` | Само седмиците, които месецът има, със записания ред непосредствено под тях. |

## Свойства

| Свойство | По подразбиране | Какво е |
|---|---|---|
| `link` | `None` | Редът, който бутонът чете и попълва. |
| `date_format` | `"%d-%m-%Y"` | Как редът записва дата, с директивите на `strftime`. |

## Клавиши

В реда:

| Клавиш | Какво прави |
|---|---|
| Alt+Down | Разгъва календара |
| Up, Down | Променя датата с една единица в позицията под текстовия курсор |

В календара:

| Клавиш | Какво прави |
|---|---|
| Left, Right, Up, Down | Ден, седмица |
| PgUp, PgDn | Месец |
| Ctrl+PgUp, Ctrl+PgDn | Година |
| Home, End | Първият и последният ден на месеца |
| T | Днес |
| M, Y | Разгъва списъка с месеци или години |
| Tab, Shift+Tab | Между дните, месеца и годината |
| Enter, Space | Избира деня: той отива в реда |
| Esc | Затваря, като оставя реда какъвто е бил |

Щракване върху ден го избира; щракване върху стрелка или колелцето на мишката сменя месеца.

## Вижте също

- [`DateButton` в справочника на библиотеката](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Диалогови прозорци и контроли](../09-dialogs-and-controls.md)
