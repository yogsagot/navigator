<!-- source: f217fd9d443a -->
# WindowStrip

Gluggar [Desktop](desktop.md) á einni línu, eftir númeri, og sá efsti merktur; smellur á einn færir hann fram og
músarhjólið flettir í gegnum þá. Navigator setur hana lengst til hægri á valmyndastikuna sína. Hún teiknar ekkert
meðan gluggarnir eru færri en tveir, því að einn gluggi er aldrei úr augsýn.

![Valmyndastika með gluggastikunni lengst til hægri, yfir þremur gluggum](../../en/widgets/shots/window-strip.svg)

## Í ívafi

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

Gluggastikan kemur á eftir valmyndastikunni svo að hún teiknist ofan á hana.

## Í Python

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

## Eiginleikar

| Eiginleiki | Sjálfgefið | Hvað hann er |
|---|---|---|
| `desktop` | `None` | Skjáborðið sem gluggarnir eru taldir upp af. |
| `labels` | `False` | Hvort merki ber `short_name()` gluggans á eftir númerinu. |
| `align` | `"left"` | Að hvorum enda breiddar sinnar merkin halda sig: `"left"` eða `"right"`. |

Nöfn sem eru of löng fyrir breiddina eru stytt jafnt, alveg niður í númerin ein; það sem kemst samt ekki fyrir er
talið í lokin sem `+3`. Ábending merkis er fullt nafn glugga þess og lykillinn sem færir hann fram.

Hlutar hennar fyrir stílblað: `WindowStrip::chip` og `WindowStrip::number`, hvor með `:selected` fyrir efsta gluggann.

## Atburðir og lyklar

Hún tekur enga lykla. Smellur á merki gerir þann glugga virkan; músarhjólið yfir stikunni færir fram næsta eða fyrra
númer, hringinn frá því síðasta til þess fyrsta.

## Sjá einnig

- [`WindowStrip` í uppflettiriti forritasafns](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Gluggar og valmyndir](../10-windows-and-menus.md)
