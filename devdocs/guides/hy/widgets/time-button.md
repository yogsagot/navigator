<!-- source: 5f9aca1879be -->
# TimeButton

Ժամի տողի կողքի `▐↓▌` կոճակը և այն `TimePicker`-ը, որը նա բացում է. փոքր ժամացույցի դեմք՝ ժամերը, րոպեները և վայրկյանները կողք կողքի, յուրաքանչյուրի վերևում և ներքևում՝ սլաք։ Կոճակը կարդում է իր տողը ըստ `time_format`-ի, բացվում է այդ ժամի վրա (կամ ներկա պահի) և ընտրված ժամը հետ է գրում նույն ձևով։ [TimeField](time-field.md)-ը մակագրություն, տող և այս կոճակն է՝ մեկում։

![Ժամի տող՝ 09:30:00-ի վրա բացված ընտրիչով](../../en/widgets/shots/time-button.svg)

## Նշագրման մեջ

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

`link`-ը նշում է այն տողը, որը կոճակը կարդում և լրացնում է։ Տողում Alt+Down-ը բացում է ընտրիչը, ինչպես կոճակի վրա սեղմումը։

## Python-ում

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

`button.open()`-ը բացում է ընտրիչը կոդից. այն վերադարձնում է `TimePicker`-ը, կամ `None`, երբ տողը չի կարող ժամ ընդունել։

## TimePicker-ը

| `TimePicker`-ի հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `values` | `(0, 0, 0)` | Ժամերը, րոպեները և վայրկյանները, միշտ 24-ժամյա։ |
| `column` | `0` | Դրանցից որն են փոխում ստեղները. 0, 1 կամ 2։ |
| `seconds` | `True` | Արդյոք վայրկյանները ցույց են տրվում և փոխվում։ |
| `twelve` | `False` | Արդյոք ժամը ցույց է տրվում 1-ից 12, վերջում `am`/`pm` սյունակով։ |

Կոճակը `seconds`-ը և `twelve`-ը նշանակում է իր ձևաչափից. `%S`-ը ցույց է տալիս վայրկյանները, `%p`-ն՝ `am`/`pm` սյունակը։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `link` | `None` | Տողը, որը կոճակը կարդում և լրացնում է։ |
| `time_format` | `"%H:%M:%S"` | Ինչպես է տողը գրում ժամը՝ `strftime`-ի դիրեկտիվներով։ |

## Ստեղներ

Տողում.

| Ստեղն | Ինչ է անում |
|---|---|
| Alt+Down | Բացել ընտրիչը |
| Up, Down | Փոխել ժամը տեքստային կուրսորի տակի դիրքով |

Ընտրիչում.

| Ստեղն | Ինչ է անում |
|---|---|
| Left, Right, Tab, Shift+Tab | Ընտրել ժամերը, րոպեները կամ վայրկյանները |
| Up, Down | Ընտրվածը փոխել մեկով՝ շրջանաձև |
| PgUp, PgDn | Փոխել այն տասով |
| երկու թվանշան | Նշանակել այն և անցնել հաջորդին |
| N | Հիմա |
| A, P | Առավոտ կամ կեսօրից հետո՝ 12-ժամյա դեմքի վրա |
| Enter | Ընտրել. ժամը գրվում է տողում |
| Esc | Փակել՝ տողը թողնելով ինչպես էր |

Թվի վրա սեղմումն ընտրում է այն, `▲`-ի կամ `▼`-ի վրա սեղմումը փոխում է այն, իսկ թվի վրա անիվը փոխում է հենց այդ թիվը։

## Տե՛ս նաև

- [`TimeButton` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/time_button/time_button.md#timebutton)
- [TimeField](time-field.md), [DateButton](date-button.md), [MaskedLine](masked-line.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
