<!-- source: 3fe14bd186e9 -->
# TabView

Kaartide rea taga olevad lehed, korraga on näha üks leht: dialoogiaken, mis hoiab mitut sätterühma. Iga laps on leht
ja selle kaardi pealdiseks on lehe `title`. `TabPage` on leht, mis pole midagi enamat: pealkirjaga konteiner, mille
juhtelemendid säilitavad dialoogi id-d.

![Kolme kaardiga dialoogiaken, näha on leht General](../../en/widgets/shots/tab-view.svg)

## Märgistuses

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

Lehe esimene rida on kaartide alusjoon: paigutage selle juhtelemendid alates `y: 1` või allapoole, nagu dialoogis,
mille esimene rida on selle raam. Iga id on dialoogi oma, olenemata sellest, millisel lehel see on
(`dialog.temp.value`).

## Pythonis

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

Leheks võib olla iga vidin: omaette komponent omadusega `title` toimib sama hästi kui `TabPage`. Vahetage lehti
väljakutsega `tabs.select(index)`, mitte kunagi omadusele `current` omistades: `select` peidab ka teised ja liigutab
klaviatuuri.

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `current` | `0` | Näidatava lehe indeks. Muutke seda meetodiga `select()`. |
| `side` | `"top"` | `top`: raamitud kaardid lehe kohal; `left`: kaartide veerg selle kõrval; `simple`: paljad pealdised joone kohal. |
| `tooltips` | `[]` | Iga kaardi vihje (tooltip), lehtedega samas järjekorras. |
| `joins_frame` | `False` | Kas riba otsad on vanema raamil, kohtudes sellega T-ühendustes. |
| `TabPage.title` | `""` | Pealdis lehe kaardil. |

Stiiliomadused: `border` (`single`) kaartide ja alusjoone jaoks; osad `::tab`, `::selected`, `::arrow` ja
`::current`.

| Meetod | Mida see teeb |
|---|---|
| `select(index)` | Näitab ainult lehte *index* ja annab sellele klaviatuuri |
| `pages` | Lehed kaartide järjekorras |
| `page_of(widget)` | Leht, millel vidin on |

## Klahvid

| Klahv | Mida see teeb |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Järgmine või eelmine leht, lehe mis tahes kohast (ka Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Sama, kui klaviatuuriga juhtelement neid endale ei võta |
| Left, Right, Home, End | Kui klaviatuur on ribal: teine kaart |
| Tab | Ribalt lehele, sinna, kus klaviatuur sellel viimati oli |

Riba tuleb dialoogi Tab-järjekorras viimasena, pärast selle nuppe. Klõps kaardil valib selle; kaardid, mis ära ei
mahu, keritakse märkide `←` ja `→` vahel.

## Vaata ka

- [`TabView` teegi teatmikus](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` teegi teatmikus](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
