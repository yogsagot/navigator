<!-- source: 3fe14bd186e9 -->
# TabView

Էջեր ներդիրների շարքի հետևում, միաժամանակ ցույց տրված մեկ էջով. երկխոսության պատուհան, որը պահում է կարգավորումների մի քանի խումբ։ Յուրաքանչյուր զավակ էջ է, և նրա ներդիրի մակագրությունը էջի `title`-ն է։ `TabPage`-ն այն էջն է, որն ուրիշ ոչինչ չէ. վերնագրով բեռնարկղ, որի կառավարման տարրերը պահում են երկխոսության պատուհանի id-ները։

![Երկխոսության պատուհան՝ երեք ներդիրով, իր General էջը ցույց տրված](../../en/widgets/shots/tab-view.svg)

## Նշագրման մեջ

```nml
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView

#: Options, a page to a group.
OptionsDialog(Dialog):
    modal_width: 50
    modal_height: 13
    title: "Options"

    TabView:
        id: tabs
        y: 1
        height: 8
        anchors:
            left: 0
            right: 0
        tooltips: ["How it starts", "What it shows", "Where files go"]

        TabPage:
            id: general
            title: "General"

            CheckBoxes:
                id: startup
                x: 2
                y: 2
                height: 2
                anchors:
                    right: 2
                items: ["~R~estore the desktop", "~S~how the clock"]

        TabPage:
            id: display
            title: "Display"

        TabPage:
            id: paths
            title: "Paths"

            Field:
                id: temp
                x: 2
                y: 2
                anchors:
                    right: 2
                label_text: "~T~emporary"
                label_width: 11
```

Էջի առաջին շարքը ներդիրների հիմքի գիծն է. դասավորեք նրա կառավարման տարրերը `y: 1`-ից կամ ավելի ներքև, ինչպես երկխոսության պատուհանում, որի առաջին շարքը նրա շրջանակն է։ Յուրաքանչյուր id երկխոսության պատուհանինն է, անկախ նրանից, թե որ էջում է (`dialog.temp.value`)։

## Python-ում

<!-- shot: 56x16 -->
```python
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.tab_page import TabPage
from navml.widgets.dialog.tab_view import TabView


def example() -> Dialog:
    dialog = Dialog(title="Options", modal_width=50, modal_height=13)
    tabs = TabView(parent=dialog, x=0, y=1, width=50, height=8)
    general = TabPage(parent=tabs, title="General")
    CheckBoxes(parent=general, x=2, y=2, width=44, height=2,
               items=["~R~estore the desktop", "~S~how the clock"], value=0b10)
    TabPage(parent=tabs, title="Display")
    TabPage(parent=tabs, title="Paths")
    return dialog
```

Ցանկացած վիջեթ կարող է էջ լինել. `title` հատկությամբ սեփական բաղադրիչը աշխատում է նույնքան լավ, որքան `TabPage`-ը։ Էջերը փոխեք `tabs.select(index)`-ով, երբեք `current`-ին վերագրելով. `select`-ը նաև թաքցնում է մյուսները և տեղափոխում ստեղնաշարը։

## Հատկություններ

| Հատկություն | Լռելյայն | Ինչ է այն |
|---|---|---|
| `current` | `0` | Ցույց տրվող էջի ինդեքսը։ Փոխեք այն `select()`-ով։ |
| `side` | `"top"` | `top`՝ շրջանակված ներդիրներ էջի վերևում. `left`՝ ներդիրների սյունակ դրա կողքին. `simple`՝ մերկ մակագրություններ գծի վերևում։ |
| `tooltips` | `[]` | Յուրաքանչյուր ներդիրի հուշումը (tooltip)՝ էջերին համապատասխան։ |
| `joins_frame` | `False` | Արդյոք գոտու ծայրերը ընկած են ծնողի շրջանակի վրա՝ հանդիպելով դրան T-աձև միացումներով։ |
| `TabPage.title` | `""` | Էջի ներդիրի մակագրությունը։ |

Ոճի հատկություններ. `border` (`single`) ներդիրների և հիմքի գծի համար. մասեր՝ `::tab`, `::selected`, `::arrow` և `::current`։

| Մեթոդ | Ինչ է անում |
|---|---|
| `select(index)` | Ցույց տալ միայն *index* էջը և տալ նրան ստեղնաշարը |
| `pages` | Էջերը՝ ներդիրների հերթականությամբ |
| `page_of(widget)` | Էջը, որում գտնվում է վիջեթը |

## Ստեղներ

| Ստեղն | Ինչ է անում |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Հաջորդ կամ նախորդ էջը՝ էջի ցանկացած տեղից (նաև Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Նույնը, եթե ստեղնաշարն ունեցող կառավարման տարրը դրանք իրեն չի վերցնում |
| Left, Right, Home, End | Երբ ստեղնաշարը գոտու վրա է. մեկ այլ ներդիր |
| Tab | Գոտուց էջի մեջ, այնտեղ, որտեղ վերջին անգամ էր ստեղնաշարը դրանում |

Գոտին վերջինն է երկխոսության պատուհանի Tab-ով անցման կարգում՝ նրա կոճակներից հետո։ Ներդիրի վրա սեղմումն ընտրում է այն. չտեղավորվող ներդիրները ոլորվում են `←`-ի և `→`-ի միջև։

## Տե՛ս նաև

- [`TabView` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` գրադարանի տեղեկատուում](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
