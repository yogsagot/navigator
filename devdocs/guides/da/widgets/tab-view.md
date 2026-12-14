<!-- source: 3fe14bd186e9 -->
# TabView

Sider bag en række faner, én side vist ad gangen: en dialogboks, der rummer flere grupper af indstillinger. Hvert barn
er en side, og dens fane får sidens `title` som tekst. En `TabPage` er siden, der ikke er andet: en beholder med titel,
hvis kontrolelementer beholder dialogboksens id'er.

![En dialogboks med tre faner, siden General vist](../../en/widgets/shots/tab-view.svg)

## I markup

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

En sides første række er fanernes grundlinje: læg dens kontrolelementer ud fra `y: 1` eller lavere, som i en
dialogboks, hvis første række er dens ramme. Hvert id er dialogboksens, uanset hvilken side det står på
(`dialog.temp.value`).

## I Python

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

Enhver widget kan være en side: en selvstændig komponent med en `title`-egenskab virker lige så godt som en
`TabPage`. Skift side med `tabs.select(index)`, aldrig ved at tildele `current`: `select` skjuler også de andre og
flytter tastaturet.

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `current` | `0` | Indekset for den viste side. Skift den med `select()`. |
| `side` | `"top"` | `top`: faner i bokse over siden; `left`: en kolonne af faner ved siden af den; `simple`: bare tekster over en streg. |
| `tooltips` | `[]` | Hver fanes tooltip, i takt med siderne. |
| `joins_frame` | `False` | Om strimlens ender ligger på forælderens ramme og møder den i T-stykker. |
| `TabPage.title` | `""` | Teksten på sidens fane. |

Stilegenskaber: `border` (`single`) for fanerne og grundlinjen; dele `::tab`, `::selected`, `::arrow` og
`::current`.

| Metode | Hvad den gør |
|---|---|
| `select(index)` | Vis side *index* alene, og giv den tastaturet |
| `pages` | Siderne, i fanernes rækkefølge |
| `page_of(widget)` | Den side, en widget står på |

## Taster

| Tast | Hvad den gør |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Den næste eller forrige side, fra hvor som helst på en side (også Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Det samme, medmindre kontrolelementet med tastaturet tager dem |
| Left, Right, Home, End | Med tastaturet på strimlen: en anden fane |
| Tab | Fra strimlen ind på siden, hvor tastaturet sidst var på den |

Strimlen kommer sidst i dialogboksens Tab-rækkefølge, efter dens knapper. Et klik på en fane vælger den; faner, der
ikke er plads til, ruller mellem `←` og `→`.

## Se også

- [`TabView` i biblioteksreferencen](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` i biblioteksreferencen](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
