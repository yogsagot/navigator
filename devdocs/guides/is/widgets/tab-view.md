<!-- source: 3fe14bd186e9 -->
# TabView

Síður á bak við röð flipa, ein síða sýnd í einu: svargluggi sem geymir nokkra hópa stillinga. Hvert barn er síða, og
flipi hennar ber `title` síðunnar sem yfirskrift. `TabPage` er síðan sem er ekkert meira: ílát með titli þar sem
stýringarnar halda auðkennum svargluggans.

![Svargluggi með þrjá flipa, síðan General sýnd](../../en/widgets/shots/tab-view.svg)

## Í ívafi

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

Fyrsta lína síðu er grunnlína flipanna: raðaðu stýringum hennar frá `y: 1` eða neðar, eins og í svarglugga þar sem
fyrsta línan er ramminn. Hvert auðkenni tilheyrir svarglugganum, á hvaða síðu sem það er (`dialog.temp.value`).

## Í Python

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

Hvaða viðmótshluti sem er getur verið síða: eigin íhlutur með eiginleikann `title` virkar jafnvel og `TabPage`.
Skiptu um síðu með `tabs.select(index)`, aldrei með því að úthluta `current`: `select` felur líka hinar og færir
lyklaborðið.

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `current` | `0` | Vísir síðunnar sem er sýnd. Breyttu honum með `select()`. |
| `side` | `"top"` | `top`: flipar í kössum yfir síðunni; `left`: dálkur flipa við hlið hennar; `simple`: berar yfirskriftir yfir línu. |
| `tooltips` | `[]` | Ábending hvers flipa, í takt við síðurnar. |
| `joins_frame` | `False` | Hvort endar strimilsins liggja á ramma foreldrisins og mæta honum í T-mótum. |
| `TabPage.title` | `""` | Yfirskriftin á flipa síðunnar. |

Stíleiginleikar: `border` (`single`) fyrir flipana og grunnlínuna; hlutarnir `::tab`, `::selected`, `::arrow` og
`::current`.

| Aðferð | Hvað hún gerir |
|---|---|
| `select(index)` | Sýnir síðuna *index* eina og gefur henni lyklaborðið |
| `pages` | Síðurnar, í röð flipanna |
| `page_of(widget)` | Síðan sem viðmótshluti er á |

## Lyklar

| Lykill | Hvað hann gerir |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Næsta eða fyrri síða, hvaðan sem er á síðu (líka Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Það sama, nema stýringin sem hefur lyklaborðið taki þá |
| Left, Right, Home, End | Með lyklaborðið á strimlinum: annar flipi |
| Tab | Af strimlinum inn á síðuna, þangað sem lyklaborðið var síðast á henni |

Strimillinn kemur síðastur í Tab-röð svargluggans, á eftir hnöppunum. Smellur á flipa velur hann; flipar sem komast
ekki fyrir skruna milli `←` og `→`.

## Sjá einnig

- [`TabView` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` í uppflettiriti forritasafns](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
