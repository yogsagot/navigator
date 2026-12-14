<!-- source: f217fd9d443a -->
# WindowStrip

Vinduene på et [Desktop](desktop.md) på én linje, etter nummer, med det øverste merket; et klikk på ett henter det
fram, og musehjulet blar gjennom dem. Navigator setter den ytterst til høyre i menylinjen. Den tegner ingenting så
lenge det er færre enn to vinduer, siden ett aldri er ute av syne.

![En menylinje med vindusstripen ytterst til høyre, over tre vinduer](../../en/widgets/shots/window-strip.svg)

## I markering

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

Stripen kommer etter linjen, så den tegnes over den.

## I Python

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

## Egenskaper

| Egenskap | Standard | Hva den er |
|---|---|---|
| `desktop` | `None` | Skrivebordet hvis vinduer listes. |
| `labels` | `False` | Om en brikke (chip) viser vinduets `short_name()` etter nummeret. |
| `align` | `"left"` | Hvilken ende av bredden brikkene holder seg til: `"left"` eller `"right"`. |

Navn som er for lange for bredden, kortes jevnt ned, helt til bare numrene står igjen; det som fortsatt ikke får plass,
telles opp på slutten som `+3`. En brikkes verktøytips er vinduets fulle navn og tasten som henter det fram.

Delene for et stilark: `WindowStrip::chip` og `WindowStrip::number`, hver med `:selected` for det øverste vinduet.

## Hendelser og taster

Den tar ingen taster. Et klikk på en brikke aktiverer det vinduet; musehjulet over stripen henter fram neste eller
forrige nummer, rundt fra det siste til det første.

## Se også

- [`WindowStrip` i bibliotekreferansen](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Vinduer og menyer](../10-windows-and-menus.md)
