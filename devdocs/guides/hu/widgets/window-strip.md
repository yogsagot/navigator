<!-- source: f217fd9d443a -->
# WindowStrip

Egy [Desktop](desktop.md) ablakai egy sorban, szám szerint, a legfelső megjelölve; egy rákattintás előrehozza az
ablakot, a görgő pedig végiglépked rajtuk. A Navigator a menüsora jobb végére teszi. Semmit sem rajzol, amíg kettőnél
kevesebb ablak van, mert egy ablak sosem tűnik el a szem elől.

![Egy menüsor, a jobb végén az ablaksávval, három ablak fölött](../../en/widgets/shots/window-strip.svg)

## A jelölőnyelvben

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

Az ablaksáv a menüsor után következik, így ráfest.

## Pythonban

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

## Tulajdonságok

| Tulajdonság | Alapérték | Mi ez |
|---|---|---|
| `desktop` | `None` | Az asztal, amelynek ablakai a listában szerepelnek. |
| `labels` | `False` | Egy címke (chip) a száma után az ablak `short_name()` értékét is hordozza-e. |
| `align` | `"left"` | A szélessége melyik végéhez igazodnak a címkék: `"left"` vagy `"right"`. |

A szélességhez túl hosszú nevek egyenletesen rövidülnek, egészen a puszta számokig; ami így sem fér el, a végén
`+3` alakban számolva jelenik meg. Egy címke tippje az ablak teljes neve és az előrehozó billentyű.

A részei egy stíluslap számára: `WindowStrip::chip` és `WindowStrip::number`, mindkettő `:selected` állapottal a
legfelső ablakhoz.

## Események és billentyűk

Billentyűt nem fogad. Egy címkére kattintás aktiválja azt az ablakot; a görgő a sáv fölött a következő vagy az előző
számút hozza előre, az utolsóról körbe az elsőre.

## Lásd még

- [`WindowStrip` a könyvtári referenciában](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Ablakok és menük](../10-windows-and-menus.md)
