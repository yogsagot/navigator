<!-- source: f217fd9d443a -->
# WindowStrip

Töölaua ([Desktop](desktop.md)) aknad ühel real, numbri järgi, pealmine märgitud; klõps ühel neist toob selle ette ja
hiireratas astub neist läbi. Navigator paneb selle oma menüüriba paremasse otsa. See ei joonista midagi, kui aknaid on
vähem kui kaks, sest üks aken pole kunagi silmist kadunud.

![Menüüriba, mille paremas otsas on aknariba, kolme akna kohal](../../en/widgets/shots/window-strip.svg)

## Märgistuses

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

Aknariba tuleb pärast menüüriba, et see joonistuks selle peale.

## Pythonis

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

## Omadused

| Omadus | Vaikimisi | Mis see on |
|---|---|---|
| `desktop` | `None` | Töölaud, mille aknaid loetletakse. |
| `labels` | `False` | Kas kiibil (chip) on pärast numbrit akna `short_name()`. |
| `align` | `"left"` | Millise oma laiuse otsa kiibid hoiavad: `"left"` või `"right"`. |

Laiusesse mitte mahtuvaid nimesid lühendatakse ühtlaselt, kuni alles jäävad ainult numbrid; see, mis ikka ei mahu,
loendatakse lõpus kujul `+3`. Kiibi vihje on selle akna täisnimi ja klahv, mis selle ette toob.

Selle osad stiililehe jaoks: `WindowStrip::chip` ja `WindowStrip::number`, kummalgi pealmise akna jaoks `:selected`.

## Sündmused ja klahvid

See ei võta klahve. Klõps kiibil aktiveerib selle akna; hiireratas aknariba kohal toob ette järgmise või eelmise
numbri, viimaselt ringiga esimesele.

## Vaata ka

- [`WindowStrip` teegi teatmikus](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Aknad ja menüüd](../10-windows-and-menus.md)
