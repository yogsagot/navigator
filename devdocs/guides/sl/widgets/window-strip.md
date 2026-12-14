<!-- source: f217fd9d443a -->
# WindowStrip

Okna nekega [Desktop](desktop.md) v eni vrstici, po številkah, z označenim zgornjim; klik na eno ga prinese naprej,
kolesce miške pa se sprehaja med njimi. Navigator jo postavi na desni konec svoje menijske vrstice. Ne izriše ničesar,
dokler sta manj kot dve okni, saj eno nikoli ni skrito.

![Menijska vrstica z vrstico oken na desnem koncu, nad tremi okni](../../en/widgets/shots/window-strip.svg)

## V oznakah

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

Vrstica oken pride za menijsko vrstico, da jo prekrije.

## V Pythonu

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

## Lastnosti

| Lastnost | Privzeto | Kaj je |
|---|---|---|
| `desktop` | `None` | Namizje, katerega okna so navedena. |
| `labels` | `False` | Ali značka (chip) za številko nosi `short_name()` okna. |
| `align` | `"left"` | Katerega konca svoje širine se značke držijo: `"left"` ali `"right"`. |

Imena, predolga za širino, se enakomerno skrajšajo, vse do samih številk; kar še vedno ne gre, se na koncu prešteje
kot `+3`. Namig značke je celotno ime njenega okna in tipka, ki ga prinese naprej.

Njeni deli za slogovno datoteko: `WindowStrip::chip` in `WindowStrip::number`, vsak z `:selected` za zgornje okno.

## Dogodki in tipke

Ne sprejema tipk. Klik na značko aktivira to okno; kolesce miške nad vrstico prinese naprej naslednjo ali prejšnjo
številko, v krogu od zadnje do prve.

## Glejte tudi

- [`WindowStrip` v referenčnem priročniku knjižnice](../../../reference/navml/widgets/window_strip/window_strip.md#windowstrip)
- [Desktop](desktop.md), [Window](window.md), [WindowList](window-list.md)
- [Okna in meniji](../10-windows-and-menus.md)
