<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md)-yň penjireleri bir setirde, belgisi boýunça, iň ýokarkysy bellenip; birine basmak ony öňe çykarýar, syçanyň tigirjigi bolsa olaryň üstünden ädimläp geçýär. Navigator ony öz menýu zolagynyň sag ujunda goýýar. Penjireler ikiden az bolanda ol hiç zat çyzmaýar, sebäbi ýeke penjire hiç haçan gözden gizlenmeýär.

![Üç penjiräniň üstünde, sag ujunda penjireler zolagy bolan menýu zolagy](../../en/widgets/shots/window-strip.svg)

## Belgilemede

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

Zolak menýu zolagyndan soň gelýär, şonuň üçin ony onuň üstünden çyzýar.

## Python-da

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

## Häsiýetler

| Häsiýet | Adaty baha | Näme |
|---|---|---|
| `desktop` | `None` | Penjireleri sanalýan iş stoly. |
| `labels` | `False` | Çipiň belgisinden soň penjiräniň `short_name()`-ini göterýändigi. |
| `align` | `"left"` | Çipleriň giňligiň haýsy ujuna ýapyşýandygy: `"left"` ýa-da `"right"`. |

Giňlige sygmaýan uzyn atlar deň gysgaldylýar, diňe belgiler galýança; şonda-da sygmaýan zat ahyrynda `+3` görnüşinde sanalýar. Çipiň maslahaty onuň penjiresiniň doly ady we ony öňe çykarýan düwmedir.

Stil tablisasy üçin onuň bölekleri: `WindowStrip::chip` we `WindowStrip::number`, her biri iň ýokarky penjire üçin `:selected` bilen.

## Wakalar we düwmeler

Ol hiç hili düwme almaýar. Çipe basmak şol penjiräni işjeňleşdirýär; zolagyň üstündäki syçanyň tigirjigi indiki ýa-da öňki belgini öňe çykarýar, soňkusyndan birinjisine aýlanyp.

## Şeýle hem serediň

- [`WindowStrip` kitaphana salgylanmasynda](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Penjireler we menýular](../10-windows-and-menus.md)
