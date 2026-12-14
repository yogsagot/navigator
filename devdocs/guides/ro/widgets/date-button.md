<!-- source: 2d50aa797923 -->
# DateButton

`▐↓▌` de lângă o linie de dată și `Calendar`-ul pe care îl desfășoară: `TCalendarView` din Turbo Vision, cu un cursor care alege. Butonul își citește linia după `date_format`, se deschide la acea zi (sau la ziua de azi) și scrie înapoi ziua aleasă în aceeași formă. Un [DateField](date-field.md) este un titlu, o linie și acest buton laolaltă.

![O linie de dată cu calendarul desfășurat, la martie 2026](../../en/widgets/shots/date-button.svg)

## În marcaj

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

`link` numește linia pe care butonul o citește și o completează. Alt+Down în linie desfășoară calendarul, la fel ca un clic pe buton.

## În Python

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

`button.open()` desfășoară calendarul din cod; întoarce `Calendar`-ul, sau `None` când linia nu poate primi o dată.

## Calendar

Calendarul arată o lună: luna și anul între două săgeți pe rândul de sus, numele zilelor săptămânii, șase săptămâni și, sub ele, ziua de sub cursor scrisă după `date_format` -- ce va scrie alegerea. Săptămânile încep luni (`first_weekday`, sau `CalendarView.default_first_weekday` pentru toate calendarele). Un clic pe lună sau pe an desfășoară o listă a acestora. `CalendarView` este aceeași grilă fără cadru, pentru o fereastră proprie.

| Proprietate `CalendarView` | Implicit | Ce este |
|---|---|---|
| `day` | `2000-01-01` | Ziua de sub cursor; luna arătată este luna ei. |
| `first_weekday` | `0` | Ziua săptămânii din prima coloană: 0 este luni, 6 este duminică. |
| `date_format` | `""` | Cum scrie ziua rândul de sub săptămâni; gol, rândul lipsește. |
| `system` | `"gregorian"` | Calendarul în care este grila, o cheie din `navml.calendars.SYSTEMS`. |
| `label` | `""` | Calendarul în care rândul de sub săptămâni scrie ziua. |
| `compact` | `False` | Doar săptămânile pe care le are luna, cu rândul scris imediat sub ele. |

## Proprietăți

| Proprietate | Implicit | Ce este |
|---|---|---|
| `link` | `None` | Linia pe care butonul o citește și o completează. |
| `date_format` | `"%d-%m-%Y"` | Cum scrie linia o dată, în directivele lui `strftime`. |

## Taste

În linie:

| Tastă | Ce face |
|---|---|
| Alt+Down | Desfășoară calendarul |
| Up, Down | Schimbă data cu câte o unitate la poziția de sub cursorul de text |

În calendar:

| Tastă | Ce face |
|---|---|
| Left, Right, Up, Down | O zi, o săptămână |
| PgUp, PgDn | O lună |
| Ctrl+PgUp, Ctrl+PgDn | Un an |
| Home, End | Prima și ultima zi a lunii |
| T | Azi |
| M, Y | Desfășoară lista lunilor sau a anilor |
| Tab, Shift+Tab | Între zile, lună și an |
| Enter, Space | Alege ziua: aceasta intră în linie |
| Esc | Închide, lăsând linia așa cum era |

Un clic pe o zi o alege; un clic pe o săgeată, sau rotița mouse-ului, schimbă luna.

## Vedeți și

- [`DateButton` în referința bibliotecii](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Casete de dialog și controale](../09-dialogs-and-controls.md)
