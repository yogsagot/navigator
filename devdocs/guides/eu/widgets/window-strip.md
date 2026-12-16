<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) baten leihoak lerro bakarrean, zenbakiaren arabera, goikoa markatuta; batean klik egiteak aurrera ekartzen du, eta sagu-gurpilak haien artean mugitzen da. Navigator-ek bere menu-barraren eskuineko muturrean jartzen du. Ez du ezer margotzen bi leiho baino gutxiago dauden bitartean, bat ez baita inoiz ikusmenetik kanpo gelditzen.

![Menu-barra bat, eskuineko muturrean leiho-barra duela, hiru leihoren gainean](../../en/widgets/shots/window-strip.svg)

## Markaketan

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

Leiho-barra menu-barraren ondoren dator, haren gainean margotzeko.

## Pythonen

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

## Propietateak

| Propietatea | Lehenetsia | Zer den |
|---|---|---|
| `desktop` | `None` | Leihoak zerrendatzen diren mahaigaina. |
| `labels` | `False` | Txip batek leihoaren `short_name()` daraman bere zenbakiaren ondoren. |
| `align` | `"left"` | Txipak bere zabaleraren zein muturrera atxikitzen diren: `"left"` edo `"right"`. |

Zabalerarako luzeegiak diren izenak berdin mozten dira, zenbakiak bakarrik gelditu arte; hala ere sartzen ez dena amaieran zenbatzen da, `+3` gisa. Txip baten aholkua haren leihoaren izen osoa eta hura aurrera ekartzen duen tekla da.

Haren zatiak estilo-orri baterako: `WindowStrip::chip` eta `WindowStrip::number`, bakoitza goiko leihoarentzako `:selected` egoerarekin.

## Gertaerak eta teklak

Ez du teklarik hartzen. Txip batean klik egiteak leiho hori aktibatzen du; leiho-barraren gaineko sagu-gurpilak hurrengo edo aurreko zenbakia ekartzen du aurrera, azkenetik lehenera bueltaka.

## Ikusi hauek ere

- [`WindowStrip` liburutegiaren erreferentzian](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Leihoak eta menuak](../10-windows-and-menus.md)
