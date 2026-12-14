<!-- source: f217fd9d443a -->
# WindowStrip

[Desktop](desktop.md) logi vienā rindā pēc numuriem, augšējais iezīmēts; klikšķis uz kāda to paceļ priekšplānā, un ritenītis pārslēdz starp tiem. Navigator to novieto savas izvēlņu joslas labajā galā. Tā neko nezīmē, kamēr logu ir mazāk par diviem, jo viens logs nekad nav paslēpts.

![Izvēlņu josla ar logu joslu tās labajā galā virs trim logiem](../../en/widgets/shots/window-strip.svg)

## Iezīmēšanā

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

Logu josla nāk pēc izvēlņu joslas, lai tā zīmētos tai pāri.

## Python kodā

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

## Īpašības

| Īpašība | Noklusējums | Kas tā ir |
|---|---|---|
| `desktop` | `None` | Darbvirsma, kuras logi tiek uzskaitīti. |
| `labels` | `False` | Vai elementā pēc numura ir loga `short_name()`. |
| `align` | `"left"` | Pie kura sava platuma gala elementi turas: `"left"` vai `"right"`. |

Nosaukumi, kas platumā neietilpst, tiek vienmērīgi saīsināti, līdz paliek tikai numuri; to, kas joprojām neietilpst, beigās saskaita kā `+3`. Elementa rīka padoms ir tā loga pilnais nosaukums un taustiņš, kas to paceļ priekšplānā.

Tās daļas stila lapai: `WindowStrip::chip` un `WindowStrip::number`, katra ar `:selected` augšējam logam.

## Notikumi un taustiņi

Tā nepieņem taustiņus. Klikšķis uz elementa aktivizē šo logu; ritenītis virs joslas paceļ priekšplānā nākamo vai iepriekšējo numuru, no pēdējā atkal uz pirmo.

## Skatīt arī

- [`WindowStrip` bibliotēkas rokasgrāmatā](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Logi un izvēlnes](../10-windows-and-menus.md)
