<!-- source: 712ab3f62a2c -->
# HistoryList

Նախկինում մուտքագրված տողերի ցուցակը, որը մուտքագրման տողի վրա բացում է նրա կողքի `▐↓▌` կոճակը. Turbo Vision-ի `THistory`-ն և `THistoryWindow`-ն։ Դուք տեղադրում եք կոճակը՝ `History`-ն, իսկ ցուցակը՝ `HistoryList`-ը, այն է, ինչ նա բացում է։ Միևնույն `history_id`-ն անվանող բոլոր կոճակները կիսում են մեկ ցուցակ, որը սեսիաների միջև պահվում է տվյալների բազայում։

![«Find» երկխոսության պատուհան՝ տողի վրա բացված պատմությամբ, կուրսորը երկրորդ տարրի վրա](../../en/widgets/shots/history-list.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

#: Ask what to look for, offering what was looked for before.
FindDialog(Dialog):
    modal_width: 44
    modal_height: 12
    title: "Find"

    Label:
        x: 2
        y: 2
        width: 20
        text: "~T~ext to find"
        link: text

    InputLine:
        id: text
        x: 3
        y: 3
        anchors:
            right: 6

    History:
        link: text
        history_id: "find"
        y: 3
        width: 3
        anchors:
            right: 3
```

Կոճակը գալիս է անմիջապես իր տողից հետո և անվանում է տողը `link`-ով։ [Field](field.md)-ը մակագրություն, տող և այս կոճակն է՝ մեկում. դաշտի վրա `history_id: "find"` գրելը բավական է։

## Python-ում

<!-- shot: 48x14 -->
```python
from navml.history import HISTORY
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label


def example() -> Dialog:
    for earlier in ("TODO", "def render", "class Widget", "import asyncio"):
        HISTORY.add("find", earlier)          # newest first: "import asyncio" on top
    dialog = Dialog(title="Find", modal_width=44, modal_height=12)
    text = InputLine(parent=dialog, x=3, y=3, width=35, value="on_key")
    Label(parent=dialog, x=2, y=2, width=20, text="~T~ext to find", link=text)
    History(parent=dialog, x=38, y=3, width=3, link=text, history_id="find")
    return dialog
```

`HISTORY`-ն այն պահոցն է, որն օգտագործում է յուրաքանչյուր կոճակ. `add(id, text)`-ը տողը դնում է վերևում (ցուցակը պահում է քսանը՝ նորագույնը առաջինը), `entries(id)`-ն կարդում է մեկը հետ, `remove`-ը և `clear`-ը մոռանում են։ Նկարի ցուցակը բացել է `History.open()`-ը, ինչպես դա անում է Down-ը տողում։ Այն նախ գրանցել է տողի սեփական `on_key`-ը, ուստի ցուցակը բացվում է երկրորդ տարրի վրա՝ դրանից առաջ եղածի։

Մուտքագրվածը հիշելու համար ուրիշ ոչինչ անել պետք չէ. երկխոսության պատուհանն ընդունելը գրանցում է պատմություն ունեցող յուրաքանչյուր տող, իսկ չեղարկելը ոչինչ չի գրանցում։ Կանչեք `button.record()`՝ դա ինքներդ անելու համար։

### Փոխարենը՝ հաստատուն ցուցակ

`choices` ստացած կոճակը պատմության փոխարեն բացում է դրանք. ցուցակ, որը տալիս է ծրագիրը, օրինակ՝ այն օգտատերերը, որոնց կարող է տրվել ֆայլը։ Այն ոչինչ չի գրանցում, բացվում է այն տարրի վրա, որն արդեն կա տողում, և մուտքագրումը որոնում է դրանում։

```python
from navml.widgets.dialog.history import History
from navml.widgets.dialog.input_line import InputLine

owner = InputLine(x=3, y=3, width=20, value="root")
users = History(x=23, y=3, width=3, link=owner, choices=["root", "daemon", "www-data", "nobody"])
```

## Հատկություններ

`History`-ն՝ կոճակը.

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `link` | `None` | [InputLine](input-line.md)-ը, որի տեքստը այն հիշում և փոխարինում է։ |
| `history_id` | `""` | Որ ցուցակը. նույն id-ն անվանող բոլոր կոճակները կիսում են այն։ |
| `choices` | `[]` | Հաստատուն ցուցակ, որը բացվում է պատմության փոխարեն, երբ դատարկ չէ։ |

`store`-ը այն `HistoryStore`-ն է, որից այն կարդում է՝ `HISTORY`-ն, եթե ծրագիրը այլ բան չի տալիս։ Նրա բացած `HistoryList`-ը [ListViewer](list-viewer.md) է, որը յուրաքանչյուր կողմից մեկ սյունակով ավելի լայն է, քան տողը, և ութ տող բարձրություն ունի՝ կտրված երկխոսության պատուհանի սահմաններով։

## Իրադարձություններ և ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Down տողում կամ սեղմում `▐↓▌`-ի վրա | Գրանցում է տողը և բացում ցուցակը |
| Enter, կրկնակի սեղմում | Տարրը դնում է տողում՝ ամբողջությամբ ընտրված, որպեսզի մուտքագրումը փոխարինի այն |
| Esc | Փակում է ցուցակը. տողը մնում է այնպես, ինչպես էր |
| Del | Մոռանում է կուրսորի տակ գտնվող տարրը (միայն պատմության դեպքում) |
| Մուտքագրում | Որոնում է `choices` ցուցակում. այդպես սկսվող առաջին տարրը |

## Տե՛ս նաև

- [`History` և `HistoryList` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/history/history.md#history)
- [Field](field.md), [InputLine](input-line.md), [ListViewer](list-viewer.md)
- [Տվյալների բազան](../12-database.md)
