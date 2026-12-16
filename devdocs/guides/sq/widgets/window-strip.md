<!-- source: f217fd9d443a -->
# WindowStrip

Dritaret e një [Desktop](desktop.md) në një rresht, sipas numrit, me atë në krye të shënuar; një klikim mbi njërën e
sjell përpara, dhe rrota e miut kalon nëpër to. Navigator e vendos në skajin e djathtë të shiritit të menysë së tij.
Ai nuk vizaton asgjë kur ka më pak se dy dritare, sepse një e vetme nuk është kurrë jashtë syve.

![Një shirit menyje me shiritin e dritareve në skajin e tij të djathtë, mbi tri dritare](../../en/widgets/shots/window-strip.svg)

## Në shënjim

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

Shiriti i dritareve vjen pas shiritit të menysë, kështu që vizatohet mbi të.

## Në Python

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

## Vetitë

| Vetia | Parazgjedhja | Çfarë është |
|---|---|---|
| `desktop` | `None` | Desktopi dritaret e të cilit listohen. |
| `labels` | `False` | Nëse një çip mbart `short_name()` të dritares pas numrit të saj. |
| `align` | `"left"` | Në cilin skaj të gjerësisë së tij qëndrojnë çipet: `"left"` ose `"right"`. |

Emrat shumë të gjatë për gjerësinë priten në mënyrë të barabartë, deri te vetëm numrat; ajo që ende nuk nxë numërohet
në fund si `+3`. Këshilla e një çipi është emri i plotë i dritares së tij dhe tasti që e sjell përpara.

Pjesët e tij për një fletë stili: `WindowStrip::chip` dhe `WindowStrip::number`, secila me `:selected` për dritaren
në krye.

## Ngjarjet dhe tastet

Nuk merr asnjë tast. Një klikim mbi një çip aktivizon atë dritare; rrota e miut mbi shirit sjell përpara numrin
pasardhës ose të mëparshëm, duke u kthyer nga i fundit te i pari.

## Shihni edhe

- [`WindowStrip` në referencën e bibliotekës](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Dritaret dhe menytë](../10-windows-and-menus.md)
