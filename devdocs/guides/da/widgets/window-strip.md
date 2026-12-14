<!-- source: f217fd9d443a -->
# WindowStrip

Vinduerne på et [Desktop](desktop.md) på én linje, efter nummer, med det øverste markeret; et klik på et bringer det
frem, og musehjulet går igennem dem. Navigator sætter den i højre ende af sin menulinje. Den tegner intet, så længe
der er færre end to vinduer, for ét er aldrig ude af syne.

![En menulinje med vindueslisten i højre ende, over tre vinduer](../../en/widgets/shots/window-strip.svg)

## I markup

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

Listen kommer efter menulinjen, så den tegnes oven på den.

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

## Egenskaber

| Egenskab | Standard | Hvad den er |
|---|---|---|
| `desktop` | `None` | Skrivebordet, hvis vinduer vises. |
| `labels` | `False` | Om en chip bærer vinduets `short_name()` efter sit nummer. |
| `align` | `"left"` | Hvilken ende af dens bredde chipsene holder sig til: `"left"` eller `"right"`. |

Navne, der er for lange til bredden, afkortes ligeligt, helt ned til numrene alene; det, der stadig ikke er plads til,
tælles op til sidst som `+3`. En chips tooltip er dens vindues fulde navn og tasten, der bringer det frem.

Dens dele til et stylesheet: `WindowStrip::chip` og `WindowStrip::number`, hver med `:selected` for det øverste vindue.

## Hændelser og taster

Den tager ingen taster. Et klik på en chip aktiverer det vindue; musehjulet over listen bringer det næste eller forrige
nummer frem, rundt fra det sidste til det første.

## Se også

- [`WindowStrip` i biblioteksreferencen](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Vinduer og menuer](../10-windows-and-menus.md)
