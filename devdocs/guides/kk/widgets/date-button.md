<!-- source: 2d50aa797923 -->
# DateButton

Күн жолының жанындағы `▐↓▌` және ол ашатын `Calendar`: таңдайтын меңзері бар Turbo Vision-ның `TCalendarView`-і.
Батырма өз жолын `date_format` бойынша оқиды, сол күнде (немесе бүгін) ашылады және таңдалған күнді жолға сол
жазылуымен қайта жазады. [DateField](date-field.md) -- тақырып, жол және осы батырма бір виджетте.

![Күнтізбесі ашық күн жолы, 2026 жылдың наурызында](../../en/widgets/shots/date-button.svg)

## Белгілеуде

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

`link` батырма оқитын және толтыратын жолды атайды. Жолдағы Alt+Down батырманы шерткендей күнтізбені ашады.

## Python-да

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

`button.open()` күнтізбені кодтан ашады; ол `Calendar`-ды, немесе жол күнді қабылдай алмаса `None` қайтарады.

## Calendar

Күнтізбе бір айды көрсетеді: жоғарғы жолда екі көрсеткінің арасында ай мен жыл, апта күндерінің атаулары, алты апта,
ал олардың астында меңзердің астындағы күн `date_format` бойынша жазылған -- таңдау жолға осыны жазады. Апталар
дүйсенбіден басталады (`first_weekday`, немесе барлық күнтізбе үшін `CalendarView.default_first_weekday`). Айды
немесе жылды шерту олардың тізімін ашады. `CalendarView` -- жақтауы жоқ дәл сол тор, жеке терезе үшін.

| `CalendarView` қасиеті | Әдепкі | Бұл не |
|---|---|---|
| `day` | `2000-01-01` | Меңзердің астындағы күн; көрсетілетін ай -- оның айы. |
| `first_weekday` | `0` | Бірінші бағанның апта күні: 0 -- дүйсенбі, 6 -- жексенбі. |
| `date_format` | `""` | Апталардың астындағы жол күнді қалай жазады; бос болса, ондай жол болмайды. |
| `system` | `"gregorian"` | Тордың күнтізбе жүйесі, `navml.calendars.SYSTEMS` кілттерінің бірі. |
| `label` | `""` | Апталардың астындағы жол күнді қай күнтізбемен жазады. |
| `compact` | `False` | Тек айда бар апталар ғана, жазылған жол тікелей олардың астында. |

## Қасиеттер

| Қасиет | Әдепкі | Бұл не |
|---|---|---|
| `link` | `None` | Батырма оқитын және толтыратын жол. |
| `date_format` | `"%d-%m-%Y"` | Жол күнді қалай жазады, `strftime` директиваларымен. |

## Пернелер

Жолда:

| Перне | Не істейді |
|---|---|
| Alt+Down | Күнтізбені ашады |
| Up, Down | Күнді мәтін меңзерінің астындағы орын бойынша өзгертеді |

Күнтізбеде:

| Перне | Не істейді |
|---|---|
| Left, Right, Up, Down | Бір күн, бір апта |
| PgUp, PgDn | Бір ай |
| Ctrl+PgUp, Ctrl+PgDn | Бір жыл |
| Home, End | Айдың бірінші және соңғы күні |
| T | Бүгін |
| M, Y | Айлар немесе жылдар тізімін ашады |
| Tab, Shift+Tab | Күндер, ай және жыл арасында |
| Enter, Space | Күнді таңдайды: ол жолға жазылады |
| Esc | Жабады, жолды бұрынғы күйінде қалдырады |

Күнді шерту оны таңдайды; көрсеткіні шерту немесе тінтуір дөңгелегі айды ауыстырады.

## Сондай-ақ қараңыз

- [`DateButton` кітапхана анықтамалығында](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Диалог терезелері және басқару элементтері](../09-dialogs-and-controls.md)
