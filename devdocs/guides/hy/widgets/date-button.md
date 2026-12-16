<!-- source: 2d50aa797923 -->
# DateButton

Ամսաթվի տողի կողքի `▐↓▌` կոճակը և այն `Calendar`-ը, որը նա բացում է. Turbo Vision-ի `TCalendarView` դասը՝ ընտրող կուրսորով։ Կոճակը կարդում է իր տողը ըստ `date_format`-ի, բացվում է այդ օրվա վրա (կամ այսօրվա) և ընտրված օրը հետ է գրում նույն ձևով։ [DateField](date-field.md)-ը մակագրություն, տող և այս կոճակն է՝ մեկում։

![Ամսաթվի տող՝ բացված օրացույցով, 2026 թվականի մարտ ամսի վրա](../../en/widgets/shots/date-button.svg)

## Նշագրման մեջ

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

`link`-ը նշում է այն տողը, որը կոճակը կարդում և լրացնում է։ Տողում Alt+Down-ը բացում է օրացույցը, ինչպես կոճակի վրա սեղմումը։

## Python-ում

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

`button.open()`-ը բացում է օրացույցը կոդից. այն վերադարձնում է `Calendar`-ը, կամ `None`, երբ տողը չի կարող ամսաթիվ ընդունել։

## Calendar-ը

Օրացույցը ցույց է տալիս մեկ ամիս. ամիսն ու տարին երկու սլաքի միջև վերևի տողում, շաբաթվա օրերի անունները, վեց շաբաթ, և դրանց տակ՝ կուրսորի տակի օրը՝ գրված `date_format`-ով. այն, ինչ կգրի ընտրությունը։ Շաբաթները սկսվում են երկուշաբթիից (`first_weekday`, կամ `CalendarView.default_first_weekday`՝ բոլոր օրացույցների համար)։ Ամսի կամ տարվա վրա սեղմումը բացում է դրանց ցուցակը։ `CalendarView`-ն նույն ցանցն է առանց շրջանակի՝ առանձին պատուհանի համար։

| `CalendarView`-ի հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `day` | `2000-01-01` | Կուրսորի տակի օրը. ցույց տրված ամիսը նրա ամիսն է։ |
| `first_weekday` | `0` | Առաջին սյունակի շաբաթվա օրը. 0-ն երկուշաբթին է, 6-ը՝ կիրակին։ |
| `date_format` | `""` | Ինչպես է շաբաթների տակի տողը գրում օրը. դատարկ՝ այդպիսի տող չկա։ |
| `system` | `"gregorian"` | Օրացույցը, որով կազմված է ցանցը, `navml.calendars.SYSTEMS`-ի բանալի։ |
| `label` | `""` | Օրացույցը, որով շաբաթների տակի տողը գրում է օրը։ |
| `compact` | `False` | Միայն ամսի շաբաթները, գրված տողը անմիջապես դրանց տակ։ |

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `link` | `None` | Տողը, որը կոճակը կարդում և լրացնում է։ |
| `date_format` | `"%d-%m-%Y"` | Ինչպես է տողը գրում ամսաթիվը՝ `strftime`-ի դիրեկտիվներով։ |

## Ստեղներ

Տողում.

| Ստեղն | Ինչ է անում |
|---|---|
| Alt+Down | Բացել օրացույցը |
| Up, Down | Փոխել ամսաթիվը տեքստային կուրսորի տակի դիրքով |

Օրացույցում.

| Ստեղն | Ինչ է անում |
|---|---|
| Left, Right, Up, Down | Մեկ օր, մեկ շաբաթ |
| PgUp, PgDn | Մեկ ամիս |
| Ctrl+PgUp, Ctrl+PgDn | Մեկ տարի |
| Home, End | Ամսի առաջին և վերջին օրը |
| T | Այսօր |
| M, Y | Բացել ամիսների կամ տարիների ցուցակը |
| Tab, Shift+Tab | Օրերի, ամսի և տարվա միջև |
| Enter, Space | Ընտրել օրը. այն գրվում է տողում |
| Esc | Փակել՝ տողը թողնելով ինչպես էր |

Օրվա վրա սեղմումն ընտրում է այն. սլաքի վրա սեղմումը կամ անիվը փոխում է ամիսը։

## Տե՛ս նաև

- [`DateButton` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/date_button/date_button.md#datebutton)
- [DateField](date-field.md), [TimeButton](time-button.md), [MaskedLine](masked-line.md), [HistoryList](history-list.md)
- [Երկխոսության պատուհաններ և կառավարման տարրեր](../09-dialogs-and-controls.md)
