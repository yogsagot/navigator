<!-- source: 3fe14bd186e9 -->
# TabView

Pagina's achter een rij tabbladen, één pagina tegelijk getoond: een dialoogvenster dat meerdere groepen instellingen
bevat. Elk kind is een pagina, en zijn tabblad draagt de `title` van de pagina als opschrift. Een `TabPage` is de
pagina die niets meer is dan dat: een container met een titel, waarvan de besturingselementen de id's van het
dialoogvenster houden.

![Een dialoogvenster met drie tabbladen, de pagina General getoond](../../en/widgets/shots/tab-view.svg)

## In opmaak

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

De eerste rij van een pagina is de basislijn van de tabbladen: plaats de besturingselementen vanaf `y: 1` of lager,
zoals in een dialoogvenster waarvan de eerste rij het kader is. Elke id hoort bij het dialoogvenster, op welke pagina
hij ook staat (`dialog.temp.value`).

## In Python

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

Elke widget kan een pagina zijn: een eigen component met een eigenschap `title` werkt even goed als een `TabPage`.
Wissel van pagina met `tabs.select(index)`, nooit door `current` toe te wijzen: `select` verbergt ook de andere en
verplaatst het toetsenbord.

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `current` | `0` | De index van de getoonde pagina. Wijzig het met `select()`. |
| `side` | `"top"` | `top`: omkaderde tabbladen boven de pagina; `left`: een kolom tabbladen ernaast; `simple`: kale opschriften boven een lijn. |
| `tooltips` | `[]` | De tooltip van elk tabblad, in de pas met de pagina's. |
| `joins_frame` | `False` | Of de uiteinden van de strook op het kader van de ouder liggen en het in T-stukken raken. |
| `TabPage.title` | `""` | Het opschrift op het tabblad van de pagina. |

Stijleigenschappen: `border` (`single`) voor de tabbladen en de basislijn; delen `::tab`, `::selected`, `::arrow` en
`::current`.

| Methode | Wat het doet |
|---|---|
| `select(index)` | Toont alleen pagina *index* en geeft die het toetsenbord |
| `pages` | De pagina's, in de volgorde van de tabbladen |
| `page_of(widget)` | De pagina waarop een widget staat |

## Toetsen

| Toets | Wat het doet |
|---|---|
| Ctrl+PgDn, Ctrl+PgUp | De volgende of vorige pagina, vanaf elke plek op een pagina (ook Ctrl+Tab, Ctrl+Shift+Tab) |
| PgDn, PgUp | Hetzelfde, tenzij het besturingselement met het toetsenbord ze zelf neemt |
| Left, Right, Home, End | Met het toetsenbord op de strook: een ander tabblad |
| Tab | Van de strook naar de pagina, waar het toetsenbord er het laatst was |

De strook komt als laatste in de Tab-volgorde van het dialoogvenster, na zijn knoppen. Een klik op een tabblad
selecteert het; tabbladen die niet passen scrollen tussen `←` en `→`.

## Zie ook

- [`TabView` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/tab_view/tab_view.md#tabview)
- [`TabPage` in de bibliotheekreferentie](../../../reference/navml/widgets/dialog/tab_page/tab_page.md#tabpage)
- [TabStrip](tab-strip.md), [Dialog](dialog.md), [StackLayout](stack-layout.md)
