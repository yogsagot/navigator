<!-- source: 3fe14bd186e9 -->
# TabView

Sidor bakom en rad med flikar, en sida i taget: en dialogruta som håller flera grupper av inställningar. Varje barn
är en sida, och dess flik har sidans `title` som rubrik. En `TabPage` är sidan som inte är något mer: en behållare med
titel vars kontroller behåller dialogrutans id:n.

![En dialogruta med tre flikar, med sidan General framme](../../en/widgets/shots/tab-view.svg)

## I märkspråket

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

En sidas första rad är flikarnas baslinje: lägg ut dess kontroller från `y: 1` eller lägre, som i en dialogruta vars
första rad är dess ram. Varje id hör till dialogrutan, vilken sida den än står på (`dialog.temp.value`).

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

Vilken widget som helst kan vara en sida: en egen komponent med en egenskap `title` fungerar lika bra som en
`TabPage`. Byt sida med `tabs.select(index)`, aldrig genom att tilldela `current`: `select` döljer också de andra och
flyttar tangentbordet.

## Egenskaper

| Egenskap | Standard | Vad det är |
|---|---|---|
| `current` | `0` | Index för sidan som visas. Ändra det med `select()`. |
| `side` | `"top"` | `top`: inramade flikar ovanför sidan; `left`: en kolumn med flikar bredvid den; `simple`: nakna rubriker ovanför en linje. |
| `tooltips` | `[]` | Varje fliks verktygstips, i takt med sidorna. |
| `joins_frame` | `False` | Om listens ändar ligger på förälderns ram och möter den i T-korsningar. |
| `TabPage.title` | `""` | Rubriken på sidans flik. |

Stilegenskaper: `border` (`single`) för flikarna och baslinjen; delarna `::tab`, `::selected`, `::arrow` och
`::current`.

| Metod | Vad den gör |
|---|---|
| `select(index)` | Visa endast sidan *index* och ge den tangentbordet |
| `pages` | Sidorna, i flikordning |
| `page_of(widget)` | Sidan som en widget står på |

## Tangenter

| Tangent | Vad den gör |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | Nästa eller föregående sida, var som helst på en sida (även Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Detsamma, om inte kontrollen som har tangentbordet tar dem |
| Left, Right, Home, End | Med tangentbordet på fliklisten: en annan flik |
| Tab | Från fliklisten in på sidan, dit där tangentbordet senast var på den |

Fliklisten kommer sist i dialogrutans tabbordning, efter knapparna. Ett klick på en flik väljer den; flikar som inte
får plats rullas mellan `←` och `→`.

## Se även

- [`TabView` i biblioteksreferensen](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` i biblioteksreferensen](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
