<!-- source: f217fd9d443a -->
# WindowStrip

De vensters van een [Desktop](desktop.md) op één regel, op nummer, het bovenste gemarkeerd; een klik op een ervan brengt het naar voren en het muiswiel loopt ze langs. Navigator zet de strook aan de rechterkant van zijn menubalk. Hij tekent niets zolang er minder dan twee vensters zijn, want één is nooit uit het zicht.

![Een menubalk met de vensterstrook aan de rechterkant, boven drie vensters](../../en/widgets/shots/window-strip.svg)

## In opmaak

```nml
from navml.widgets.desktop import Desktop
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip

#: A menu bar over a desktop, the windows listed at the bar's right end.
Screen:
    Desktop:
        id: desktop
        y: 1
        anchors:
            left: 0
            right: 0
            bottom: 0

    MenuBar:
        id: menu
        y: 0
        height: 1
        anchors:
            left: 0
            right: 0

    WindowStrip:
        desktop: desktop
        labels: True
        align: "right"
        y: 0
        height: 1
        anchors:
            left: 10
            right: 1
```

De strook komt na de balk, zodat hij eroverheen tekent.

## In Python

<!-- shot: 60x12 -->
```python
from navkit.widget import Widget
from navml.widgets import Desktop, Window
from navml.widgets.menu.menu_bar import MenuBar
from navml.widgets.window_strip import WindowStrip


def example() -> Widget:
    screen = Widget()
    desktop = Desktop(parent=screen)
    desktop.pin_rect(0, 1, 60, 11)
    for k, title in enumerate(("Notes", "Log", "Bookmarks")):
        desktop.open(Window(title=title, x=2 + 6 * k, y=1 + 2 * k, width=30, height=6))
    bar = MenuBar(parent=screen)
    bar.pin_rect(0, 0, 60, 1)
    bar.add_submenu("~F~ile")
    # Bound, not assigned: a plain parent lays an assigned rectangle out to its own size.
    strip = WindowStrip(parent=screen)
    strip.pin_rect(10, 0, 49, 1)
    strip.desktop = desktop
    strip.labels = True
    strip.align = "right"
    return screen
```

## Eigenschappen

| Eigenschap | Standaard | Wat het is |
|---|---|---|
| `desktop` | `None` | Het bureaublad waarvan de vensters worden opgesomd. |
| `labels` | `False` | Of een chip na zijn nummer de `short_name()` van het venster draagt. |
| `align` | `"left"` | Aan welke kant van zijn breedte de chips blijven: `"left"` of `"right"`. |

Namen die te lang zijn voor de breedte worden gelijkmatig ingekort, tot alleen de nummers over zijn; wat dan nog niet past wordt aan het eind geteld als `+3`. De tooltip van een chip is de volledige naam van zijn venster en de toets die het naar voren brengt.

Zijn delen voor een stylesheet: `WindowStrip::chip` en `WindowStrip::number`, elk met `:selected` voor het bovenste venster.

## Events en toetsen

Hij neemt geen toetsen aan. Een klik op een chip activeert dat venster; het muiswiel boven de strook brengt het volgende of vorige nummer naar voren, rond van het laatste naar het eerste.

## Zie ook

- [`WindowStrip` in de bibliotheekreferentie](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Vensters en menu's](../10-windows-and-menus.md)
