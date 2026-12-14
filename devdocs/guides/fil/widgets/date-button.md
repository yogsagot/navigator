<!-- source: 2d50aa797923 -->
# DateButton

Ang `▐↓▌` sa tabi ng isang linya ng petsa, at ang `Calendar` na ibinababa nito: ang `TCalendarView` ng Turbo Vision na may cursor na pumipili. Binabasa ng button ang linya nito ayon sa `date_format`, bumubukas sa araw na iyon (o ngayon), at isinusulat pabalik ang napiling araw sa parehong pagbaybay. Ang [DateField](date-field.md) ay caption, linya at ang button na ito sa iisa.

![Isang linya ng petsa na nakababa ang calendar nito, sa Marso 2026](../../en/widgets/shots/date-button.svg)

## Sa markup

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

Pinangangalanan ng `link` ang linyang binabasa at pinupunan ng button. Ibinababa ng Alt+Down sa linya ang calendar, gaya ng ginagawa ng click sa button.

## Sa Python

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

Ibinababa ng `button.open()` ang calendar mula sa code; isinasagot nito ang `Calendar`, o `None` kapag hindi makatanggap ng petsa ang linya.

## Ang Calendar

Nagpapakita ang calendar ng isang buwan: ang buwan at taon sa pagitan ng dalawang arrow sa itaas na hilera, ang mga pangalan ng araw ng linggo, anim na linggo, at sa ilalim ng mga ito ang araw sa ilalim ng cursor na binaybay sa `date_format` -- ang isusulat ng pagpili. Nagsisimula ang mga linggo sa Lunes (`first_weekday`, o `CalendarView.default_first_weekday` para sa bawat calendar). Ang click sa buwan o sa taon ay nagbababa ng listahan ng mga ito. Ang `CalendarView` ay ang parehong grid nang walang frame, para sa sarili nitong window.

| Property ng `CalendarView` | Default | Ano ito |
|---|---|---|
| `day` | `2000-01-01` | Ang araw sa ilalim ng cursor; ang buwang ipinapakita ay ang buwan nito. |
| `first_weekday` | `0` | Ang araw ng linggo ng unang column: ang 0 ay Lunes, ang 6 ay Linggo. |
| `date_format` | `""` | Kung paano binabaybay ng hilera sa ilalim ng mga linggo ang araw; kung walang laman, walang ganoong hilera. |
| `system` | `"gregorian"` | Ang kalendaryo ng grid, isang key ng `navml.calendars.SYSTEMS`. |
| `label` | `""` | Ang kalendaryo kung saan binabaybay ng hilera sa ilalim ng mga linggo ang araw. |
| `compact` | `False` | Ang mga linggo lamang na mayroon ang buwan, ang binaybay na hilera ay agad sa ilalim ng mga ito. |

## Mga property

| Property | Default | Ano ito |
|---|---|---|
| `link` | `None` | Ang linyang binabasa at pinupunan ng button. |
| `date_format` | `"%d-%m-%Y"` | Kung paano binabaybay ng linya ang petsa, sa mga directive ng `strftime`. |

## Mga key

Sa linya:

| Key | Ginagawa nito |
|---|---|
| Alt+Down | Ibaba ang calendar |
| Up, Down | Baguhin ang petsa ng isa sa bahaging nasa ilalim ng caret |

Sa calendar:

| Key | Ginagawa nito |
|---|---|
| Left, Right, Up, Down | Isang araw, isang linggo |
| PgUp, PgDn | Isang buwan |
| Ctrl+PgUp, Ctrl+PgDn | Isang taon |
| Home, End | Ang una at huling araw ng buwan |
| T | Ngayon |
| M, Y | Ibaba ang listahan ng mga buwan o mga taon |
| Tab, Shift+Tab | Sa pagitan ng mga araw, ng buwan at ng taon |
| Enter, Space | Piliin ang araw: napupunta ito sa linya |
| Esc | Isara, iniiwan ang linya gaya ng dati |

Pinipili ng click sa isang araw ang araw na iyon; ang click sa isang arrow, o ang wheel ng mouse, ay naglilipat ng buwan.

## Tingnan din

- [`DateButton` sa sanggunian ng library](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Mga dialog at control](../09-dialogs-and-controls.md)
