<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` bredvid en datumrad, och den `Calendar` den fäller ut: Turbo Visions `TCalendarView` med en markör som väljer.
Knappen läser sin rad enligt `date_format`, öppnar på den dagen (eller i dag) och skriver tillbaka den valda dagen med
samma stavning. Ett [DateField](date-field.md) är en rubrik, en rad och den här knappen i ett.

![En datumrad med sin kalender utfälld, på mars 2026](../../en/widgets/shots/date-button.svg)

## I märkspråket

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

`link` anger raden som knappen läser och fyller. Alt+Down på raden fäller ut kalendern, precis som ett klick på
knappen.

## I Python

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

`button.open()` fäller ut kalendern från kod; den returnerar `Calendar`, eller `None` när raden inte kan ta emot ett
datum.

## Calendar

Kalendern visar en månad: månaden och året mellan två pilar på översta raden, veckodagarnas namn, sex veckor och under
dem dagen under markören stavad enligt `date_format` -- det som ett val kommer att skriva. Veckorna börjar på måndag
(`first_weekday`, eller `CalendarView.default_first_weekday` för alla kalendrar). Ett klick på månaden eller året
fäller ut en lista över dem. `CalendarView` är samma rutnät utan ram, för ett eget fönster.

| Egenskap i `CalendarView` | Standard | Vad det är |
|---|---|---|
| `day` | `2000-01-01` | Dagen under markören; månaden som visas är dess månad. |
| `first_weekday` | `0` | Första kolumnens veckodag: 0 är måndag, 6 är söndag. |
| `date_format` | `""` | Hur raden under veckorna stavar dagen; tom, ingen sådan rad. |
| `system` | `"gregorian"` | Kalendern som rutnätet är i, en nyckel i `navml.calendars.SYSTEMS`. |
| `label` | `""` | Kalendern som raden under veckorna stavar dagen i. |
| `compact` | `False` | Bara de veckor månaden har, med den stavade raden direkt under dem. |

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `link` | `None` | Raden som knappen läser och fyller. |
| `date_format` | `"%d-%m-%Y"` | Hur raden stavar ett datum, i `strftime`s direktiv. |

## Tangenter

På raden:

| Tangent | Vad den gör |
|---|---|
| Alt+Down | Fäll ut kalendern |
| Up, Down | Stega datumet med den position som står under textmarkören |

I kalendern:

| Tangent | Vad den gör |
|---|---|
| Left, Right, Up, Down | En dag, en vecka |
| PgUp, PgDn | En månad |
| Ctrl+PgUp, Ctrl+PgDn | Ett år |
| Home, End | Månadens första och sista dag |
| T | I dag |
| M, Y | Fäll ut listan över månader eller år |
| Tab, Shift+Tab | Mellan dagarna, månaden och året |
| Enter, Space | Välj dagen: den förs in på raden |
| Esc | Stäng och lämna raden som den var |

Ett klick på en dag väljer den; ett klick på en pil, eller mushjulet, bläddrar månaden.

## Se även

- [`DateButton` i biblioteksreferensen](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md),
  [HistoryList](history-list.md)
- [Dialogrutor och kontroller](../09-dialogs-and-controls.md)
